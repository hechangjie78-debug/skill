#!/usr/bin/env python3
"""人生副本统一竖版封面文字叠加（位置锁定，勿让生图模型画字）。

用法:
  python3 cover_overlay.py <无字底图> <输出.jpg> "标题第一行" "标题第二行"

版式基准 = 《内裤一周一换》封面 (1080x1440):
  红标「今日副本」: x48 y44, 宽340 高94, 红底圆角, 白字居中
  标题: x48 左对齐, 紧贴红标下方 (首行字面约 y185 起), 两行,
        大号白字黑边; 字号自动: 以较长一行撑满可用宽 (48..1032) 为准,
        上限 168, 两行同字号。
底图要求: 无字竖版图, 顶部约 1/3 留给文字区, 主角脸在下半。
"""
import sys
from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
W, H = 1080, 1440
LABEL = (48, 44, 48 + 340, 44 + 94)   # x0,y0,x1,y1
TITLE_X = 48
TITLE_TOP = 168          # 首行绘制 y (字面约 185)
TITLE_MAX_W = 1032 - TITLE_X
TITLE_MAX_SIZE = 168
LINE_GAP = 1.02          # 行高 = 字号 * LINE_GAP


def font(size):
    # TTC index 2 = Noto Sans CJK SC; index 0 is JP and renders 门 like 内
    return ImageFont.truetype(FONT, size, index=2)


def fit_size(lines):
    size = TITLE_MAX_SIZE
    while size > 40:
        f = font(size)
        if all(f.getlength(t) + 20 <= TITLE_MAX_W for t in lines):
            return size
        size -= 4
    return size


def main():
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    src, out, line1, line2 = sys.argv[1:5]
    img = Image.open(src).convert("RGB")
    # center-crop to 3:4 then resize
    tw, th = img.size
    target = W / H
    if tw / th > target:
        nw = int(th * target)
        img = img.crop(((tw - nw) // 2, 0, (tw - nw) // 2 + nw, th))
    else:
        nh = int(tw / target)
        img = img.crop((0, 0, tw, nh))
    img = img.resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(img)

    # 红标
    d.rounded_rectangle(LABEL, radius=18, fill=(237, 28, 36))
    lf = font(72)
    d.text(((LABEL[0] + LABEL[2]) / 2, (LABEL[1] + LABEL[3]) / 2),
           "今日副本", font=lf, fill="white", anchor="mm")

    # 标题两行
    lines = [line1, line2]
    size = fit_size(lines)
    tf = font(size)
    stroke = max(6, size // 16)
    y = TITLE_TOP
    for t in lines:
        d.text((TITLE_X, y), t, font=tf, fill="white",
               stroke_width=stroke, stroke_fill="black")
        y += int(size * LINE_GAP)

    img.save(out, quality=92)
    print(f"saved {out} {W}x{H} title_size={size}")


if __name__ == "__main__":
    main()
