#!/usr/bin/env python3
"""Preview a local cover at mobile reading sizes, optionally beside a title and in a second crop."""

import argparse
from html import escape
from pathlib import Path

from PIL import Image


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cover", type=Path)
    parser.add_argument("output", type=Path, help="New local .html file")
    parser.add_argument("--title", default="", help="Publication title shown outside the image")
    parser.add_argument(
        "--crop", nargs=2, type=int, metavar=("W", "H"),
        help="Optional aspect ratio for a compact centered crop",
    )
    args = parser.parse_args()
    if args.crop and min(args.crop) <= 0:
        parser.error("crop proportions must be positive")
    if args.output.suffix.lower() != ".html":
        parser.error("output must be an .html file")
    with Image.open(args.cover) as image:
        image.verify()

    source = escape(args.cover.resolve().as_uri(), quote=True)
    title = f'<p>{escape(args.title)}</p>' if args.title else ""
    compact = ""
    if args.crop:
        w, h = args.crop
        compact = f'''<section><h2>中心裁切 · {w}∶{h}</h2><div class="compact">
<img src="{source}" style="aspect-ratio:{w}/{h}" alt="中心裁切预览">{title}</div></section>'''

    page = f'''<!doctype html><html lang="zh-CN"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>封面预览</title>
<style>
* {{box-sizing:border-box}} body {{margin:24px auto;padding:0 12px;max-width:384px;
font:16px/1.4 system-ui,sans-serif;color:#171717;background:white}}
h2 {{font-size:13px;color:#575757;font-weight:500}} section {{margin-bottom:24px}}
img {{display:block;width:100%;height:auto}} p {{margin:.5em 0;overflow-wrap:anywhere}}
.compact {{display:flex;gap:12px;align-items:center}} .compact img {{width:96px;flex:none;object-fit:cover}}
</style><main><section><h2>主入口 · 360 像素宽以内</h2>
<img src="{source}" alt="完整封面预览">{title}</section>{compact}</main></html>'''
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8") as output:
        output.write(page)
    print(f"Preview: {args.output.resolve().as_uri()}")


if __name__ == "__main__":
    main()
