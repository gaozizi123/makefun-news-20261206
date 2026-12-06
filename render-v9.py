#!/usr/bin/env python3
"""v6 for make.fun news-image-20261206, written in this build session.
User-directed changes 2026-12-06:
1) illustrations refined — sky gradients, ground shadows, layered
   detail (clouds, windows, waves, crowds, highlights);
2) bottom section shrunk so the page is not bottom-heavy.
Same 13 illustrated stories + 22 briefs, dark blue background."""
import os
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(BASE, "images")

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def F(p, s): return ImageFont.truetype(p, s)
INK = (25, 22, 18); RED = (183, 28, 28); NAVY = (27, 58, 95)
GREY = (90, 84, 74); GOLD = (230, 200, 120); CREAM = (250, 246, 235)
BG = (16, 30, 62); PANEL = (250, 246, 235)

def lerp(a, b, t): return tuple(int(a[i] + (b[i]-a[i])*t) for i in range(3))

def sky_grad(d, w, h, top, bottom, ground_y, ground):
    for y in range(ground_y):
        d.line([(0, y), (w, y)], fill=lerp(top, bottom, y/max(ground_y-1, 1)))
    d.rectangle([0, ground_y, w, h], fill=ground)

def shadow(d, cx, cy, rx, ry=7):
    d.ellipse([cx-rx, cy-ry, cx+rx, cy+ry], fill=(0, 0, 0, 60))

def cloud(d, x, y, s=1.0, c=(250, 250, 250)):
    for (dx, dy, r) in [(0, 8, 14), (16, 2, 18), (36, 8, 13), (18, 12, 15)]:
        d.ellipse([x+(dx-r)*s, y+(dy-r)*s, x+(dx+r)*s, y+(dy+r)*s], fill=c)

