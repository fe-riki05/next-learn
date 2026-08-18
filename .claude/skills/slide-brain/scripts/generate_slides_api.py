#!/usr/bin/env python3
"""slide-brain ルートC：OpenAI Images API でスライドを一括生成するスクリプト。

外部ライブラリ不要（標準ライブラリのみ）。macOSはsipsで、他OSはPillowがあれば
1920x1080へリサイズする。

使い方:
  python3 generate_slides_api.py --prompts prompts.json --outdir ./スライド画像 \
      --quality medium --parallel 5

prompts.json の形式:
  [{"filename": "slide_01.png", "prompt": "..."}, ...]

APIキーは .env（カレント→出力フォルダ→ホームの順に探索）または環境変数
OPENAI_API_KEY から読む。チャットにキーを貼らないこと。
"""
import argparse
import base64
import concurrent.futures
import json
import os
import platform
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.request

API_URL = "https://api.openai.com/v1/images/generations"

# 1枚あたりの概算コスト（USD）。表示用の目安であり請求額はOpenAIの明細が正。
COST_ESTIMATE = {"low": 0.011, "medium": 0.053, "high": 0.211}


def load_api_key(outdir):
    key = os.environ.get("OPENAI_API_KEY")
    if key:
        return key
    candidates = [
        os.path.join(os.getcwd(), ".env"),
        os.path.join(outdir, ".env"),
        os.path.join(os.path.dirname(os.path.abspath(outdir)), ".env"),
        os.path.expanduser("~/.env"),
    ]
    for path in candidates:
        if os.path.isfile(path):
            with open(path, encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line.startswith("OPENAI_API_KEY="):
                        return line.split("=", 1)[1].strip().strip('"').strip("'")
    sys.exit(
        "OPENAI_API_KEY が見つかりません。.env に OPENAI_API_KEY=sk-... を"
        "保存するか、環境変数を設定してください（キーをチャットに貼らないこと）。"
    )


def generate_one(item, api_key, model, size, quality, outdir, timeout):
    filename, prompt = item["filename"], item["prompt"]
    payload = json.dumps(
        {"model": model, "prompt": prompt, "size": size, "quality": quality, "n": 1}
    ).encode("utf-8")
    req = urllib.request.Request(
        API_URL,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as res:
        body = json.loads(res.read().decode("utf-8"))
    b64 = body["data"][0].get("b64_json")
    if not b64:
        # URL返却形式のモデルにも対応
        url = body["data"][0]["url"]
        with urllib.request.urlopen(url, timeout=timeout) as img:
            raw = img.read()
    else:
        raw = base64.b64decode(b64)
    out_path = os.path.join(outdir, filename)
    with open(out_path, "wb") as f:
        f.write(raw)
    resize_to_hd(out_path)
    return out_path


def resize_to_hd(path, width=1920, height=1080):
    """1920x1080へリサイズ。macOSはsips、他はPillowがあれば使う。無ければそのまま。"""
    if platform.system() == "Darwin" and shutil.which("sips"):
        subprocess.run(
            ["sips", "-z", str(height), str(width), path],
            check=False,
            capture_output=True,
        )
        return
    try:
        from PIL import Image

        img = Image.open(path)
        img = img.resize((width, height), Image.LANCZOS)
        img.save(path)
    except ImportError:
        pass  # リサイズなしでも致命的ではない（1536x1024のまま）


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--prompts", required=True, help="prompts.json のパス")
    ap.add_argument("--outdir", required=True, help="PNG出力フォルダ")
    ap.add_argument("--model", default="gpt-image-2", help="画像生成モデル名")
    ap.add_argument("--size", default="1536x1024", help="生成サイズ（横長推奨）")
    ap.add_argument("--quality", default="medium", choices=["low", "medium", "high"])
    ap.add_argument("--parallel", type=int, default=5, help="並列数（レート制限時は下げる）")
    ap.add_argument("--timeout", type=int, default=300)
    args = ap.parse_args()

    with open(args.prompts, encoding="utf-8") as f:
        items = json.load(f)
    os.makedirs(args.outdir, exist_ok=True)
    api_key = load_api_key(args.outdir)

    est = COST_ESTIMATE.get(args.quality, 0.05) * len(items)
    print(f"生成枚数: {len(items)} / 品質: {args.quality} / 概算コスト: ${est:.2f}")

    def run_with_retry(item):
        for attempt in (1, 2):
            try:
                path = generate_one(
                    item, api_key, args.model, args.size, args.quality,
                    args.outdir, args.timeout,
                )
                print(f"  OK  {item['filename']}")
                return (item["filename"], path, None)
            except urllib.error.HTTPError as e:
                err = f"HTTP {e.code}: {e.read().decode('utf-8', 'ignore')[:200]}"
            except Exception as e:  # noqa: BLE001
                err = str(e)[:200]
            if attempt == 1:
                print(f"  RETRY {item['filename']} ({err})")
                time.sleep(5)
        print(f"  FAIL {item['filename']} ({err})")
        return (item["filename"], None, err)

    t0 = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.parallel) as ex:
        results = list(ex.map(run_with_retry, items))

    ok = [r for r in results if r[1]]
    ng = [r for r in results if not r[1]]
    print(f"\n完了: 成功 {len(ok)} / 失敗 {len(ng)} / 所要 {time.time()-t0:.0f}秒")
    if ng:
        print("失敗一覧:")
        for name, _, err in ng:
            print(f"  - {name}: {err}")
        sys.exit(1)


if __name__ == "__main__":
    main()
