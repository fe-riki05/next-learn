#!/usr/bin/env python3
"""slide-brain：スライドPNGを1つのPDFにまとめるスクリプト（Mac / Windows 両対応）。

使い方:
  python3 make_pdf.py --dir "<スライド画像フォルダ>"        # Mac
  python  make_pdf.py --dir "<スライド画像フォルダ>"        # Windows

動き:
  1. フォルダ内の slide_*.png をファイル名順に集める
  2. PDF化エンジンを自動選択（img2pdf → Pillow → macOS標準sips+pdfunite の順）
  3. 「スライド一括.pdf」を同じフォルダに保存
  4. フォルダを開く（Mac: Finder / Windows: エクスプローラー）

img2pdf も Pillow も無い環境では:
  pip install Pillow   （どのOSでもこれ1行でOK）
"""
import argparse
import glob
import os
import platform
import shutil
import subprocess
import sys

PDF_NAME = "スライド一括.pdf"


def collect_pngs(directory):
    pngs = sorted(glob.glob(os.path.join(directory, "slide_*.png")))
    if not pngs:
        pngs = sorted(glob.glob(os.path.join(directory, "*.png")))
    if not pngs:
        sys.exit(f"PNGが見つかりません: {directory}")
    return pngs


def try_img2pdf(pngs, out_path):
    try:
        import img2pdf
    except ImportError:
        return False
    with open(out_path, "wb") as f:
        f.write(img2pdf.convert(pngs))
    return True


def try_pillow(pngs, out_path):
    try:
        from PIL import Image
    except ImportError:
        return False
    images = [Image.open(p).convert("RGB") for p in pngs]
    images[0].save(out_path, save_all=True, append_images=images[1:])
    return True


def try_macos_native(pngs, out_path):
    """macOS標準ツール（sips + pdfunite）。pdfuniteはpoppler（brew install poppler）。"""
    if platform.system() != "Darwin" or not shutil.which("sips"):
        return False
    if not shutil.which("pdfunite"):
        return False
    tmp = os.path.join(os.path.dirname(out_path), "_tmp_pdf")
    os.makedirs(tmp, exist_ok=True)
    try:
        pdfs = []
        for p in pngs:
            q = os.path.join(tmp, os.path.splitext(os.path.basename(p))[0] + ".pdf")
            subprocess.run(
                ["sips", "-s", "format", "pdf", p, "--out", q],
                check=True, capture_output=True,
            )
            pdfs.append(q)
        subprocess.run(["pdfunite", *pdfs, out_path], check=True, capture_output=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return True


def open_folder(directory):
    system = platform.system()
    try:
        if system == "Darwin":
            subprocess.run(["open", directory], check=False)
        elif system == "Windows":
            os.startfile(directory)  # noqa: S606
        else:
            subprocess.run(["xdg-open", directory], check=False)
    except Exception:  # noqa: BLE001
        pass  # 開けなくても致命的ではない


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True, help="スライドPNGが入ったフォルダ")
    ap.add_argument("--no-open", action="store_true", help="完了後にフォルダを開かない")
    args = ap.parse_args()

    directory = os.path.abspath(args.dir)
    pngs = collect_pngs(directory)
    out_path = os.path.join(directory, PDF_NAME)

    for engine, fn in (
        ("img2pdf", try_img2pdf),
        ("Pillow", try_pillow),
        ("macOS標準(sips+pdfunite)", try_macos_native),
    ):
        try:
            if fn(pngs, out_path):
                print(f"OK: {len(pngs)}枚 → {out_path}（エンジン: {engine}）")
                if not args.no_open:
                    open_folder(directory)
                return
        except Exception as e:  # noqa: BLE001
            print(f"  {engine} で失敗: {str(e)[:120]} → 次の方法を試します")

    sys.exit(
        "PDF化に使えるツールがありません。次の1行を実行してから再実行してください:\n"
        "  pip install Pillow   （Windowsは pip、Macは pip3 でも可）"
    )


if __name__ == "__main__":
    main()
