# -*- coding: utf-8 -*-
"""《道可道之尚书》APK 图标：米纸底圆角方 + 墨「书」+ 朱底线（确定性绘制，不生图、不带水印）。
与诗经包同一形制：一经典一字，纸底墨字朱线。"""
import os
from PIL import Image, ImageDraw, ImageFont

F = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
PAPER, INK, RED, EDGE = (245, 233, 205, 255), (37, 33, 29, 255), (154, 62, 45, 255), (219, 206, 176, 255)
RES = "dist/apk-shangshu/app/src/main/res"
SIZES = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
FG = {"mdpi": 108, "hdpi": 162, "xhdpi": 216, "xxhdpi": 324, "xxxhdpi": 432}
GLYPH = "书"


def main():
    for dpi, s in SIZES.items():
        d = os.path.join(RES, "mipmap-%s" % dpi)
        os.makedirs(d, exist_ok=True)
        im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
        dr = ImageDraw.Draw(im)
        dr.rounded_rectangle([0, 0, s - 1, s - 1], radius=int(s * 0.14), fill=PAPER,
                             outline=EDGE, width=max(1, s // 64))
        f = ImageFont.truetype(F, int(s * 0.60), index=2)
        bb = dr.textbbox((0, 0), GLYPH, font=f)
        dr.text(((s - (bb[2] - bb[0])) / 2 - bb[0], (s - (bb[3] - bb[1])) / 2 - bb[1] - int(s * 0.05)),
                GLYPH, font=f, fill=INK)
        dr.rectangle([int(s * 0.33), int(s * 0.78), int(s * 0.67), int(s * 0.78) + max(2, int(s * 0.05))], fill=RED)
        im.save(os.path.join(d, "ic_launcher.png"))

        fs = FG[dpi]
        fg = Image.new("RGBA", (fs, fs), (0, 0, 0, 0))
        dg = ImageDraw.Draw(fg)
        ff = ImageFont.truetype(F, int(fs * 0.46), index=2)
        bb = dg.textbbox((0, 0), GLYPH, font=ff)
        dg.text(((fs - (bb[2] - bb[0])) / 2 - bb[0], (fs - (bb[3] - bb[1])) / 2 - bb[1]), GLYPH, font=ff, fill=INK)
        dg.rectangle([int(fs * 0.36), int(fs * 0.70), int(fs * 0.64), int(fs * 0.70) + max(2, int(fs * 0.03))], fill=RED)
        fg.save(os.path.join(d, "ic_launcher_foreground.png"))

    x = ('<?xml version="1.0" encoding="utf-8"?>\n'
         '<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android">\n'
         '    <background android:drawable="@color/ic_launcher_background"/>\n'
         '    <foreground android:drawable="@mipmap/ic_launcher_foreground"/>\n'
         '</adaptive-icon>\n')
    os.makedirs(os.path.join(RES, "mipmap-anydpi-v26"), exist_ok=True)
    for n in ("ic_launcher.xml", "ic_launcher_round.xml"):
        open(os.path.join(RES, "mipmap-anydpi-v26", n), "w").write(x)
    os.makedirs(os.path.join(RES, "values"), exist_ok=True)
    open(os.path.join(RES, "values", "colors.xml"), "w").write(
        '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n'
        '    <color name="ic_launcher_background">#F5E9CD</color>\n</resources>\n')
    print("icons ok")


if __name__ == "__main__":
    main()