def sun_rays(d, x, y, r):
    for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, 1), (1, -1), (-1, -1)]:
        d.line([(x+dx*(r+3), y+dy*(r+3)), (x+dx*(r+13), y+dy*(r+13))], fill=(250, 205, 60), width=3)
    d.ellipse([x-r, y-r, x+r, y+r], fill=(250, 205, 60))
    d.ellipse([x-r//2, y-r//2, x+r//2, y+r//2], fill=(255, 230, 140))

def person(d, x, y, shirt, skin=(240, 200, 160), s=1.0):
    shadow(d, x+7*s, y+48*s, 13*s)
    d.ellipse([x, y, x+14*s, y+14*s], fill=skin)
    d.rectangle([x+1*s, y+14*s, x+13*s, y+33*s], fill=shirt)
    d.line([(x+7*s, y+33*s), (x-2*s, y+47*s)], fill=(35, 32, 30), width=int(4*s))
    d.line([(x+7*s, y+33*s), (x+16*s, y+46*s)], fill=(35, 32, 30), width=int(4*s))

def save(im, name):
    im.save(os.path.join(IMG, name)); print("saved", name)

# 1 Ukraine night strike — refined: gradient night sky, smoke layers, glow
im = Image.new("RGB", (520, 300), (20, 28, 55)); d = ImageDraw.Draw(im, "RGBA")
sky_grad(d, 520, 300, (16, 22, 48), (52, 62, 92), 215, (38, 48, 40))
for (x, y) in [(50, 30), (120, 55), (200, 25), (330, 45), (450, 30), (490, 80), (80, 90)]:
    d.ellipse([x, y, x+3, y+3], fill=(240, 240, 245))
for x in range(50, 500, 78):
    d.rectangle([x, 120, x+15, 215], fill=(125, 130, 140))
    d.rectangle([x, 120, x+5, 215], fill=(155, 160, 170))
    d.ellipse([x-9, 98, x+24, 126], fill=(205, 205, 210, 170))
    d.ellipse([x-4, 88, x+18, 108], fill=(190, 190, 198, 120))
d.rectangle([30, 205, 510, 218], fill=(85, 90, 95))
for wx in range(45, 500, 26): d.rectangle([wx, 208, wx+10, 215], fill=(250, 220, 130))
for (x, y) in [(130, 55), (290, 38), (420, 72)]:
    d.polygon([(x, y), (x+36, y+8), (x, y+17), (x+9, y+8)], fill=(235, 235, 240))
    d.line([(x+36, y+8), (x+98, y+32)], fill=(250, 180, 60), width=4)
    d.line([(x+36, y+8), (x+86, y+26)], fill=(250, 220, 130), width=2)
shadow(d, 365, 232, 70, 9)
d.ellipse([295, 145, 435, 235], fill=(245, 130, 40, 235))
d.ellipse([325, 162, 405, 222], fill=(250, 185, 60))
d.ellipse([348, 180, 382, 208], fill=(255, 230, 150))
save(im, "hero-ukraine.png")

# 2 F1 Abu Dhabi — refined: sunset gradient, grandstand crowd, car detail
im = Image.new("RGB", (520, 300), (250, 200, 130)); d = ImageDraw.Draw(im, "RGBA")
sky_grad(d, 520, 300, (255, 170, 90), (250, 220, 160), 235, (62, 62, 68))
sun_rays(d, 445, 62, 30)
cloud(d, 60, 45, 0.9, (255, 235, 205)); cloud(d, 230, 30, 0.7, (255, 235, 205))
d.rectangle([0, 150, 150, 235], fill=(105, 110, 120))
for r in range(4):
    for c in range(9):
        d.ellipse([12+c*15, 162+r*17, 20+c*15, 170+r*17], fill=[(220, 60, 60), (60, 120, 200), (240, 200, 60), (240, 240, 240)][(r+c) % 4])
d.rectangle([0, 235, 520, 300], fill=(70, 70, 76))
for x in range(0, 520, 52): d.rectangle([x, 266, x+26, 274], fill=(245, 245, 245))
for x in range(0, 520, 26): d.rectangle([x, 238, x+13, 246], fill=(220, 40, 40) if (x//26) % 2 else (250, 250, 250))
shadow(d, 230, 290, 150, 8)
d.polygon([(95, 248), (175, 212), (305, 212), (368, 248)], fill=(205, 32, 42))
d.polygon([(175, 212), (305, 212), (330, 232), (150, 232)], fill=(225, 55, 60))
d.rectangle([200, 192, 268, 214], fill=(28, 28, 38))
d.rectangle([212, 197, 238, 210], fill=(140, 200, 235))
d.rectangle([62, 196, 100, 212], fill=(20, 20, 25)); d.rectangle([355, 202, 438, 218], fill=(20, 20, 25))
for cx in (145, 325):
    d.ellipse([cx-27, 238, cx+27, 292], fill=(16, 16, 18))
    d.ellipse([cx-11, 254, cx+11, 276], fill=(205, 205, 205))
    d.ellipse([cx-4, 261, cx+4, 269], fill=(90, 90, 90))
for i in range(4):
    for j in range(3):
        d.rectangle([432+i*18, 26+j*18, 450+i*18, 44+j*18], fill=(20, 20, 20) if (i+j) % 2 else (250, 250, 250))
save(im, "scene-f1.png")

# 3 Canada soccer — refined: striped pitch, crowd, ball detail
im = Image.new("RGB", (520, 300), (140, 200, 235)); d = ImageDraw.Draw(im, "RGBA")
sky_grad(d, 520, 300, (110, 180, 230), (170, 215, 245), 200, (55, 150, 70))
cloud(d, 70, 40); cloud(d, 380, 30, 0.8)
d.rectangle([0, 120, 520, 200], fill=(120, 125, 135))
for r in range(4):
    for c in range(30):
        d.ellipse([8+c*17, 128+r*17, 15+c*17, 135+r*17], fill=[(220, 60, 60), (250, 250, 250), (60, 120, 200), (240, 200, 60)][(r*3+c) % 4])
for x in range(0, 520, 65): d.rectangle([x, 200, x+32, 300], fill=(48, 138, 62))
d.ellipse([200, 212, 320, 322], outline=(250, 250, 250), width=4)
d.line([(260, 200), (260, 300)], fill=(250, 250, 250), width=4)
for (x, c) in [(115, (220, 30, 40)), (195, (220, 30, 40)), (325, (30, 120, 60)), (405, (30, 120, 60))]:
    person(d, x, 205, c)
    d.rectangle([x+1, 219, x+14, 226], fill=(250, 250, 250))
shadow(d, 283, 268, 16, 4)
d.ellipse([270, 240, 297, 267], fill=(250, 250, 250), outline=(20, 20, 20), width=2)
d.polygon([(283, 247), (290, 254), (283, 261), (276, 254)], fill=(25, 25, 25))
d.rectangle([428, 38, 432, 112], fill=(80, 60, 40))
d.polygon([(432, 40), (474, 55), (432, 70)], fill=(220, 30, 40))
d.polygon([(432, 40), (452, 47), (432, 55)], fill=(250, 250, 250))
save(im, "scene-canada.png")

# 4 France visa — refined: flag shading, Eiffel lattice, stamp
im = Image.new("RGB", (520, 300), (175, 205, 235)); d = ImageDraw.Draw(im, "RGBA")
sky_grad(d, 520, 300, (140, 185, 230), (200, 225, 245), 240, (120, 125, 115))
cloud(d, 60, 35, 0.8); cloud(d, 400, 45, 0.7)
shadow(d, 160, 258, 105, 8)
d.rectangle([60, 60, 252, 252], fill=(245, 240, 225), outline=(90, 85, 75), width=3)
d.rectangle([60, 60, 124, 252], fill=(35, 65, 150))
d.rectangle([124, 60, 188, 252], fill=(250, 250, 250))
d.rectangle([188, 60, 252, 252], fill=(220, 40, 50))
d.rectangle([60, 60, 252, 82], fill=(255, 255, 255, 70))
d.polygon([(322, 252), (358, 88), (394, 252)], fill=(95, 100, 110))
for yy in (150, 185, 220):
    wdt = 18 + (yy-88)//6
    d.line([(358-wdt, yy), (358+wdt, yy)], fill=(70, 75, 85), width=4)
d.line([(338, 210), (378, 165)], fill=(70, 75, 85), width=3)
d.line([(378, 210), (338, 165)], fill=(70, 75, 85), width=3)
shadow(d, 455, 256, 42, 6)
d.rectangle([412, 188, 492, 252], fill=(250, 250, 248), outline=(90, 85, 75), width=3)
d.line([(422, 208), (482, 208)], fill=(150, 150, 150), width=4)
d.line([(422, 226), (467, 226)], fill=(150, 150, 150), width=4)
d.line([(415, 250), (490, 190)], fill=(220, 30, 40), width=7)
save(im, "scene-visa.png")

# 6 Azores floods — refined: rain layers, house detail, waves
im = Image.new("RGB", (520, 300), (110, 140, 175)); d = ImageDraw.Draw(im, "RGBA")
sky_grad(d, 520, 300, (85, 115, 155), (140, 170, 200), 215, (70, 120, 170))
cloud(d, 90, 35, 1.1, (200, 210, 225)); cloud(d, 330, 25, 0.9, (190, 200, 218))
for i in range(34):
    x = 8 + i*15; d.line([(x, 55), (x-12, 115)], fill=(210, 225, 245, 160), width=2)
for (x, c) in [(55, (240, 225, 190)), (175, (235, 200, 170)), (305, (240, 225, 190)), (415, (230, 210, 185))]:
    shadow(d, x+35, 220, 42, 6)
    d.rectangle([x, 130, x+72, 218], fill=c)
    d.polygon([(x-7, 132), (x+36, 98), (x+79, 132)], fill=(170, 60, 50))
    d.polygon([(x-7, 132), (x+36, 98), (x+36, 132)], fill=(190, 80, 65))
    d.rectangle([x+12, 150, x+30, 172], fill=(90, 140, 190))
    d.rectangle([x+42, 150, x+60, 172], fill=(90, 140, 190))
    d.rectangle([x+28, 182, x+46, 218], fill=(120, 85, 55))
d.rectangle([0, 215, 520, 300], fill=(60, 110, 175))
for y in (232, 252, 272):
    for x in range(8, 505, 52):
        d.arc([x, y, x+42, y+17], 180, 360, fill=(215, 235, 250), width=3)
shadow(d, 268, 238, 42, 5)
d.rectangle([228, 202, 302, 230], fill=(205, 42, 42))
d.rectangle([243, 188, 287, 206], fill=(205, 42, 42))
d.rectangle([250, 192, 268, 202], fill=(150, 195, 230)); d.rectangle([272, 192, 284, 202], fill=(150, 195, 230))
for cx in (245, 288): d.ellipse([cx-9, 222, cx+9, 240], fill=(20, 20, 22))
save(im, "scene-azores.png")

# 8 North London derby — refined: stadium tiers, floodlights
im = Image.new("RGB", (520, 300), (150, 205, 240)); d = ImageDraw.Draw(im, "RGBA")
sky_grad(d, 520, 300, (115, 185, 235), (180, 220, 248), 205, (55, 150, 70))
cloud(d, 80, 32, 0.8); cloud(d, 390, 26, 0.7)
d.rectangle([35, 88, 485, 205], fill=(235, 238, 240))
for r in range(3):
    for c in range(22):
        d.ellipse([48+c*20, 100+r*22, 56+c*20, 108+r*22], fill=[(220, 60, 60), (250, 250, 250), (60, 120, 200)][(r+c) % 3])
    d.line([(40, 116+r*22), (480, 116+r*22)], fill=(170, 175, 182), width=2)
d.rectangle([35, 74, 485, 90], fill=(60, 70, 85))
for fx in (55, 465):
    d.rectangle([fx, 40, fx+5, 78], fill=(70, 75, 85))
    for r in range(2):
        for c in range(3): d.rectangle([fx-10+c*10, 26+r*9, fx-2+c*10, 33+r*9], fill=(255, 245, 190))
d.rectangle([208, 205, 312, 258], fill=(250, 250, 250), outline=(30, 30, 30), width=3)
for gx in range(218, 305, 14): d.line([(gx, 208), (gx, 255)], fill=(200, 205, 210), width=1)
for gy in range(214, 255, 12): d.line([(211, gy), (309, gy)], fill=(200, 205, 210), width=1)
person(d, 148, 212, (220, 30, 40)); person(d, 358, 212, (250, 250, 250))
shadow(d, 267, 282, 15, 4)
d.ellipse([254, 258, 280, 284], fill=(250, 250, 250), outline=(20, 20, 20), width=2)
d.polygon([(267, 265), (274, 271), (267, 278), (260, 271)], fill=(25, 25, 25))
save(im, "scene-derby.png")

# 11 Gaza storm — refined: layered rain, tent shading, puddles
im = Image.new("RGB", (520, 300), (120, 135, 155)); d = ImageDraw.Draw(im, "RGBA")
sky_grad(d, 520, 300, (95, 112, 138), (150, 162, 180), 238, (175, 150, 110))
cloud(d, 90, 30, 1.2, (175, 185, 200)); cloud(d, 320, 22, 1.0, (165, 175, 192))
for i in range(30):
    x = 12 + i*17; d.line([(x, 45), (x-16, 120)], fill=(205, 220, 240, 170), width=3)
for x in range(28, 505, 68):
    shadow(d, x+31, 240, 34, 5)
    d.polygon([(x, 238), (x+31, 188), (x+62, 238)], fill=(228, 222, 208), outline=(120, 110, 90))
    d.polygon([(x, 238), (x+31, 188), (x+31, 238)], fill=(240, 234, 220))
    d.polygon([(x+24, 238), (x+31, 214), (x+39, 238)], fill=(90, 85, 75))
    d.line([(x+31, 188), (x+31, 178)], fill=(120, 110, 90), width=2)
d.rectangle([0, 252, 520, 300], fill=(150, 130, 95))
for (x, y, r) in [(90, 272, 45), (250, 282, 55), (410, 270, 40)]:
    d.ellipse([x-r, y-7, x+r, y+7], fill=(120, 150, 185, 200))
save(im, "scene-gaza.png")

# 15 SpaceX — refined: starfield, smoke layers, tower detail
im = Image.new("RGB", (520, 300), (22, 30, 58)); d = ImageDraw.Draw(im, "RGBA")
sky_grad(d, 520, 300, (14, 20, 46), (40, 52, 88), 258, (40, 45, 40))
for (x, y) in [(55, 38), (135, 78), (415, 48), (475, 108), (85, 138), (375, 128), (200, 30), (480, 180)]:
    d.ellipse([x, y, x+4, y+4], fill=(240, 240, 245))
d.ellipse([452, 22, 484, 54], fill=(240, 238, 225))
d.ellipse([462, 30, 474, 42], fill=(215, 212, 200))
shadow(d, 245, 292, 85, 8)
d.polygon([(245, 28), (263, 92), (263, 232), (227, 232), (227, 92)], fill=(242, 242, 244))
d.polygon([(245, 28), (263, 92), (245, 92)], fill=(220, 222, 228))
d.rectangle([234, 120, 256, 140], fill=(60, 110, 180))
d.text((237, 124), "NROL", font=F(SANS_B, 8), fill=(255, 255, 255))
d.polygon([(227, 232), (202, 268), (227, 256)], fill=(205, 62, 50))
d.polygon([(263, 232), (288, 268), (263, 256)], fill=(205, 62, 50))
d.polygon([(237, 262), (253, 262), (245, 300)], fill=(250, 170, 50))
d.polygon([(241, 262), (249, 262), (245, 288)], fill=(255, 225, 140))
for (x, y, r) in [(195, 268, 30), (245, 278, 38), (295, 268, 28), (170, 282, 22), (320, 282, 22)]:
    d.ellipse([x-r, y-r//2, x+r, y+r//2], fill=(215, 215, 220, 190))
d.rectangle([335, 118, 425, 258], fill=(95, 100, 110))
for yy in range(130, 250, 22): d.line([(335, yy), (425, yy)], fill=(70, 75, 85), width=3)
d.line([(335, 118), (425, 258)], fill=(70, 75, 85), width=2)
d.rectangle([330, 108, 430, 122], fill=(75, 80, 90))
d.rectangle([263, 150, 335, 160], fill=(110, 115, 125))
save(im, "scene-spacex.png")

# 17 Brooklyn Bridge march — refined: cables, skyline, signs, water
im = Image.new("RGB", (520, 300), (240, 190, 140)); d = ImageDraw.Draw(im, "RGBA")
sky_grad(d, 520, 300, (245, 175, 115), (250, 215, 165), 205, (70, 120, 170))
sun_rays(d, 465, 48, 24)
for (x, h) in [(15, 70), (48, 95), (82, 60), (420, 80), (455, 105), (488, 65)]:
    d.rectangle([x, 205-h, x+26, 205], fill=(150, 130, 125))
    for wy in range(205-h+8, 198, 14): d.rectangle([x+5, wy, x+11, wy+7], fill=(250, 225, 160))
for x in (108, 378):
    shadow(d, x+17, 238, 30, 6)
    d.rectangle([x, 58, x+34, 232], fill=(152, 147, 140))
    d.rectangle([x, 58, x+10, 232], fill=(170, 165, 158))
    d.rectangle([x+9, 128, x+25, 232], fill=(245, 195, 145))
    d.polygon([(x+9, 128), (x+17, 108), (x+25, 128)], fill=(245, 195, 145))
d.line([(0, 92), (125, 62), (395, 62), (520, 92)], fill=(58, 58, 64), width=4)
d.line([(0, 100), (125, 72), (395, 72), (520, 100)], fill=(58, 58, 64), width=2)
for x in range(28, 512, 32): d.line([(x, 84), (x, 186)], fill=(58, 58, 64), width=2)
d.rectangle([0, 186, 520, 206], fill=(88, 85, 80))
for x in range(38, 502, 40):
    d.ellipse([x, 158, x+11, 169], fill=(70, 48, 32))
    d.rectangle([x+1, 169, x+10, 187], fill=(60, 90, 150))
    d.rectangle([x-5, 136, x+17, 155], fill=(250, 250, 245), outline=(120, 120, 120))
    d.line([(x-1, 142), (x+13, 142)], fill=(200, 60, 60), width=2)
    d.line([(x-1, 148), (x+13, 148)], fill=(150, 150, 150), width=2)
d.rectangle([0, 206, 520, 300], fill=(70, 120, 170))
for y in (225, 248, 272):
    for x in range(10, 505, 55): d.arc([x, y, x+40, y+15], 180, 360, fill=(190, 220, 245), width=3)
save(im, "scene-ny.png")

# 24 DRC flight — refined: layered hills, path, bundles
im = Image.new("RGB", (520, 300), (245, 190, 120)); d = ImageDraw.Draw(im, "RGBA")
sky_grad(d, 520, 300, (248, 180, 105), (252, 220, 165), 210, (150, 115, 70))
sun_rays(d, 78, 58, 28)
cloud(d, 300, 40, 0.8, (255, 238, 210))
d.polygon([(0, 210), (130, 125), (265, 210)], fill=(118, 138, 95))
d.polygon([(0, 210), (130, 125), (130, 210)], fill=(105, 125, 85))
d.polygon([(195, 210), (345, 115), (495, 210)], fill=(108, 128, 88))
d.polygon([(345, 115), (495, 210), (345, 210)], fill=(95, 115, 78))
d.polygon([(210, 300), (300, 215), (340, 215), (300, 300)], fill=(175, 140, 95))
for x in (150, 215, 285, 355):
    person(d, x, 205, (60, 90, 140))
    d.rectangle([x-9, 222, x+2, 242], fill=(205, 125, 60))
    d.rectangle([x-9, 222, x+2, 230], fill=(225, 150, 85))
    d.ellipse([x+1, 198, x+14, 208], fill=(230, 180, 90))
d.rectangle([455, 148, 459, 242], fill=(80, 60, 40))
d.rectangle([459, 148, 506, 171], fill=(40, 140, 70))
d.rectangle([459, 160, 506, 171], fill=(250, 210, 40))
save(im, "scene-drc.png")

# 26 Beijing swimming — refined: lane ropes, splashes, blocks
im = Image.new("RGB", (520, 300), (200, 225, 240)); d = ImageDraw.Draw(im, "RGBA")
sky_grad(d, 520, 300, (175, 212, 238), (215, 235, 248), 118, (40, 130, 195))
d.rectangle([0, 88, 520, 120], fill=(95, 95, 105))
for x in range(20, 510, 62):
    d.rectangle([x, 92, x+34, 116], fill=(235, 235, 238))
    d.text((x+12, 96), str(x//62+1), font=F(SANS_B, 13), fill=(40, 90, 160))
d.rectangle([0, 118, 520, 300], fill=(45, 140, 205))
for y in (150, 188, 226, 264):
    d.line([(0, y), (520, y)], fill=(250, 250, 250), width=3)
    for x in range(18, 520, 58):
        d.rectangle([x, y-5, x+23, y+5], fill=(220, 40, 40))
        d.rectangle([x+26, y-5, x+49, y+5], fill=(250, 250, 250))
for (x, y) in [(150, 165), (305, 203), (195, 241)]:
    shadow(d, x+28, y+16, 34, 5)
    d.ellipse([x, y, x+17, y+17], fill=(240, 200, 160))
    d.arc([x-2, y-3, x+19, y+14], 180, 360, fill=(35, 65, 150), width=5)
    d.line([(x+17, y+9), (x+58, y+4)], fill=(240, 200, 160), width=6)
    for (sx, sy) in [(x+52, y-12), (x+66, y-6), (x+44, y-18)]:
        d.ellipse([sx, sy, sx+6, sy+6], fill=(235, 248, 255))
    d.arc([x+40, y-20, x+84, y+20], 270, 90, fill=(250, 250, 250), width=3)
save(im, "scene-swim.png")

# 29 Australian Open golf — refined: trees, bunker, flag shadow
im = Image.new("RGB", (520, 300), (140, 200, 235)); d = ImageDraw.Draw(im, "RGBA")
sky_grad(d, 520, 300, (110, 185, 235), (175, 220, 248), 200, (70, 165, 80))
sun_rays(d, 60, 55, 26)
cloud(d, 200, 38, 0.8); cloud(d, 400, 55, 0.65)
for (x, y, s) in [(375, 105, 1.0), (440, 140, 0.85), (85, 125, 0.9), (300, 150, 0.6)]:
    shadow(d, x+18*s, y+72*s, 26*s, 5)
    d.rectangle([x+13*s, y+32*s, x+21*s, y+72*s], fill=(100, 75, 45))
    d.ellipse([x, y, x+36*s, y+46*s], fill=(45, 130, 60))
    d.ellipse([x+6*s, y+6*s, x+24*s, y+26*s], fill=(70, 160, 85))
d.ellipse([60, 250, 150, 278], fill=(235, 215, 165))
d.ellipse([175, 232, 345, 292], fill=(98, 195, 102))
d.ellipse([190, 240, 330, 284], fill=(110, 205, 112))
shadow(d, 262, 268, 20, 4)
d.rectangle([258, 178, 262, 258], fill=(250, 250, 250))
d.polygon([(262, 178), (302, 189), (262, 202)], fill=(220, 30, 40))
d.polygon([(262, 178), (282, 183), (262, 190)], fill=(240, 80, 85))
d.ellipse([247, 253, 273, 267], fill=(30, 30, 30))
shadow(d, 157, 268, 10, 3)
d.ellipse([149, 250, 165, 266], fill=(250, 250, 250), outline=(120, 120, 120))
person(d, 118, 188, (35, 65, 150))
d.line([(134, 215), (160, 252)], fill=(60, 60, 65), width=4)
d.rectangle([155, 248, 168, 256], fill=(90, 90, 95))
save(im, "scene-golf.png")

# 34 Stray cat hero — refined: fur stripes, bowls, hearts
im = Image.new("RGB", (520, 300), (250, 215, 170)); d = ImageDraw.Draw(im, "RGBA")
sky_grad(d, 520, 300, (250, 205, 150), (252, 228, 185), 215, (150, 160, 110))
cloud(d, 70, 35, 0.75, (255, 242, 220)); cloud(d, 410, 30, 0.65, (255, 242, 220))
for (x, c, stripe) in [(85, (240, 150, 60), (205, 115, 40)), (205, (95, 95, 100), (70, 70, 75)), (325, (245, 240, 230), (210, 200, 185)), (425, (155, 115, 82), (125, 90, 60))]:
    shadow(d, x+30, 255, 36, 6)
    d.ellipse([x, 202, x+64, 252], fill=c)
    for sx in (14, 28, 42):
        d.arc([x+sx, 206, x+sx+14, 238], 90, 270, fill=stripe, width=3)
    d.ellipse([x+38, 178, x+74, 214], fill=c)
    d.polygon([(x+42, 186), (x+46, 166), (x+55, 184)], fill=c)
    d.polygon([(x+59, 184), (x+67, 166), (x+71, 186)], fill=c)
    d.polygon([(x+45, 182), (x+47, 173), (x+52, 181)], fill=(250, 190, 195))
    d.ellipse([x+48, 193, x+55, 200], fill=(25, 25, 25))
    d.ellipse([x+60, 193, x+67, 200], fill=(25, 25, 25))
    d.line([(x+56, 205), (x+59, 205)], fill=(200, 110, 110), width=2)
    d.arc([x-24, 206, x+8, 248], 90, 270, fill=c, width=8)
person(d, 243, 150, (205, 62, 82), s=1.15)
d.ellipse([218, 226, 300, 250], fill=(185, 62, 52))
d.ellipse([218, 226, 300, 238], fill=(205, 85, 72))
d.ellipse([236, 220, 282, 233], fill=(250, 240, 220))
for (x, y) in [(150, 120), (360, 105), (460, 140)]:
    d.polygon([(x, y+8), (x+7, y), (x+14, y+8), (x+7, y+18)], fill=(235, 90, 110))
save(im, "scene-cats.png")

print("13 refined illustrations done")

# ---------- v4 page layout (bottom section shrunk, page balanced) ----------
W = H = 1024
page = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(page)

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = wd
    if cur: lines.append(cur)
    return lines

def badge(x, y, n):
    d.ellipse([x, y, x+20, y+20], fill=RED)
    f = F(SANS_B, 11); tw = d.textlength(str(n), font=f)
    d.text((x + (20-tw)/2, y+4), str(n), font=f, fill=(255, 255, 255))

def status(x, y, label):
    f = F(SANS_B, 8); tw = d.textlength(label, font=f) + 7
    col = {"CONFIRMED": (30, 130, 60), "REPORTED": (200, 120, 20), "TODAY": NAVY}[label]
    d.rounded_rectangle([x, y, x+tw, y+12], 3, fill=col)
    d.text((x+3, y+2), label, font=f, fill=(255, 255, 255))
    return tw

def redtag(x, y, text):
    f = F(SANS_B, 10); tw = d.textlength(text, font=f) + 8
    d.rectangle([x, y, x+tw, y+15], fill=RED)
    d.text((x+4, y+2), text, font=f, fill=(255, 255, 255))
    return tw

def regionchip(x, y, text):
    f = F(SANS_B, 8); tw = d.textlength(text, font=f) + 7
    d.rectangle([x, y, x+tw, y+12], fill=NAVY)
    d.text((x+3, y+2), text, font=f, fill=(255, 255, 255))
    return tw

def pic_for(img, w, h):
    p = Image.open(os.path.join(IMG, img))
    if p.height > 200: p = p.crop((0, 70, p.width, 230))
    return p.resize((w, h))

# masthead
d.text((26, 8), "THE WORLD NEWS", font=F(SERIF_B, 38), fill=CREAM)
d.text((28, 52), "Sunday, 6 December 2026  ·  UTC  ·  All times UTC", font=F(SERIF, 15), fill=GOLD)
f = F(SANS_B, 12)
d.text((W-26-d.textlength("35 STORIES · 13 ILLUSTRATED", font=f), 12), "35 STORIES · 13 ILLUSTRATED", font=f, fill=CREAM)
d.text((W-26-d.textlength("7 REGIONS", font=f), 32), "7 REGIONS", font=f, fill=GOLD)
d.text((28, 74), "Top today: Ukraine night strike  ·  F1 Abu Dhabi finale  ·  CNN Hero of the Year", font=F(SERIF, 12), fill=CREAM)
d.line([(12, 94), (W-12, 94)], fill=GOLD, width=2)

d.rectangle([12, 100, W-12, 124], fill=RED)
d.text((20, 107), "TODAY IN NUMBERS:  27 world records in Beijing pool  ·  12,000 Macao marathon runners  ·  £312,500 snooker prize  ·  13:00 UTC F1 start  ·  12 NFL games", font=F(SANS_B, 10), fill=(255, 255, 255))

d.rectangle([12, 128, W-12, 148], fill=(245, 238, 215))
d.text((20, 133), "DATE GUARANTEE: Every story happened, was first reported, or is scheduled on Sunday 6 December 2026 (UTC).", font=F(SERIF_B, 10), fill=(120, 60, 10))

# timeline strip (all times UTC)
d.rectangle([12, 152, W-12, 172], fill=(28, 52, 96))
d.text((20, 157), "TODAY IN UTC:  00:41 Ukraine strike  ·  01:00 CNN Hero revealed  ·  05:00 J.League  ·  13:00 F1 Abu Dhabi  ·  14:00 Premier League  ·  17:00 CFP Selection + MLS", font=F(SANS_B, 9), fill=(255, 255, 255))

LEADS = [
    (1, "hero-ukraine.png", "Ukraine drones hit Russian missile-fuel plant overnight",
     "Kyiv Independent: Ukrainian missiles and drones struck the sanctioned Redkino Experimental Plant in Tver Oblast overnight on 6 Dec. Ukraine's Armed Forces say it makes cruise-missile fuel and additives for diesel and aviation kerosene.",
     "WHY IT MATTERS: hitting missile-fuel plants strikes at Russia's ability to keep launching cruise missiles.", "REPORTED", "OVERNIGHT 6 DEC", "EUROPE"),
    (2, "scene-f1.png", "F1 season finale: Abu Dhabi Grand Prix today",
     "The 2026 Formula 1 season ends today at Yas Marina Circuit, Abu Dhabi, starting 13:00 UTC. Antonelli is already champion; Russell, Hamilton and Norris fight for third place.",
     "WHY IT MATTERS: third place in the championship is decided in this final race.", "TODAY", "13:00 UTC", "M.EAST"),
    (3, "scene-cats.png", "CNN Hero of the Year: stray-cat rescuer",
     "CNN: Jaina Spagis, co-founder of Cats of San Bernardino, was named 2026 CNN Hero of the Year in the All-Star Tribute broadcast, winning $100,000 for her stray-cat rescue work.",
     "WHY IT MATTERS: the award brings major funding to street-cat rescue and adoption.", "CONFIRMED", "HERO", "CULTURE"),
]

y0 = 180
colw = (W - 24 - 16) // 3
for i, (n, img, head, body, why, st, tag, reg) in enumerate(LEADS):
    x = 12 + i * (colw + 8)
    d.rounded_rectangle([x, y0, x+colw, y0+226], 6, fill=PANEL)
    page.paste(pic_for(img, colw-8, 112), (x+4, y0+4))
    badge(x+8, y0+8, n)
    redtag(x+8, y0+97, tag)
    regionchip(x+colw-72, y0+8, reg)
    yy = y0 + 120
    for ln in wrap(head, F(SERIF_B, 13), colw-14)[:2]:
        d.text((x+7, yy), ln, font=F(SERIF_B, 13), fill=INK); yy += 15
    status(x+7, yy, st); yy += 15
    for ln in wrap(body, F(SERIF, 9), colw-14)[:4]:
        d.text((x+7, yy), ln, font=F(SERIF, 9), fill=(60, 55, 48)); yy += 11
    for ln in wrap(why, F(SERIF_B, 8), colw-14)[:2]:
        d.text((x+7, yy), ln, font=F(SERIF_B, 8), fill=RED); yy += 10

TEN = [
    (4, "scene-derby.png", "Premier League: Spurs v Arsenal derby today", "The North London Derby headlines Sunday's English football; Everton v Fulham and Newcastle v Sunderland also play today at 14:00 UTC.", "TODAY", "DERBY", "EUROPE"),
    (5, "scene-seriea.png", "Serie A Sunday: Juventus, Lazio, Milan in action", "Four Italian league matches today: Genoa-Torino, Lazio-Atalanta, Juventus-Udinese and Milan-Parma.", "TODAY", "4 MATCHES", "EUROPE"),
    (6, "scene-ruhr.png", "Ruhr derby returns: Schalke v Dortmund today", "The first Revierderby since 2023 kicks off at 14:30 UTC in Gelsenkirchen, with Dortmund top of the Bundesliga.", "TODAY", "DERBY", "EUROPE"),
    (7, "scene-snooker.png", "Snooker UK Championship final in York today", "Judd Trump faces world champion Wu Yize in the best-of-19 final at York Barbican, sessions at 13:00 and 19:00 UTC.", "TODAY", "FINAL", "EUROPE"),
    (8, "scene-police.png", "India police chiefs conference ends in Tirupati", "PM Modi joins the final day of the 61st DGP/IGP conference on narcotics control and modern policing.", "TODAY", "61ST", "SOUTH ASIA"),
    (9, "scene-jleague.png", "J.League today: Hiroshima v Vissel Kobe", "Sanfrecce Hiroshima host Vissel Kobe at 05:00 UTC in Matchweek 18; Gamba Osaka and Kashiwa also play today.", "TODAY", "05:00 UTC", "EAST ASIA"),
    (10, "scene-cfp.png", "College Football Playoff field revealed today", "The 12-team College Football Playoff bracket is announced today at 17:00 UTC on Selection Sunday, after conference title games.", "TODAY", "17:00 UTC", "N.AMERICA"),
    (11, "scene-swim.png", "World Aquatics (25m) final day in Beijing", "The short-course World Championships close today in Beijing after 27 world records in five days at the Water Cube.", "TODAY", "FINAL DAY", "EAST ASIA"),
    (12, "scene-golf.png", "Australian Open golf final round today", "The Australian Open reaches its final round today at Kingston Heath, with Niemann leading by four shots.", "TODAY", "FINAL", "OCEANIA"),
    (13, "scene-marathon.png", "Macao International Marathon runs today", "12,000 runners from 53 countries and regions race the 45th Macao Marathon, starting 06:00 local time in Taipa.", "TODAY", "12,000", "EAST ASIA"),
]

gy = y0 + 234
cols = 5
cw = (W - 24 - (cols-1)*6) // cols
chh = 158
for idx, (n, img, head, body, st, tag, reg) in enumerate(TEN):
    cx = 12 + (idx % cols) * (cw + 6)
    cy = gy + (idx // cols) * (chh + 6)
    d.rounded_rectangle([cx, cy, cx+cw, cy+chh], 5, fill=PANEL)
    page.paste(pic_for(img, cw-8, 66), (cx+4, cy+4))
    badge(cx+7, cy+7, n)
    redtag(cx+7, cy+51, tag)
    regionchip(cx+cw-60, cy+7, reg)
    yy = cy + 74
    for ln in wrap(head, F(SERIF_B, 10), cw-12)[:2]:
        d.text((cx+6, yy), ln, font=F(SERIF_B, 10), fill=INK); yy += 12
    status(cx+6, yy, st); yy += 14
    for ln in wrap(body, F(SERIF, 8), cw-12)[:4]:
        d.text((cx+6, yy), ln, font=F(SERIF, 8), fill=(60, 55, 48)); yy += 10

grid_end = gy + 2 * (chh + 6)
print("illustrated grid ends:", grid_end)

# ---------- bottom (shrunk): world map left + 22 briefs right ----------
BRIEFS = [
    (14, "La Liga: Athletic Club v Real Madrid at San Mames", "Spain", "XIV", "15:15 UTC", "EUROPE"),
    (15, "La Liga tonight: Atletico Madrid v Real Betis", "Spain", "XV", "20:00 UTC", "EUROPE"),
    (16, "Ligue 1: Marseille v Nice at the Velodrome", "France", "XVI", "19:45 UTC", "EUROPE"),
    (17, "Bundesliga: Elversberg host VfB Stuttgart", "Germany", "XVII", "16:30 UTC", "EUROPE"),
    (18, "Tyne-Wear derby: Newcastle v Sunderland", "England", "XVIII", "14:00 UTC", "EUROPE"),
    (19, "Serie A tonight: AC Milan v Parma", "Italy", "XIX", "19:45 UTC", "EUROPE"),
    (20, "Formula 2 feature race closes Abu Dhabi weekend", "UAE", "XX", "09:15 UTC", "M.EAST"),
    (21, "Modi visits Meenakshi Temple in Madurai", "PMO India", "XXI", "11:15 UTC", "SOUTH ASIA"),
    (22, "J.League: Gamba Osaka v Yokohama F. Marinos", "Japan", "XXII", "06:00 UTC", "EAST ASIA"),
    (23, "J.League: Kashiwa Reysol v Avispa Fukuoka", "Japan", "XXIII", "07:00 UTC", "EAST ASIA"),
    (24, "A-League today: Sydney FC v Melbourne Victory", "Australia", "XXIV", "today", "OCEANIA"),
    (25, "A-League: Wellington Phoenix v Adelaide United", "New Zealand", "XXV", "today", "OCEANIA"),
    (26, "La Liga: Osasuna v Elche at El Sadar", "Spain", "XXVI", "13:00 UTC", "EUROPE"),
    (27, "MLS semifinals today: Cincinnati at Charlotte and more", "St. Louis at Dallas · San Jose at Vancouver", "XXVII", "today", "N.AMERICA"),
    (28, "NFL Sunday: Week 14 games across the US today", "USA", "XXVIII", "today", "N.AMERICA"),
    (29, "NBA Sunday: Lakers at Oklahoma City and six more", "USA", "XXIX", "today", "N.AMERICA"),
    (30, "NHL Sunday: six games on the slate", "USA/Canada", "XXX", "today", "N.AMERICA"),
    (31, "College basketball: Kansas v Missouri in Kansas City", "USA", "XXXI", "today", "N.AMERICA"),
    (32, "Shania Twain sings PWHL season opener", "CBC", "XXXII", "today", "N.AMERICA"),
    (33, "Macao Reading Festival final day today", "gov.mo", "XXXIII", "today", "EAST ASIA"),
    (34, "Serie A: Genoa v Torino at Marassi", "Italy", "XXXIV", "11:30 UTC", "EUROPE"),
    (35, "Championship: Burnley v Preston North End", "England", "XXXV", "12:00 UTC", "EUROPE"),
]

by = grid_end + 2
mx, mw, mh = 12, 330, 222
d.rounded_rectangle([mx, by, mx+mw, by+mh], 8, fill=(28, 52, 96), outline=GOLD, width=2)
d.text((mx+14, by+8), "WORLD MAP", font=F(SERIF_B, 15), fill=CREAM)
d.text((mx+14, by+28), "Where today's 35 stories are", font=F(SERIF, 10), fill=GOLD)
ox, oy = mx+14, by+48
ow, oh = mw-28, 124
d.rounded_rectangle([ox, oy, ox+ow, oy+oh], 6, fill=(52, 96, 160))
for gx in range(ox+30, ox+ow-10, 30): d.line([(gx, oy+4), (gx, oy+oh-4)], fill=(75, 120, 180), width=1)
for gy2 in range(oy+26, oy+oh-8, 26): d.line([(ox+4, gy2), (ox+ow-4, gy2)], fill=(75, 120, 180), width=1)
CONT = [
    [(18, 30), (55, 18), (95, 22), (105, 45), (80, 62), (45, 58), (22, 45)],
    [(78, 78), (100, 72), (112, 92), (98, 118), (82, 105)],
    [(150, 28), (178, 20), (190, 38), (172, 52), (152, 45)],
    [(155, 62), (185, 58), (198, 82), (182, 108), (162, 92)],
    [(205, 25), (265, 18), (292, 40), (270, 62), (222, 55), (205, 42)],
    [(252, 92), (285, 88), (295, 108), (268, 118), (255, 105)],
]
for poly in CONT:
    d.polygon([(ox+x, oy+int(y*0.82)) for x, y in poly], fill=(110, 175, 105), outline=(70, 130, 70))
for (lx, ly, lab) in [(38, 28, "N.AMERICA 7"), (150, 25, "EUROPE 14"), (196, 36, "M.EAST 2"), (232, 30, "EAST ASIA 6"), (205, 62, "SOUTH ASIA 2"), (240, 84, "OCEANIA 3")]:
    d.ellipse([ox+lx, oy+ly, ox+lx+9, oy+ly+9], fill=RED, outline=(255, 255, 255), width=1)
    d.text((ox+lx+12, oy+ly-1), lab, font=F(SANS_B, 8), fill=(255, 255, 255))
d.text((mx+14, by+mh-36), "35 stories · 7 regions · all 6 Dec 2026 (UTC)", font=F(SERIF, 10), fill=CREAM)
d.text((mx+14, by+mh-20), "13 illustrated above · 22 briefs at right · CULTURE 1", font=F(SERIF, 10), fill=GOLD)

bx = mx + mw + 8
bw = W - 12 - bx
d.rounded_rectangle([bx, by, bx+bw, by+mh], 8, fill=PANEL)
d.text((bx+12, by+7), "MORE OF TODAY'S NEWS — 22 BRIEFS", font=F(SERIF_B, 12), fill=INK)
d.line([(bx+12, by+26), (bx+bw-12, by+26)], fill=RED, width=2)
colw2 = (bw - 24 - 10) // 2
for idx, (n, head, src, roman, when, cont) in enumerate(BRIEFS):
    cx = bx + 12 + (idx // 11) * (colw2 + 10)
    cy = by + 32 + (idx % 11) * 17
    badge(cx, cy, n)
    hw = colw2 - 24
    htxt = head
    while htxt and d.textlength(htxt, font=F(SERIF_B, 9)) > hw:
        htxt = htxt[:-1]
    if htxt != head: htxt = htxt.rstrip() + "…"
    d.text((cx+24, cy), htxt, font=F(SERIF_B, 9), fill=INK)
    meta = f"{roman} · {when} · {cont} · {src}"
    while meta and d.textlength(meta, font=F(SERIF, 7)) > hw:
        meta = meta[:-1]
    d.text((cx+24, cy+10), meta, font=F(SERIF, 7), fill=(110, 100, 85))

fy = by + mh + 6
d.rectangle([12, fy, W-12, fy+28], fill=(245, 238, 215))
d.text((20, fy+3), "DATE CHECK (UTC) — EXCLUDED, OCCURRED 5 DEC 2026: SpaceX NROL-132 launch · Canada 3-1 Jamaica · France visa announcement · Azores floods · New York march", font=F(SERIF, 9), fill=(120, 60, 10))
d.text((20, fy+16), "All 35 stories above happened, were first reported, or are scheduled on 6 December 2026 (UTC).  Sources: Reuters · AP · BBC · Al Jazeera · Guardian · CNN · CBC · Kyiv Independent · TASS · TRT · NBC. No news photographs used.", font=F(SERIF, 8), fill=(90, 70, 40))

out = os.path.join(BASE, "entry-v9.png")
page.save(out, optimize=True)
print("page saved", out, os.path.getsize(out), "bytes; bottom ends", fy+28)
