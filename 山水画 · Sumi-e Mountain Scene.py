"""
山水画 – Japanese Mountain Scene
Sumi-e style. Simple turtle primitives only.
"""

import turtle, random

SCR_W, SCR_H = 700, 900
screen = turtle.Screen()
screen.setup(SCR_W, SCR_H)
screen.bgcolor("#f0e8d8")
screen.title("山水画 – Japanese Mountain Scene")
screen.tracer(0, 0)

t = turtle.Turtle()
t.hideturtle(); t.speed(0); t.penup()

# ── primitives ─────────────────────────────────────────────────────────────
def filled_rect(x, y, w, h, color):
    t.penup(); t.goto(x, y)
    t.pencolor(color); t.fillcolor(color)
    t.pendown(); t.begin_fill()
    for _ in range(2):
        t.forward(w); t.left(90)
        t.forward(h); t.left(90)
    t.end_fill(); t.penup()

def filled_tri(x1,y1, x2,y2, x3,y3, color):
    t.penup(); t.goto(x1,y1)
    t.pencolor(color); t.fillcolor(color)
    t.pendown(); t.begin_fill()
    t.goto(x2,y2); t.goto(x3,y3); t.goto(x1,y1)
    t.end_fill(); t.penup()

def filled_quad(x1,y1, x2,y2, x3,y3, x4,y4, color):
    t.penup(); t.goto(x1,y1)
    t.pencolor(color); t.fillcolor(color)
    t.pendown(); t.begin_fill()
    t.goto(x2,y2); t.goto(x3,y3); t.goto(x4,y4); t.goto(x1,y1)
    t.end_fill(); t.penup()

def filled_circle(cx, cy, r, color):
    t.penup(); t.goto(cx, cy-r)
    t.pencolor(color); t.fillcolor(color)
    t.pendown(); t.begin_fill(); t.circle(r)
    t.end_fill(); t.penup()

def hline(x1, x2, y, color, sw=1):
    t.penup(); t.goto(x1,y)
    t.pencolor(color); t.pensize(sw)
    t.pendown(); t.goto(x2,y)
    t.penup(); t.pensize(1)

def ink_line(x1,y1,x2,y2,color,sw=1):
    t.penup(); t.goto(x1,y1)
    t.pencolor(color); t.pensize(sw)
    t.pendown(); t.goto(x2,y2)
    t.penup(); t.pensize(1)

