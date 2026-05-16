"""
╔══════════════════════════════════════════════════════════════════╗
║   山水画  –  Japanese Mountain Scene                              ║
║   Sumi-e Ink Wash Style  ·  Python Turtle Graphics               ║
╚══════════════════════════════════════════════════════════════════╝

Layers (back → front):
  1.  Warm washi-paper gradient sky
  2.  Distant haze mountains  (wide)
  3.  Red sun with glow corona
  4.  Mid-ground mountain range  (wide, dominant peaks)
  5.  Atmospheric mist bands
  6.  Dark near terrain / banks
  7.  Calm lake  (with sun reflection + ripples)
  8.  Pine tree clusters
  9.  Ink-wash splatters
 10.  Flying birds
"""

import turtle
import math
import random

# ── Screen ─────────────────────────────────────────────────────────────────
SCR_W, SCR_H = 700, 940
screen = turtle.Screen()
screen.setup(SCR_W, SCR_H)
screen.bgcolor("#f2ece0")
screen.title("山水画  –  Japanese Mountain Scene")
screen.tracer(0, 0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)
t.penup()

# ── Primitives ─────────────────────────────────────────────────────────────

def poly(pts, fill, stroke=None, sw=1):
    if len(pts) < 2:
        return
    t.penup()
    t.goto(pts[0])
    t.pensize(sw)
    t.pencolor(stroke or fill)
    t.fillcolor(fill)
    t.pendown()
    t.begin_fill()
    for p in pts[1:]:
        t.goto(p)
    t.goto(pts[0])
    t.end_fill()
    t.penup()


def disc(cx, cy, r, fill, stroke=None, sw=1):
    t.penup()
    t.goto(cx, cy - r)
    t.pendown()
    t.pensize(sw)
    t.pencolor(stroke or fill)
    t.fillcolor(fill)
    t.begin_fill()
    t.circle(r)
    t.end_fill()
    t.penup()


def hline(x1, x2, y, color, sw=1):
    t.penup()
    t.goto(x1, y)
    t.pensize(sw)
    t.pencolor(color)
    t.pendown()
    t.goto(x2, y)
    t.penup()


