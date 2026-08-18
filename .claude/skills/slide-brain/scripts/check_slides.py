#!/usr/bin/env python3
"""slide-brain：生成済みスライドの検品スクリプト（Mac / Windows 両対応・追加インストール不要）。

使い方:
  python3 check_slides.py --dir "<スライド画像フォルダ>" [--expect 20]

チェック内容:
  - slide_*.png の枚数（--expect 指定時は連番の抜けも報告）
  - 各PNGの解像度（PNGヘッダから直読み。1920x1080以外を警告）
"""
import argparse
import glob
import os
import re
import struct
import sys


def png_size(path):
    """PNGのIHDRチャンクから (width, height) を読む。PNG以外は None。"""
    with open(path, "rb") as f:
        head = f.read(24)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    w, h = struct.unpack(">II", head[16:24])
    return w, h


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True, help="スライドPNGが入ったフォルダ")
    ap.add_argument("--expect", type=int, default=0, help="期待枚数（連番抜けチェック）")
    ap.add_argument("--width", type=int, default=1920)
    ap.add_argument("--height", type=int, default=1080)
    args = ap.parse_args()

    pngs = sorted(glob.glob(os.path.join(os.path.abspath(args.dir), "slide_*.png")))
    if not pngs:
        sys.exit(f"slide_*.png が見つかりません: {args.dir}")

    bad_size = []
    for p in pngs:
        size = png_size(p)
        label = f"{size[0]}x{size[1]}" if size else "PNGとして読めない"
        print(f"  {os.path.basename(p)}  {label}")
        if not size or size != (args.width, args.height):
            bad_size.append(os.path.basename(p))

    missing = []
    if args.expect:
        nums = set()
        for p in pngs:
            m = re.search(r"slide_(\d+)", os.path.basename(p))
            if m:
                nums.add(int(m.group(1)))
        missing = [f"slide_{i:02d}" for i in range(1, args.expect + 1) if i not in nums]

    print(f"\n合計 {len(pngs)} 枚", end="")
    if args.expect:
        print(f"（期待 {args.expect} 枚）", end="")
    print()
    if missing:
        print(f"連番の抜け: {', '.join(missing)}")
    if bad_size:
        print(f"{args.width}x{args.height} でない枚: {', '.join(bad_size)}")
    if missing or bad_size:
        sys.exit(1)
    print("検品OK：枚数・解像度ともに問題なし")


if __name__ == "__main__":
    main()