# ── 1. Sky ─────────────────────────────────────────────────────────────────
def draw_sky():
    bands = [
        "#f8f3e8","#f5f0e4","#f2ede0","#eeeadb","#ebe6d6",
        "#e7e2d1","#e3decc","#dfdac7","#dbd6c2","#d7d2bc",
        "#d3ceb7","#cfcab2","#cbc6ac","#c7c2a7","#c3bea1",
        "#bfba9b","#bbb696","#b7b290","#b3ae8a","#afa984",
    ]
    h = SCR_H // len(bands) + 2
    y = SCR_H // 2 + 5
    for c in bands:
        filled_rect(-SCR_W//2, y-h, SCR_W, h+2, c)
        y -= h

# ── 2. Sun ─────────────────────────────────────────────────────────────────
def draw_sun():
    sx, sy = 55, 230
    for r,c in [(165,"#f0bda8"),(152,"#eda090"),(138,"#ea8070"),
                (124,"#e76050"),(110,"#e40000")]:
        filled_circle(sx, sy, r, c)
    filled_circle(sx, sy, 105, "#e31010")

# ── 3. Far haze ridges ─────────────────────────────────────────────────────
def draw_haze():
    ridges = [
        ([(-350,72),(-280,130),(-200,85),(-110,145),(-20,100),
           (70,155),(158,105),(245,148),(335,100),(350,120)], 30, "#ddd7cb"),
        ([(-350,55),(-295,110),(-215,68),(-128,128),(-38,80),
           (52,138),(140,88),(228,132),(318,82),(350,100)],   15, "#d0c9bd"),
        ([(-350,40),(-308,95),(-228,52),(-145,112),(-55,62),
           (38,122),(125,72),(212,115),(302,65),(350,88)],     0, "#c4bdb1"),
    ]
    for pts, base, color in ridges:
        for i in range(len(pts)-1):
            x1,y1 = pts[i]; x2,y2 = pts[i+1]
            filled_quad(x1,base, x2,base, x2,y2, x1,y1, color)
        filled_rect(-350, -60, 700, base+62, color)

# ── 4. Mountains ───────────────────────────────────────────────────────────
def draw_mountains():

    # ── LEFT jagged cluster – 7 sharp teeth ──
    L = [
        (-332,105, -350,-300), (-305,155, -345,-272),
        (-272,188, -325,-238), (-242,148, -300,-208),
        (-210,175, -272,-180), (-180,140, -245,-150),
        (-150,160, -215,-118),
    ]
    for ax,ay,bl,br in L:
        filled_tri(bl,-44, ax,ay, ax,-44, "#747270")   # shadow left
        filled_tri(ax,ay,  br,-44, ax,-44, "#9a9490")   # lit right
        if ay>148:
            filled_tri(ax-10,ay-26, ax,ay, ax+10,ay-26, "#e8e4dc")  # snow

    # ── RIGHT jagged cluster – 7 sharp teeth ──
    R = [
        (150,160, 118,-215), (180,140, 150,-245),
        (210,175, 180,-272), (242,148, 208,-300),
        (272,188, 238,-325), (305,155, 272,-345),
        (332,105, 300,-350),
    ]
    for ax,ay,bl,br in R:
        filled_tri(bl,-44, ax,ay, ax,-44, "#747270")
        filled_tri(ax,ay,  br,-44, ax,-44, "#9a9490")
        if ay>148:
            filled_tri(ax-10,ay-26, ax,ay, ax+10,ay-26, "#e8e4dc")

    # ════════════════════════════════════════════════════════════════
    #  MT FUJI  – wide, iconic, carefully layered
    # ════════════════════════════════════════════════════════════════
    FX   = 25     # horizontal centre
    APEX = 285    # peak height  (tall)
    BASE = -44    # bottom

    L_flank = [
        (FX,    APEX),
        (FX-28, APEX-32),
        (FX-72, APEX-82),
        (FX-128,APEX-148),
        (FX-185,APEX-208),
        (FX-245,APEX-258),
        (FX-298,APEX-295),
        (FX-338,APEX-322),
        (FX-350,BASE+8),
        (FX-350,BASE),
    ]
    R_flank = [
        (FX,    APEX),
        (FX+28, APEX-32),
        (FX+72, APEX-82),
        (FX+128,APEX-148),
        (FX+185,APEX-208),
        (FX+245,APEX-258),
        (FX+298,APEX-295),
        (FX+338,APEX-322),
        (FX+350,BASE+8),
        (FX+350,BASE),
    ]

    SHADOW = "#80807c"
    LIT    = "#a09c96"

    for i in range(len(L_flank)-1):
        x1,y1 = L_flank[i]; x2,y2 = L_flank[i+1]
        filled_quad(FX,BASE, x1,y1, x2,y2, FX,BASE, SHADOW)

    for i in range(len(R_flank)-1):
        x1,y1 = R_flank[i]; x2,y2 = R_flank[i+1]
        filled_quad(FX,BASE, x1,y1, x2,y2, FX,BASE, LIT)

    for i in range(len(L_flank)-1):
        x1,y1 = L_flank[i]; x2,y2 = L_flank[i+1]
        ink_line(x1,y1, x2,y2, "#6a6866", 1)
    for i in range(len(R_flank)-1):
        x1,y1 = R_flank[i]; x2,y2 = R_flank[i+1]
        ink_line(x1,y1, x2,y2, "#888480", 1)

    lava_l = [
        (FX-22,APEX-50,  FX,APEX-28),
        (FX-45,APEX-100, FX,APEX-72),
        (FX-72,APEX-158, FX,APEX-128),
        (FX-102,APEX-215,FX,APEX-185),
        (FX-138,APEX-265,FX,APEX-240),
        (FX-178,APEX-305,FX,APEX-285),
    ]
    for x1,y1,x2,y2 in lava_l:
        ink_line(x1,y1,x2,y2,"#6a6866",1)

    lava_r = [
        (FX+22,APEX-50,  FX,APEX-28),
        (FX+45,APEX-100, FX,APEX-72),
        (FX+72,APEX-158, FX,APEX-128),
        (FX+102,APEX-215,FX,APEX-185),
        (FX+138,APEX-265,FX,APEX-240),
        (FX+178,APEX-305,FX,APEX-285),
    ]
    for x1,y1,x2,y2 in lava_r:
        ink_line(x1,y1,x2,y2,"#848280",1)

    filled_quad(FX-350,BASE,  FX+350,BASE,
                FX+320,BASE+22, FX-320,BASE+22, "#706e6a")

# ── 5. Mist ────────────────────────────────────────────────────────────────
def draw_mist():
    for y,h,c in [(-8,22,"#ece6d8"),(-24,16,"#e8e2d4"),
                  (-38,14,"#e4ded0"),(-50,12,"#e0dacb"),
                  (-60,10,"#ddd7c8"),(-70,9,"#dad4c5")]:
        filled_rect(-350, y-h, 700, h, c)

# ── 6. Banks ───────────────────────────────────────────────────────────────
def draw_banks():
    SHORE = -88
    filled_quad(-350,SHORE, -108,SHORE, -90,-44, -350,-44, "#2b2318")
    for bx,bh in [(-320,18),(-288,25),(-255,15),(-222,28),(-188,20),(-155,22)]:
        filled_tri(bx-18,SHORE, bx,SHORE+bh, bx+18,SHORE, "#231d12")
    filled_quad(350,SHORE, 108,SHORE, 90,-44, 350,-44, "#272010")
    for bx,bh in [(155,22),(188,20),(222,28),(255,15),(288,25),(320,18)]:
        filled_tri(bx-18,SHORE, bx,SHORE+bh, bx+18,SHORE, "#201a10")

# ── 7. Lake ────────────────────────────────────────────────────────────────
def draw_lake():
    SHORE=-88; BOT=-450
    filled_rect(-350,BOT,700,SHORE-BOT,"#22202c")
    filled_rect(-160,BOT,320,SHORE-BOT,"#262434")
    for hw,c in [(58,"#b01408"),(44,"#be1c12"),(32,"#cc2418"),
                 (22,"#d82e20"),(13,"#e43828"),(6,"#ee4838")]:
        filled_quad(-hw,SHORE, hw,SHORE, hw+10,BOT+40, -hw-10,BOT+40, c)
    filled_quad(-10,SHORE, 10,SHORE, 18,BOT+50, -18,BOT+50, "#f04030")
    # Reflections
    filled_tri(-120,SHORE, 25,SHORE-80, 165,SHORE, "#1c1a26")
    filled_tri(-350,SHORE, -255,SHORE-42, -105,SHORE, "#1a1824")
    filled_tri(155,SHORE, 258,SHORE-42, 350,SHORE, "#1a1824")
    # Ripples
    random.seed(42)
    rc = ["#2e2c3c","#333148","#2a2838"]
    for i in range(48):
        ry=SHORE-12-i*8
        if ry<BOT+12: break
        x1=random.randint(-340,-15); x2=min(x1+random.randint(18,70),-8)
        x3=random.randint(15,290);   x4=min(x3+random.randint(18,70),340)
        col=random.choice(rc); sw=2 if i%4==0 else 1
        hline(x1,x2,ry,col,sw); hline(x3,x4,ry,col,sw)
    hline(-350,350,SHORE,"#181610",2)

def draw_lake():
    SHORE=-88; BOT=-450
    filled_rect(-350,BOT,700,SHORE-BOT,"#22202c")
    filled_rect(-160,BOT,320,SHORE-BOT,"#262434")
    SX = 55  # match sun's horizontal position
    for hw,c in [(58,"#b01408"),(44,"#be1c12"),(32,"#cc2418"),
                 (22,"#d82e20"),(13,"#e43828"),(6,"#ee4838")]:
        filled_quad(SX-hw,SHORE, SX+hw,SHORE, SX+hw+10,BOT+40, SX-hw-10,BOT+40, c)
    filled_quad(SX-10,SHORE, SX+10,SHORE, SX+18,BOT+50, SX-18,BOT+50, "#f04030")
    # Reflections
    filled_tri(-120,SHORE, 25,SHORE-80, 165,SHORE, "#1c1a26")
    filled_tri(-350,SHORE, -255,SHORE-42, -105,SHORE, "#1a1824")
    filled_tri(155,SHORE, 258,SHORE-42, 350,SHORE, "#1a1824")
    # Ripples
    random.seed(42)
    rc = ["#2e2c3c","#333148","#2a2838"]
    for i in range(48):
        ry=SHORE-12-i*8
        if ry<BOT+12: break
        x1=random.randint(-340,-15); x2=min(x1+random.randint(18,70),-8)
        x3=random.randint(15,290);   x4=min(x3+random.randint(18,70),340)
        col=random.choice(rc); sw=2 if i%4==0 else 1
        hline(x1,x2,ry,col,sw); hline(x3,x4,ry,col,sw)
    hline(-350,350,SHORE,"#181610",2)

# ── 8. Pine trees ─────────────────────────────────────────────────────────
def pine(cx, base_y, height, col):
    tiers = 5
    for i in range(tiers):
        frac  = (tiers-i)/tiers
        width = int(height*0.40*frac)
        ty    = base_y + i*(height/tiers)*0.66
        th    = int(height/tiers*1.30)
        filled_tri(cx-width,ty, cx,ty+th, cx+width,ty, col)
    tw = max(2, height//32)
    filled_rect(cx-tw, base_y-height//8, tw*2, height//8, "#5a5248")

def draw_trees():
    tree_data_l = [
        (-318, 5,  152, "#5e6858"), (-292,-8, 185, "#626c5c"),
        (-262,-18, 158, "#586252"), (-230, 4,  200, "#646e5e"),
        (-200,-10, 138, "#606a5a"),
    ]
    for cx,by,h,col in tree_data_l:
        pine(cx,by,h,col)

    tree_data_r = [
        (200, 12, 205, "#5e6858"), (228,  2, 165, "#626c5c"),
        (260,  8, 188, "#586252"), (288, -2, 148, "#646e5e"),
        (315,  5, 158, "#606a5a"),
    ]
    for cx,by,h,col in tree_data_r:
        pine(cx,by,h,col)

# ── 9. Birds ───────────────────────────────────────────────────────────────
def bird(cx, cy, span=16):
    """Brush-stroke birds: two curved wing strokes."""
    t.penup()
    t.pensize(2)
    t.pencolor("#1a1510")
    # Left wing
    t.goto(cx - span, cy + span * 0.40)
    t.pendown()
    t.goto(cx - span * 0.38, cy + span * 0.08)
    t.goto(cx, cy)
    # Right wing
    t.goto(cx + span * 0.38, cy + span * 0.08)
    t.goto(cx + span, cy + span * 0.40)
    t.penup()
    t.pensize(1)

def draw_birds():
    flock = [
        (-268, 305, 17), (-238, 321, 13), (-205, 308, 11),
        ( 208, 292, 18), ( 248, 308, 14), ( 282, 295, 11),
        (-172, 330,  9),
    ]
    for bx, by, sz in flock:
        bird(bx, by, sz)

# ── 10. Ink texture ────────────────────────────────────────────────────────
def draw_texture():
    random.seed(2024)
    for _ in range(65):
        x=random.randint(-340,340); y=random.randint(-75,270)
        r=random.choice([1,1,2,2,3])
        g=random.randint(14,55)
        filled_circle(x,y,r,f"#{g:02x}{g:02x}{g:02x}")

# ── render ─────────────────────────────────────────────────────────────────
def render():
    print("Rendering…")
    draw_sky(); draw_sun(); draw_haze(); draw_mountains()
    draw_mist(); draw_banks(); draw_lake(); draw_trees()
    draw_birds(); draw_texture()
    screen.update()
    print("Done – close window to exit.")
    turtle.done()

render()