def hstrip(y, h, color):
    poly([(-SCR_W//2, y), (SCR_W//2, y),
          (SCR_W//2, y - h), (-SCR_W//2, y - h)], color)


def draw_stroke(x1, y1, x2, y2, color, sw=1):
    t.penup()
    t.goto(x1, y1)
    t.pensize(sw)
    t.pencolor(color)
    t.pendown()
    t.goto(x2, y2)
    t.penup()


# ── 1. Washi-paper sky gradient ────────────────────────────────────────────
def layer_sky():
    bands = [
        "#f7f2e7", "#f5f0e3", "#f3eddf", "#f1eadb", "#eee7d7",
        "#ece4d3", "#e9e1cf", "#e7decb", "#e4dbc7", "#e2d8c3",
        "#dfd5bf", "#ddd2bb", "#dacfb7", "#d8ccb3", "#d5c9af",
        "#d3c6ab", "#d0c3a7", "#cec0a3", "#cbbd9f", "#c9ba9b",
        "#c7b797", "#c4b493", "#c2b18f", "#bfae8b", "#bdab87",
    ]
    strip_h = SCR_H // len(bands) + 2
    top = SCR_H // 2 + 10
    for color in bands:
        hstrip(top, strip_h, color)
        top -= strip_h


# ── 2. Distant haze mountains  (very wide, low horizon) ───────────────────
def layer_haze_mountains():
    poly([(-350, 45),
          (-310, 145), (-248, 88), (-175, 168),
          (-95,  112), (-10,  185), (72,   125),
          (155,  178), (238,  108), (318,  155),
          (350, 100),  (350,  45)], "#ddd6ca")

    poly([(-350, 22),
          (-320, 118), (-265, 65), (-200, 138),
          (-120, 85),  (-32,  158), (55,   100),
          (142,  152), (225,  84),  (312,  130),
          (350,  75),  (350,  22)], "#d5cec2")


# ── 3. Red Sun with soft corona ────────────────────────────────────────────
def layer_sun():
    SX, SY = 40, 235

    glow = [
        (178, "#f2c5ad"), (168, "#efb49a"), (158, "#eda088"),
        (147, "#eb8c76"), (136, "#e97862"), (125, "#e7624c"),
        (114, "#e54836"),
    ]
    for r, c in glow:
        disc(SX, SY, r, c)

    disc(SX, SY, 110, "#e61e14")

    splash = [
        (SX + 114, SY + 24), (SX + 143, SY + 11),
        (SX + 130, SY - 3),  (SX + 151, SY - 19),
        (SX + 135, SY - 34), (SX + 118, SY - 24),
        (SX + 122, SY - 44), (SX + 106, SY - 29),
    ]
    poly(splash, "#e61e14")
    disc(SX - 20, SY + 20, 30, "#f03222")


# ── 4. Mid-ground mountains  (wide, dramatic, layered) ────────────────────
def layer_mid_mountains():
    # Widest back ridge
    poly([(-350, -20),
          (-350, 35),
          (-295, 98),  (-228, 28), (-158, 118),
          (-82,  48),  (-15,  155), (52,   68),
          (128,  138), (205,  52),  (278,  118),
          (340,  55),  (350,  35),
          (350,  -20)], "#b2aca2")

    # Second mass
    poly([(-350, -30),
          (-312, 62),  (-252, 8),  (-185, 102),
          (-108, 38),  (-42,  128), (28,   48),
          (105,  115), (178,  35),  (252,  102),
          (320,  40),  (350,  20),
          (350,  -30)], "#a29c92")

    # Central dominant peak – wide base
    poly([(-135, -38), (28, 305), (190, -38)], "#979188")

    # Left wide peak
    poly([(-350, -38), (-255, 148), (-165, 58),
          (-80, 138), (-38, -38)], "#9e9890")

    # Right wide peak
    poly([(50, -38), (148, 162), (238, 72),
          (318, 138), (350, 88), (350, -38)], "#9e9890")

    # Snow cap – central peak
    poly([(-20, 250), (28, 305), (76, 250),
          (54,  224),  (28, 242), (2,   222)], "#eae6de")
    poly([(2,  222), (28, 242), (54, 224),
          (38, 205), (28, 218), (17, 203)], "#e4e0d8")

    # Snow – left peak
    poly([(-272, 122), (-255, 148), (-238, 120),
          (-245, 104), (-255, 116)], "#e6e2da")

    # Snow – right peak
    poly([(132, 136), (148, 162), (165, 135),
          (158, 118), (148, 130)], "#e6e2da")



# ── 5. Atmospheric mist bands ──────────────────────────────────────────────
def layer_mist():
    layers = [
        (-15, 24, "#e8e2d4"), (-28, 20, "#ede7d9"),
        (-40, 17, "#e3ddd0"), (-52, 14, "#e9e4d6"),
        (-64, 12, "#e0dace"), (-75, 10, "#e6e1d3"),
    ]
    for y, h, c in layers:
        hstrip(y, h, c)


# ── 6. Dark near terrain / lake banks ─────────────────────────────────────
def layer_banks():
    SHORE = -90   # y where land meets water

    # Left bank
    poly([(-350, -470), (-350, -58),
          (-305, 15),  (-258, -18), (-215, 50),
          (-178, -5),  (-148, 45),  (-122, 10),
          (-105, SHORE),
          (-350, SHORE)], "#2b2318")

    poly([(-350, -470), (-350, -48),
          (-310, 12),  (-265, -12), (-225, 44),
          (-190, 0),   (-160, 42),  (-132, 5),
          (-112, SHORE), (-350, SHORE)], "#231d12")

    # Right bank
    poly([(350, -470), (350, -48),
          (308, 20),   (262, -14), (218, 48),
          (182, -2),   (152, 44),  (125, 12),
          (108, SHORE),  (350, SHORE)], "#272010")

    poly([(350, -470), (350, -35),
          (315, 18),   (270, -10), (228, 46),
          (192, 2),    (160, 42),  (132, 10),
          (112, SHORE), (350, SHORE)], "#201a10")


# ── 7. Calm lake ───────────────────────────────────────────────────────────
def layer_lake():
    SHORE = -90
    BOTTOM = -470

    # Water body – deep ink blue
    poly([(-350, SHORE), (350, SHORE),
          (350, BOTTOM), (-350, BOTTOM)], "#22202c")

    # Subtle lighter centre (water depth illusion)
    poly([(-180, SHORE), (180, SHORE),
          (220, BOTTOM), (-220, BOTTOM)], "#262434")

    # ── Sun reflection column ──
    refl = [
        (62, "#b41408"), (48, "#c01c12"), (36, "#cc2418"),
        (24, "#d82e20"), (15, "#e43828"), (8,  "#ee4838"),
    ]
    for hw, c in refl:
        poly([(-hw,     SHORE - 2),
              ( hw,     SHORE - 2),
              ( hw + 10, BOTTOM + 30),
              (-hw - 10, BOTTOM + 30)], c)

    # Bright shimmer centre strip
    poly([(-14, SHORE - 2), (14, SHORE - 2),
          (22, BOTTOM + 40), (-22, BOTTOM + 40)], "#f04030")

    # ── Reflected mountain silhouettes ──
    # Central peak
    poly([(-95, SHORE), (28, SHORE - 88), (150, SHORE)], "#1c1a26")
    # Left peak
    poly([(-350, SHORE), (-258, SHORE - 52),
          (-170, SHORE - 14), (-82, SHORE - 44),
          (-42,  SHORE)], "#1a1824")
    # Right peak
    poly([(55,  SHORE), (148, SHORE - 56),
          (240, SHORE - 18), (318, SHORE - 42),
          (350, SHORE - 26), (350, SHORE)], "#1a1824")

    # ── Ripple lines across water ──
    random.seed(42)
    ripple_cols = ["#2e2c3c", "#333148", "#2a2838", "#302e42"]
    for i in range(52):
        ry = SHORE - 14 - i * 8
        if ry < BOTTOM + 15:
            break
        # Two or three segments per row with gaps
        x1 = random.randint(-340, -15)
        x2 = x1 + random.randint(18, 75)
        x3 = random.randint(15, 290)
        x4 = x3 + random.randint(18, 75)
        col = random.choice(ripple_cols)
        sw  = 2 if i % 4 == 0 else 1
        hline(x1, min(x2, -8), ry, col, sw)
        hline(max(x3, 8), min(x4, 340), ry, col, sw)

    # ── Bright shimmer glints ──
    random.seed(77)
    for _ in range(38):
        gx  = random.randint(-310, 310)
        gy  = random.randint(BOTTOM + 20, SHORE - 15)
        gw  = random.randint(4, 22)
        hline(gx, gx + gw, gy, "#3c3a50", 1)

    # Near-reflection ripple overlay (darkens reflection edges)
    for i in range(10):
        ry  = SHORE - 8 - i * 9
        col = "#1e1c2a"
        hline(-350, -115 + i * 4, ry, col, 2)
        hline(115 - i * 4, 350, ry, col, 2)

    # Shore edge line
    draw_stroke(-350, SHORE, 350, SHORE, "#181610", 2)


# ── 8. Pine trees ──────────────────────────────────────────────────────────
def pine(cx, base_y, height, col="#19140f"):
    tiers = 6
    for i in range(tiers):
        frac  = (tiers - i) / tiers
        width = int(height * 0.46 * frac)
        ty    = base_y + i * (height / tiers) * 0.70
        th    = int(height / tiers * 1.40)
        poly([(cx - width, ty), (cx, ty + th), (cx + width, ty)], col)
    tw = max(3, height // 30)
    poly([(cx - tw, base_y), (cx + tw, base_y),
          (cx + tw - 1, base_y - height // 6),
          (cx - tw + 1, base_y - height // 6)], "#120d08")


def layer_trees():
    # Left cluster
    pine(-318, 8,  168, "#181210")
    pine(-290, -8, 202, "#1a1510")
    pine(-260, -18, 172, "#161110")
    pine(-228, 5,  222, "#1c1712")
    pine(-198, -10, 148, "#191410")

    # Right cluster
    pine(198,  14, 228, "#171210")
    pine(226,  2,  180, "#1c1812")
    pine(258,  8,  205, "#181310")
    pine(286,  -2, 162, "#1d1814")
    pine(314,  5,  175, "#191410")


# ── 9. Ink-wash splatters ─────────────────────────────────────────────────
def layer_ink_texture():
    random.seed(2024)
    for _ in range(90):
        x = random.randint(-340, 340)
        y = random.randint(-80, 300)
        r = random.choice([1, 1, 1, 2, 2, 3])
        g = random.randint(12, 60)
        c = f"#{g:02x}{g:02x}{g:02x}"
        disc(x, y, r, c)
    for _ in range(30):
        x = random.randint(-200, 200)
        y = random.randint(20, 250)
        r = random.randint(2, 5)
        g = random.randint(130, 160)
        c = f"#{g:02x}{g-4:02x}{g-8:02x}"
        disc(x, y, r, c)


# ── 10. Flying birds ───────────────────────────────────────────────────────
def bird(cx, cy, span=16):
    t.penup()
    t.pensize(2)
    t.pencolor("#1a1510")
    t.goto(cx - span, cy + span * 0.40)
    t.pendown()
    t.goto(cx - span * 0.38, cy + span * 0.08)
    t.goto(cx, cy)
    t.goto(cx + span * 0.38, cy + span * 0.08)
    t.goto(cx + span, cy + span * 0.40)
    t.penup()


def layer_birds():
    flock = [
        (-192, 315, 20), (-154, 332, 15), (-118, 318, 13),
        ( 210, 296, 18), ( 252, 312, 14), ( 288, 298, 11),
        ( -68, 344, 10),
    ]
    for bx, by, sz in flock:
        bird(bx, by, sz)


# ══════════════════════════════════════════════════════════════════════════════
#  COMPOSE & RENDER
# ══════════════════════════════════════════════════════════════════════════════
def render():
    print("Rendering… please wait.")

    layer_sky()
    layer_haze_mountains()
    layer_sun()
    layer_mid_mountains()
    layer_mist()
    layer_banks()
    layer_lake()
    layer_trees()
    layer_ink_texture()
    layer_birds()

    screen.update()
    print("Done!  Close the window to exit.")
    turtle.done()


render()
