#!/usr/bin/env python3
"""Generate assets/print.png and assets/demo.gif with PIL (dark UI, accent)."""
from PIL import Image, ImageDraw, ImageFont
import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ACC = "#4ade80"; TITLE = "ARA 1502 — Deadline Calculator BR"
SUB = "Business-day deadlines with Brazilian holiday notes."; VARIANT = "ribbon"
def font(sz, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans" + ("-Bold" if bold else "") + ".ttf"
    return ImageFont.truetype(p, sz) if os.path.exists(p) else ImageFont.load_default()
def hx(c): return tuple(int(c[i:i+2], 16) for i in (1, 3, 5))
def frame(t):
    img = Image.new("RGB", (1200, 675), (11, 15, 26)); d = ImageDraw.Draw(img, "RGBA")
    acc = hx(ACC)
    for i in range(675): d.line([(0, i), (1200, i)], fill=(11+int(10*i/675), 15+int(12*i/675), 26+int(16*i/675)))
    d.ellipse([-220, -260, 520, 240], fill=acc + (52,))
    d.rounded_rectangle([60, 54, 1140, 621], 28, fill=(255, 255, 255, 16), outline=(255, 255, 255, 46), width=2)
    d.text((96, 84), "ARA 1502 · 127.0.0.1:15020 · EN / PT / ES", font=font(22, True), fill=acc)
    d.text((96, 124), TITLE, font=font(43, True), fill=(244, 246, 251))
    d.text((96, 182), SUB[:92], font=font(23), fill=(203, 213, 225))
    if VARIANT == "desk":
        d.rounded_rectangle([96, 250, 700, 470], 20, fill=(255,255,255,22), outline=(255,255,255,60), width=2)
        for i, w in enumerate([520, 460, 540, 380]): d.rounded_rectangle([130, 290+i*44, 130+int(w*(0.4+0.6*t)), 312+i*44], 10, fill=acc+(220,) if i==1 else (226,232,240,170))
        d.rounded_rectangle([750, 260, 1080, 460], 18, outline=acc+(255,), width=5)
        d.text((830, 320), "§", font=font(90, True), fill=acc); d.text((790, 424), "PLAIN WORDS", font=font(24, True), fill=acc)
    elif VARIANT == "sheet":
        d.rounded_rectangle([300, 235, 900, 560], 14, fill=(255,255,255,26), outline=acc+(255,), width=3)
        for i in range(6):
            y = 275 + i*46; d.line([(340, y+26), (860, y+26)], fill=(255,255,255,50), width=2)
            if i in (1, 3): d.rounded_rectangle([340, y, 340+int(480*t), y+28], 6, fill=acc+(150,))
            d.rounded_rectangle([340, y+6, 340+int((300+((i*67)%180))*t), y+20], 7, fill=(226,232,240,190))
    elif VARIANT == "ribbon":
        for i in range(10):
            x = 96 + i*102; due = i == 9; off = i in (0, 6)
            d.rounded_rectangle([x, 280, x+88, 430], 16, fill=acc+(255,) if due else (255,255,255,20), outline=(255,255,255,60), width=2)
            d.text((x+28, 315), str(i+1), font=font(40, True), fill=(6,19,11) if due else ((148,163,184) if off else acc))
            if due: d.text((x+18, 380), "DUE", font=font(22, True), fill=(6,19,11))
        d.rounded_rectangle([96, 480, 96+int(1008*t), 502], 11, fill=acc+(255,))
    elif VARIANT == "steps":
        for i in range(4):
            x = 120 + i*210; y = 470 - i*62
            d.rounded_rectangle([x, y, x+300, y+86], 16, fill=(255,255,255,24), outline=(255,255,255,60), width=2)
            d.rectangle([x, y+78, x+int(300*t), y+86], fill=acc+(255,))
            d.text((x+24, y+22), str(i+1), font=font(38, True), fill=acc)
    else:
        for i, lab in enumerate(["rent", "deposit", "repairs", "notice"]):
            x = 110 + i*260
            d.rounded_rectangle([x, 255, x+220, 500], 20, fill=(255,255,255,20), outline=(255,255,255,60), width=2)
            d.ellipse([x+72, 285, x+148, 361], outline=acc+(255,), width=9)
            d.rectangle([x+106, 355, x+114, 355+int(70*t)], fill=acc+(255,))
            d.text((x+62, 445), lab, font=font(24, True), fill=(226,232,240))
    d.rounded_rectangle([96, 566, 1104, 612], 14, fill=acc+(40,), outline=acc+(200,), width=2)
    d.text((116, 578), "Educational only — does not replace a lawyer. / Nao substitui advogado.", font=font(21, True), fill=(244,246,251))
    return img
if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(1.0).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i/11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True, append_images=frames[1:], duration=140, loop=0)
    print("wrote assets/print.png and assets/demo.gif")
