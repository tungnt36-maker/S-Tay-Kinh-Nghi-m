# -*- coding: utf-8 -*-
"""Hình tự vẽ có chuyển động (SVG) cho 2 bài học bằng hình: 'Thở bụng' và 'Giọng trẻ trung'.
Vẽ mỗi hình ở 2 trạng thái (bụng xẹp – bụng phồng, mặt thường – mặt cười) rồi cho SVG chuyển qua lại, nên hình nhẹ và chạy được khi mất mạng."""
import html
import math

e = lambda s: html.escape(str(s), quote=True)
h = lambda s: tuple(int(s[i:i + 2], 16) / 255 for i in (0, 2, 4))
PANEL, INK, MUT = h("F1F8F7"), h("12343B"), h("4C6B71")
SK, SKD, HAIR, SH, SHD, PT = h("F1C3A0"), h("DDA682"), h("33262B"), h("3E8E86"), h("2F736D"), h("24505A")
AIR, DIA, BAD, OK = h("2B7FD4"), h("F0803C"), h("C9403A"), h("1F8A5B")
cl = lambda x: max(0, min(1, x))
# độ cao giọng (Hz) và độ to đo từ câu đọc mẫu trong video
DO_CAO = {"flat": [0, 228, 229, 229, 229, 231, 235, 241, 243, 240, 236, 232, 229, 226, 224, 221, 221, 221, 216, 209, 205, 202, 197, 199, 205, 208, 212, 215, 217, 226, 233, 231, 228, 232, 236, 238, 235, 229, 226, 225, 221, 212, 211, 220, 227, 228, 228, 227, 225, 221, 219, 219, 219, 220, 221, 223, 226, 233, 242, 236, 230, 233, 232, 229, 223, 214, 208, 202, 197, 192, 188, 182, 180, 178, 173, 0, 0, 0, 0], "live": [0, 303, 308, 311, 312, 320, 341, 372, 385, 371, 345, 326, 310, 297, 285, 273, 271, 270, 249, 221, 204, 196, 176, 183, 203, 216, 233, 246, 260, 305, 356, 357, 343, 376, 399, 412, 396, 360, 339, 332, 316, 269, 263, 309, 348, 353, 352, 347, 333, 310, 294, 287, 279, 276, 276, 281, 295, 330, 379, 346, 314, 331, 326, 312, 282, 243, 215, 194, 176, 160, 148, 141, 0, 131, 0, 0, 0, 0, 0], "emp": [0, 274, 277, 279, 279, 284, 296, 314, 321, 313, 299, 287, 278, 271, 263, 256, 255, 254, 241, 223, 211, 206, 193, 197, 211, 220, 232, 242, 256, 295, 342, 360, 363, 391, 410, 419, 409, 383, 369, 364, 352, 317, 312, 347, 375, 379, 378, 374, 363, 342, 322, 304, 283, 269, 262, 262, 270, 290, 318, 299, 281, 291, 288, 279, 262, 237, 219, 205, 193, 181, 172, 159, 155, 151, 145, 0, 0, 0, 0]}
DO_TO = {"drop": [0.34, 0.85, 0.92, 0.74, 0.5, 0.34, 0.74, 1.0, 0.8, 0.66, 0.33, 0.05, 0.24, 0.59, 0.72, 0.65, 0.53, 0.38, 0.35, 0.43, 0.62, 0.59, 0.56, 0.57, 0.38, 0.2, 0.39, 0.2, 0.15, 0.19, 0.22, 0.26, 0.25, 0.2, 0.24, 0.25, 0.19, 0.13, 0.05, 0.01, 0.0, 0.0, 0.0, 0.0], "full": [0.36, 0.79, 0.85, 0.72, 0.49, 0.35, 0.73, 1.0, 0.81, 0.65, 0.35, 0.06, 0.24, 0.56, 0.68, 0.63, 0.52, 0.37, 0.35, 0.45, 0.66, 0.66, 0.66, 0.7, 0.48, 0.29, 0.54, 0.33, 0.25, 0.35, 0.43, 0.56, 0.59, 0.54, 0.67, 0.75, 0.66, 0.52, 0.22, 0.04, 0.01, 0.0, 0.0, 0.0]}


class But:
    """Bút vẽ ghi lại nét thành đường SVG."""
    def __init__(s):
        s.m = (1, 0, 0, 1, 0, 0); s.st = []; s.p = []; s.ra = []; s.lw = 1; s.cap = 0; s.join = 0; s.mau = ("#000", 1); s.kep = None; s.cu = None
    def save(s): s.st.append((s.m, s.kep))
    def restore(s): s.m, s.kep = s.st.pop()
    def _n(s, b):
        a = s.m; s.m = (a[0]*b[0]+a[2]*b[1], a[1]*b[0]+a[3]*b[1], a[0]*b[2]+a[2]*b[3], a[1]*b[2]+a[3]*b[3], a[0]*b[4]+a[2]*b[5]+a[4], a[1]*b[4]+a[3]*b[5]+a[5])
    def translate(s, x, y): s._n((1, 0, 0, 1, x, y))
    def scale(s, x, y): s._n((x, 0, 0, y, 0, 0))
    def rotate(s, r): s._n((math.cos(r), math.sin(r), -math.sin(r), math.cos(r), 0, 0))
    def _q(s, *v):
        a = s.m; o = []
        for i in range(0, len(v), 2):
            x, y = v[i], v[i+1]; o.append(f"{round(a[0]*x+a[2]*y+a[4], 1):g} {round(a[1]*x+a[3]*y+a[5], 1):g}")
        return " ".join(o)
    def new_path(s): s.p = []; s.cu = None
    def new_sub_path(s): s.cu = None
    def close_path(s): s.p.append("Z")
    def move_to(s, x, y): s.p.append("M" + s._q(x, y)); s.cu = 1
    def line_to(s, x, y): s.p.append(("L" if s.cu else "M") + s._q(x, y)); s.cu = 1
    def curve_to(s, *v): s.p.append("C" + s._q(*v))
    def arc(s, x, y, r, a, b):
        b = min(b, a + 2 * math.pi); n = max(1, math.ceil((b - a) / (math.pi / 2) - .01)); d = (b - a) / n; k = 4 / 3 * math.tan(d / 4)
        s.line_to(x + r * math.cos(a), y + r * math.sin(a))
        for i in range(n):
            u = a + i * d; v = u + d
            s.curve_to(x+r*(math.cos(u)-k*math.sin(u)), y+r*(math.sin(u)+k*math.cos(u)), x+r*(math.cos(v)+k*math.sin(v)), y+r*(math.sin(v)-k*math.cos(v)), x+r*math.cos(v), y+r*math.sin(v))
    def set_source_rgba(s, r, g, b, a=1): s.mau = ("#%02x%02x%02x" % tuple(round(255 * q) for q in (r, g, b)), round(a, 2))
    set_source_rgb = set_source_rgba
    def set_line_width(s, w): s.lw = w
    def set_line_cap(s, c): s.cap = c
    def set_line_join(s, c): s.join = c
    def _ghi(s, loai):
        w = round(s.lw * math.sqrt(abs(s.m[0]*s.m[3]-s.m[1]*s.m[2])), 1); s.ra.append((loai, "".join(s.p), s.mau, w, s.cap, s.kep))
    def fill_preserve(s): s._ghi("f")
    def fill(s): s._ghi("f"); s.new_path()
    def stroke(s): s._ghi("s"); s.new_path()
    def clip(s): s.ra.append(("k", "".join(s.p), s.mau, 0, 0, None)); s.kep = len(s.ra) - 1; s.new_path()


def rr(c,x,y,w,hh,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+hh-r,r,0,math.pi/2);c.arc(x+r,y+hh-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def arrow(c,x,y,d,a,col=DIA):
    if a<=0:return
    c.set_source_rgba(*col,a);c.set_line_width(14);c.set_line_cap(1);c.set_line_join(1)
    c.move_to(x,y);c.line_to(x+74*d,y);c.stroke();c.move_to(x+46*d,y-28);c.line_to(x+74*d,y);c.line_to(x+46*d,y+28);c.stroke()
def limb(c,pts,w,col):
    c.set_line_width(w);c.set_line_cap(1);c.set_line_join(1);c.set_source_rgb(*col);c.move_to(*pts[0])
    for p in pts[1:]:c.line_to(*p)
    c.stroke()
def hand(c,x,y,ang):
    c.save();c.translate(x,y);c.rotate(ang);c.set_source_rgb(*SK);rr(c,-14,-19,62,36,17);c.fill()
    c.set_source_rgb(*SKD);c.set_line_width(2.5)
    for q in(-7,3):c.move_to(24,q);c.line_to(44,q);c.stroke()
    c.restore()
def along(P,u):
    S=[math.dist(P[i],P[i+1]) for i in range(len(P)-1)];d=u*sum(S)
    for i,s in enumerate(S):
        if d<=s:k=d/s;return P[i][0]+(P[i+1][0]-P[i][0])*k,P[i][1]+(P[i+1][1]-P[i][1])*k
        d-=s
    return P[-1]
IN=[(235,-425),(98,-408),(20,-404),(-5,-330),(-5,-262),(-2,-170)]
OUT=[(-2,-170),(-5,-262),(-5,-330),(20,-392),(80,-386),(235,-372)]
def side(c,b,s=0,arm='back',legs=False,mouth=0,flow=0,t=0,chest=0,quan=400):
    """b belly 0..1, s shoulder lift px, flow +1 in / -1 out"""
    k=chest
    if legs:
        limb(c,[(-30,140),(150,330),(-78,470)],92,PT);limb(c,[(-78,470),(-82,488)],50,SK);limb(c,[(-84,498),(-10,512)],40,SK)
    if arm=='two':   # far arm, hand on chest
        pass
    # neck + head
    c.set_source_rgb(*SKD);c.move_to(-44,-380);c.line_to(-50,-285);c.line_to(34,-285);c.line_to(26,-350);c.close_path();c.fill()
    c.set_source_rgb(*HAIR);c.arc(-98,-478,40,0,7);c.fill()
    c.set_source_rgb(*SK);c.move_to(-40,-335);c.line_to(24,-338);c.curve_to(40,-338,70,-336,76,-354);c.curve_to(80,-364,74,-372,78,-378)
    c.line_to(70-3*mouth,-386);c.line_to(82,-394);c.curve_to(84,-402,76,-404,78,-409);c.curve_to(92,-408,102,-412,96,-420);c.curve_to(88,-434,76,-444,76,-456)
    c.curve_to(82,-500,60,-540,5,-540);c.curve_to(-60,-540,-85,-490,-78,-430);c.curve_to(-74,-390,-50,-370,-40,-335);c.fill()
    if mouth>0:
        c.set_source_rgb(*h('8C3B36'));c.save();c.translate(73,-386);c.scale(10,2+8*mouth);c.arc(0,0,1,0,7);c.restore();c.fill()
    else:
        c.set_source_rgb(*h('B5654F'));c.set_line_width(4);c.set_line_cap(1);c.move_to(58,-385);c.line_to(75,-386);c.stroke()
    c.set_source_rgb(*HAIR);c.move_to(77,-470);c.curve_to(84,-515,50,-552,0,-550);c.curve_to(-70,-548,-96,-490,-84,-425);c.curve_to(-78,-385,-60,-365,-44,-352)
    c.curve_to(-20,-372,-8,-400,-6,-440);c.curve_to(20,-452,48,-478,52,-498);c.curve_to(58,-484,66,-474,77,-470);c.fill()
    c.set_source_rgb(*SK);c.save();c.translate(-2,-425);c.scale(13,19);c.arc(0,0,1,0,7);c.restore();c.fill()
    c.set_source_rgb(*INK);c.set_line_width(4.5);c.arc(54,-446,9,.2,math.pi-.2);c.stroke();c.set_line_width(4);c.move_to(42,-470);c.curve_to(50,-477,60,-477,67,-471);c.stroke()
    # trousers
    c.set_source_rgb(*PT);c.move_to(-108,110);c.curve_to(-125,170,-112,220,-100,quan if not legs else 185);c.line_to(82,quan if not legs else 185);c.curve_to(96,250,96,180,82+6*b,105);c.close_path();c.fill()
    if legs:limb(c,[(-22,140),(168,318),(-64,470)],98,PT)
    # shirt
    def shirt():
        c.move_to(-46,-308);c.curve_to(-60,-288-s,-98,-285-s,-102,-215-s);c.curve_to(-110,-130,-62,-70,-64,0);c.curve_to(-66,50,-112,80,-112,138)
        c.line_to(84+6*b,138);c.curve_to(88+20*b,105,76+39*b,75,72+40*b,25);c.curve_to(70+38*b,-25,70+12*b,-65,76+8*k,-92)
        c.curve_to(98+12*k,-115,100+16*k,-162,80+14*k,-208-s);c.curve_to(66,-252-s,34,-275-s,28,-308);c.curve_to(10,-290,-25,-290,-46,-308);c.close_path()
    shirt();c.set_source_rgb(*SH);c.fill()
    c.save();shirt();c.clip()
    # inner view
    y=-168+112*b;kx=10*k
    def dia(mv):
        (c.move_to if mv else c.line_to)(-66,-28);c.curve_to(-46,y,34+kx,y-8,74+kx,-62)
    c.move_to(-4,-268-s*.5);c.curve_to(-62,-262-s*.5,-80,-150,-66,-28);dia(False);c.curve_to(84+kx,-150,54+kx,-258-s*.5,-4,-268-s*.5);c.close_path()
    c.set_source_rgb(*h('CFE5F7'));c.fill_preserve();lv=cl(max(b,k*.55));c.set_source_rgba(*AIR,.12+.62*lv);c.fill()
    c.restore()
    c.set_line_cap(1);c.set_source_rgba(*h('9CC6EC'),1);c.set_line_width(13);c.move_to(-5,-286);c.line_to(-5,-262-s*.5);c.stroke()
    dia(True);c.set_source_rgb(*DIA);c.set_line_width(11);c.stroke()
    bx=72+40*b
    if arm=='back':
        limb(c,[(-52,-222-s),(-98,-60),(-84,70)],50,SHD);hand(c,-82,92,1.5)
    if arm=='belly':
        limb(c,[(-52,-222-s),(-92,10)],52,SHD);limb(c,[(-92,10),(bx-62,46)],40,SHD);hand(c,bx-46,44,-.08)
    if arm=='two':
        limb(c,[(-52,-215),(-84,-20)],50,SHD);limb(c,[(-84,-20),(bx-52,34)],40,SHD);hand(c,bx+4,14,1.5)
        limb(c,[(-30,-215),(20,-190),(84,-186)],34,SHD);hand(c,100+6*k,-176,1.5)
def face(c,sm=0,mo=0,t=0,vib=0):
    """front view: sm smile 0..1, mo mouth opening 0..1"""
    el=lambda x,y,a,b,co:(c.save(),c.translate(x,y),c.scale(a,b),c.new_path(),c.arc(0,0,1,0,7),c.restore(),c.set_source_rgb(*co),c.fill())
    el(0,-205,62,56,HAIR);el(0,-15,158,186,HAIR)
    c.set_source_rgb(*SKD);rr(c,-48,90,96,130,30);c.fill()
    c.set_source_rgb(*SH);c.move_to(-60,190);c.curve_to(-150,212,-232,232,-246,420);c.line_to(246,420);c.curve_to(232,232,150,212,60,190);c.curve_to(40,232,-40,232,-60,190);c.fill()
    el(-132,10,20,32,SKD);el(132,10,20,32,SKD)
    c.set_source_rgb(*SK);c.move_to(-128,-40);c.curve_to(-132,80,-90,158,0,162);c.curve_to(90,158,132,80,128,-40);c.curve_to(120,-150,-120,-150,-128,-40);c.fill()
    c.set_source_rgb(*HAIR);c.move_to(-140,0);c.curve_to(-120,-40,-70,-70,-20,-122);c.curve_to(30,-80,110,-60,140,0);c.curve_to(160,-190,-160,-190,-140,0);c.fill()
    bl=t%3.1>2.96
    for s in(-1,1):
        c.set_source_rgb(*INK);c.set_line_cap(1)
        if bl:c.set_line_width(6);c.move_to(s*54-15,12);c.line_to(s*54+15,12);c.stroke()
        else:el(s*54,8,11,14-3*sm,INK);el(s*54+4,3,3.5,3.5,PANEL)
        c.set_source_rgb(*HAIR);c.set_line_width(7);y=-32-7*sm;c.move_to(s*32,y+3);c.curve_to(s*45,y-7,s*62,y-7,s*78,y+3);c.stroke()
        c.set_source_rgba(*h('E8836F'),.18+.35*sm);c.save();c.translate(s*80,62-6*sm);c.scale(24,16);c.new_path();c.arc(0,0,1,0,7);c.restore();c.fill()
    c.set_source_rgb(*SKD);c.set_line_width(5);c.move_to(-9,50);c.curve_to(-4,57,4,57,9,50);c.stroke()
    w=34+20*sm;y=100-11*sm;dip=28*sm-3
    c.set_line_cap(1);c.set_line_join(1)
    if mo>.04:
        c.move_to(-w,y);c.curve_to(-w*.5,y+dip*.55,w*.5,y+dip*.55,w,y);c.curve_to(w*.6,y+dip+8+38*mo,-w*.6,y+dip+8+38*mo,-w,y);c.close_path()
        c.set_source_rgb(*h('8C3B36'));c.fill_preserve();c.set_source_rgb(*h('B5554A'));c.set_line_width(6);c.stroke()
    else:
        c.set_source_rgb(*h('B5554A'));c.set_line_width(8);c.move_to(-w,y);c.curve_to(-w*.5,y+dip*1.3,w*.5,y+dip*1.3,w,y);c.stroke()
    if vib:
        for i in range(3):
            u=(i/3+t*.9)%1
            for s in(-1,1):
                c.new_path();c.set_line_width(8);c.set_source_rgba(*AIR,vib*min(1,5*u)*(1-u))
                if s>0:c.arc(0,30,172+90*u,-.5,.5)
                else:c.arc(0,30,172+90*u,math.pi-.5,math.pi+.5)
                c.stroke()


# ---------- ghép thành SVG ----------
_id = [0]
HIT_THO = ("0;.4;1", 10)      # hít 4 giây, thở 6 giây


def anh(ve, a, b=None, nhip=HIT_THO, w=480, hh=400, them="", mota="", giu=False):
    """ve(but, trạng_thái): vẽ một hình; có b thì chuyển động a → b → a theo nhịp."""
    _id[0] += 1
    n = f"hoc{_id[0]}"
    A, B = But(), But()
    ve(A, a)
    ve(B, a if b is None else b)
    assert len(A.ra) == len(B.ra), mota
    kt, dur = nhip
    sp = "" if giu else ' calcMode="spline" keySplines=".4 0 .6 1;.3 0 .6 1"'
    def dong(attr, x, y):
        v = f"{x};{y};{y};{x};{x}" if giu else f"{x};{y};{x}"
        return f'<animate attributeName="{attr}" dur="{dur}s" repeatCount="indefinite" keyTimes="{kt}"{sp} values="{v}"/>' if x != y else ""
    o = [f'<svg viewBox="0 0 {w} {hh}" role="img" aria-label="{e(mota)}" style="width:100%;height:auto;display:block;border-radius:12px"><rect width="{w}" height="{hh}" fill="#f1f8f7"/>']
    for i, (p, q) in enumerate(zip(A.ra, B.ra)):
        an = dong("d", p[1], q[1])
        k = f' clip-path="url(#{n}k{p[5]})"' if p[5] is not None else ""
        if p[0] == "k":
            o.append(f'<clipPath id="{n}k{i}"><path d="{p[1]}">{an}</path></clipPath>')
        elif p[0] == "f":
            op = f' fill-opacity="{p[2][1]}"' if p[2][1] != 1 or q[2][1] != 1 else ""
            o.append(f'<path d="{p[1]}" fill="{p[2][0]}"{op}{k}>{an}{dong("fill-opacity", p[2][1], q[2][1])}</path>')
        else:
            op = f' stroke-opacity="{p[2][1]}"' if p[2][1] != 1 or q[2][1] != 1 else ""
            r = ' stroke-linecap="round" stroke-linejoin="round"' if p[4] else ""
            o.append(f'<path d="{p[1]}" fill="none" stroke="{p[2][0]}" stroke-width="{p[3]:g}"{r}{op}{k}>{an}{dong("stroke-opacity", p[2][1], q[2][1])}</path>')
    return "".join(o) + them + "</svg>"


def chu(x, y, s, cỡ=22, mau="#12343b", neo="middle", an=""):
    return f'<text x="{x}" y="{y}" font-size="{cỡ}" font-weight="700" fill="{mau}" text-anchor="{neo}">{e(s)}{an}</text>'


def _hien(tu, den, dur=10):
    """chỉ hiện chữ trong khoảng tu..den (phần của vòng lặp)"""
    v = ("1;1;0;0", f"0;{den};{den + .01};1") if tu == 0 else ("0;0;1;1", f"0;{tu};{tu + .01};1")
    return f'<animate attributeName="opacity" dur="{dur}s" repeatCount="indefinite" values="{v[0]}" keyTimes="{v[1]}"/>'


def nhip_tho(x, y, cỡ=26, vao="HÍT VÀO 4 giây", ra="THỞ RA 6 giây"):
    return (chu(x, y, vao, cỡ, "#2b7fd4", an=_hien(0, .4)) +
            f'<text x="{x}" y="{y}" font-size="{cỡ}" font-weight="700" fill="#d9641c" text-anchor="middle" opacity="0">{e(ra)}{_hien(.41, 1)}</text>')


def _duong(P, x, y, s, xoay=False):
    f = (lambda p: (x + s * p[1], y - s * p[0])) if xoay else (lambda p: (x + s * p[0], y + s * p[1]))
    return "M" + "L".join(f"{a:.0f} {b:.0f}" for a, b in map(f, P))


VAO = [(235, -425), (98, -408), (20, -404), (-5, -330), (-5, -262), (-2, -170)]
RA = [(-2, -170), (-5, -262), (-5, -330), (20, -392), (80, -386), (235, -372)]


def hoi(x, y, s, xoay=False):
    """các hạt không khí: vào bằng mũi khi hít, ra bằng miệng khi thở"""
    o = []
    for P, t0, buoc, dai, n in ((VAO, .01, .045, .17, 5), (RA, .42, .055, .24, 6)):
        d = _duong(P, x, y, s, xoay)
        for i in range(n):
            a = t0 + i * buoc
            b = a + dai
            o.append(f'<circle r="{max(3, 8.5 * s):.1f}" fill="#2b7fd4" opacity="0"><animateMotion dur="10s" repeatCount="indefinite" path="{d}" keyPoints="0;0;1;1" keyTimes="0;{a:.3f};{b:.3f};1" calcMode="linear"/>'
                     f'<animate attributeName="opacity" dur="10s" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="0;{a:.3f};{a + .02:.3f};{b - .03:.3f};{b:.3f};1"/></circle>')
    return "".join(o)


def dat(x, y, s, ham, xoay=0):
    def f(c, k):
        c.save(); c.translate(x, y); c.scale(s, s); c.rotate(xoay); ham(c, k); c.restore()
    return f


def h_co_the():
    x, y, s = 190, 325, .55
    dan = ('<g stroke-width="2" fill="none"><path d="M296 178L212 222" stroke="#2b7fd4"/><path d="M296 252L232 291" stroke="#d9641c"/><path d="M296 340L256 340" stroke="#12343b"/></g>'
           + chu(302, 184, "Phổi", 22, "#2b7fd4", "start") + chu(302, 258, "Cơ hoành", 22, "#d9641c", "start") + chu(302, 347, "Bụng", 22, "#12343b", "start"))
    return anh(dat(x, y, s, lambda c, b: side(c, b, arm=None)), 0, 1, them=hoi(x, y, s) + dan + nhip_tho(350, 45, 24), mota="Hình cắt ngang: khi hít cơ hoành hạ xuống, bụng phồng; khi thở ra cơ hoành nâng lên, bụng xẹp")


def h_sai_dung():
    sai = anh(dat(115, 330, .5, lambda c, b: side(c, 0, s=42 * b, chest=b)), 0, 1, w=240, hh=400, mota="Sai: vai nhấc lên, bụng không phồng")
    dung = anh(dat(110, 330, .5, lambda c, b: side(c, b)), 0, 1, w=240, hh=400, mota="Đúng: vai đứng yên, bụng phồng ra")
    o = lambda sv, m, t, g: f'<div style="flex:1;min-width:0;border:2px solid {m};border-radius:14px;overflow:hidden"><div style="background:{m};color:#fff;font-weight:800;padding:4px 10px;text-align:center">{t}</div>{sv}<div style="padding:6px 8px;font-size:14.5px;line-height:1.4;text-align:center">{g}</div></div>'
    return f'<div style="display:flex;gap:10px">{o(sai, "#c9403a", "❌ Sai", "Vai nhấc lên, bụng đứng yên: hơi đang ở ngực")}{o(dung, "#1f8a5b", "✅ Đúng", "Vai đứng yên, bụng phồng ra: hơi đã xuống sâu")}</div>'


def h_nam():
    x, y, s = 240, 262, .42
    nen = lambda c, b: (c.set_source_rgb(*h("BFD8D6")), rr(c, 14, y + 47, 452, 16, 8), c.fill(), c.set_source_rgb(*h("A9C9C6")), rr(c, 24, y + 30, 100, 20, 10), c.fill(), dat(x, y, s, lambda c, k: side(c, k, arm="two", legs=True), -math.pi / 2)(c, b))
    dan = ('<g stroke-width="2" fill="none"><path d="M118 134L170 206" stroke="#4c6b71"/><path d="M338 134L262 196" stroke="#d9641c"/></g>'
           + chu(122, 100, "Tay trên ngực", 20) + chu(122, 124, "gần như đứng yên", 17, "#4c6b71") + chu(352, 100, "Tay trên bụng", 20, "#d9641c") + chu(352, 124, "nhô lên, hạ xuống", 17, "#4c6b71"))
    return anh(nen, 0, 1, hh=350, them=hoi(x, y, s, True) + dan + nhip_tho(240, 48), mota="Nằm ngửa co gối, một tay trên ngực, một tay trên bụng")


def h_ngoi():
    """ngồi nửa trước ghế, lưng thẳng, tay đặt lên bụng"""
    x, y, s = 180, 262, .45
    def f(c, b):
        c.set_source_rgb(*h("A9C9C6")); rr(c, 92, 326, 150, 18, 8); c.fill()
        c.set_line_width(12); c.set_line_cap(1); c.set_source_rgb(*h("A9C9C6"))
        for q in (106, 228): c.move_to(q, 340); c.line_to(q, 418); c.stroke()
        limb(c, [(176, 306), (290, 308), (290, 402)], 40, PT); limb(c, [(292, 412), (326, 414)], 18, SKD)
        dat(x, y, s, lambda c, b: side(c, b, arm="belly", quan=142))(c, b)
        c.set_source_rgb(*PT); rr(c, 128, 312, 92, 16, 7); c.fill()
    dan = '<path d="M62 60L62 300" stroke="#1f8a5b" stroke-width="3" stroke-dasharray="7 6"/>' + chu(366, 170, "Lưng thẳng, vai thả", 19) + chu(366, 198, "cằm song song mặt đất", 16, "#4c6b71") + chu(384, 380, "hai chân", 17, "#4c6b71") + chu(384, 402, "chạm sàn", 17, "#4c6b71")
    return anh(f, 0, 1, hh=430, them=hoi(x, y, s) + dan + nhip_tho(350, 45, 24), mota="Ngồi thẳng ở nửa trước ghế, tay đặt lên bụng, thở bụng")


def _song(x, y, dai):
    o = []
    for j in (-1, 0, 1):
        def d(p): return "M" + "L".join(f"{x + dai * i / 40:.0f} {y + j * (5 + 15 * i / 40) + 4 * min(1, i / 8) * math.sin(i * .42 + p + j):.1f}" for i in range(41))
        o.append(f'<path d="{d(0)}" fill="none" stroke="#2b7fd4" stroke-width="3.5" stroke-linecap="round" stroke-opacity="{.9 if j == 0 else .5}"><animate attributeName="d" dur="1.2s" repeatCount="indefinite" values="{";".join(d(-k * math.pi / 2) for k in range(5))}"/></path>')
    return "".join(o)


def h_xi():
    x, y, s = 160, 325, .55
    g = f'<g opacity="0">{_song(x + 82 * s, y - 386 * s, 250)}{chu(350, 70, "xììììì", 34, "#2b7fd4")}<animate attributeName="opacity" dur="13s" repeatCount="indefinite" values="0;0;1;1;0" keyTimes="0;.24;.26;.97;1"/></g>'
    vao = f'<text x="350" y="70" font-size="24" font-weight="700" fill="#2b7fd4" text-anchor="middle">Hít sâu 3 giây{_hien(0, .23, 13)}</text>'
    thanh = ('<rect x="300" y="250" width="150" height="16" rx="8" fill="#c3d9d8"/><rect x="300" y="250" width="0" height="16" rx="8" fill="#f0803c"><animate attributeName="width" dur="13s" repeatCount="indefinite" values="0;150;0" keyTimes="0;.23;1"/></rect>'
             + chu(375, 294, "hơi vơi dần thật đều", 17, "#4c6b71"))
    return anh(dat(x, y, s, lambda c, b: side(c, b, arm="belly")), 0, 1, nhip=("0;.23;1", 13), them=g + vao + thanh, mota="Hít sâu rồi xì đều trong 10 giây, bụng xẹp từ từ")


def h_noi():
    c1 = "#d9641c"
    cum = [("Xin chào cả nhà", 1), ("hôm nay mình tập nói", 1), ("bằng hơi bụng.", 0)]
    s = "".join(f'<span style="white-space:nowrap">{t}{" <b style=color:#2b7fd4;font-size:1.25em>/</b> " if k else ""}</span> ' for t, k in cum)
    x, y, sc = 160, 325, .55
    song = "".join(f'<path d="{_cung(212, 113, 26 + 26 * i)}" fill="none" stroke="{c1}" stroke-width="6" stroke-linecap="round" opacity="0"><animate attributeName="opacity" dur="4s" repeatCount="indefinite" values="0;0;1;.2;1;0;0" keyTimes="0;{.3 + .04 * i:.2f};{.4 + .04 * i:.2f};.62;.75;.95;1"/></path>' for i in range(4))
    nh = f'<text x="370" y="60" font-size="24" font-weight="700" fill="#2b7fd4" text-anchor="middle">lấy hơi{_hien(0, .28, 4)}</text><text x="370" y="60" font-size="24" font-weight="700" fill="{c1}" text-anchor="middle" opacity="0">nói một cụm{_hien(.29, 1, 4)}</text>'
    return anh(dat(x, y, sc, lambda c, b: side(c, b, arm="belly", mouth=.5 * (1 - b))), 0, 1, nhip=("0;.28;1", 4), them=song + nh, mota="Lấy hơi nhanh xuống bụng rồi nói một cụm từ") + \
        f'<div style="font-size:19px;line-height:1.7;font-weight:700;text-align:center;padding:8px 6px 0">{s}</div><div style="text-align:center;font-size:14px;color:var(--mute)">Dấu <b style="color:#2b7fd4">/</b> là chỗ ngắt ý để lấy hơi</div>'


def _cung(x, y, r, g=.45):
    return f"M{x + r * math.cos(g):.0f} {y - r * math.sin(g):.0f}A{r} {r} 0 0 1 {x + r * math.cos(g):.0f} {y + r * math.sin(g):.0f}"


# ---------- giọng trẻ trung ----------
def duong_giong(n, x, y, w, hh, mau, day=7):
    f = DO_CAO[n]; lo, hi = math.log(120), math.log(620); d = ""; but = False
    for i, v in enumerate(f):
        if v:
            d += ("L" if but else "M") + f"{x + w * i / len(f):.0f} {y + hh - hh * cl((math.log(v) - lo) / (hi - lo)):.0f}"; but = True
        else:
            but = False
    return (f'<path d="{d}" fill="none" stroke="{mau}" stroke-width="{day}" stroke-linecap="round" stroke-linejoin="round" stroke-opacity=".22"/>'
            f'<path d="{d}" pathLength="100" fill="none" stroke="{mau}" stroke-width="{day}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="100 100"><animate attributeName="stroke-dashoffset" dur="4s" repeatCount="indefinite" values="100;0;0" keyTimes="0;.6;1"/></path>')


def h_hai_giong():
    o = ""
    for i, (n, t, g, m) in enumerate((("flat", "Giọng đều đều", "trầm, phẳng, chậm", "#4c6b71"), ("live", "Giọng trẻ trung", "sáng, có lên có xuống", "#d9641c"))):
        o += anh(dat(92, 112, .37, lambda c, k: face(c, sm=k, t=0)), i, hh=196, them=chu(200, 42, t, 24, m, "start") + chu(200, 68, g, 17, "#4c6b71", "start") + duong_giong(n, 200, 78, 260, 100, m), mota=t) + '<div style="height:8px"></div>'
    return o + '<div style="font-size:13.5px;color:var(--mute)">Đường cong là độ cao của giọng khi đọc cùng một câu “Hôm nay mình có tin vui muốn kể”.</div>'


def h_ngan():
    v = ""
    for i in range(3):
        for s in (-1, 1):
            r = 92 + 20 * i; a = _cung(0, 0, r, .5)
            v += f'<path d="{a}" transform="translate(240 172) scale({s} 1)" fill="none" stroke="#2b7fd4" stroke-width="5" stroke-linecap="round" opacity=".2"><animate attributeName="opacity" dur="1.2s" begin="{-.4 * (3 - i)}s" repeatCount="indefinite" values=".1;.9;.1"/></path>'
    return anh(dat(240, 158, .52, lambda c, k: face(c, sm=k)), .25, them=v + chu(400, 66, "ưmmm", 34, "#2b7fd4"), hh=340, mota="Ngậm môi ngân ưm, môi và mũi rung nhẹ")


def h_cuoi():
    mt = ''.join(f'<path d="M{240 + s * 112} 232L{240 + s * 124} 188M{240 + s * 112} 200L{240 + s * 124} 186L{240 + s * 138} 198" fill="none" stroke="#f0803c" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" opacity="0"><animate attributeName="opacity" dur="4s" repeatCount="indefinite" values="0;1;1;0;0" keyTimes="0;.25;.65;.85;1"/></path>' for s in (-1, 1))
    return anh(dat(240, 158, .52, lambda c, k: face(c, sm=k)), 0, 1, nhip=("0;.25;.65;.85;1", 4), hh=340, them=mt, mota="Nhấc nhẹ hai khóe miệng khi nói", giu=True)


def h_nhan():
    x, w = 24, 432; a, b = .75 / 1.96, 1.29 / 1.96
    d = f'<rect x="{x + w * a - 4:.0f}" y="70" width="{w * (b - a) + 8:.0f}" height="190" rx="14" fill="#f0803c" fill-opacity=".15"/>' + chu(x + w * (a + b) / 2, 54, "tin vui", 28, "#d9641c")
    return anh(lambda c, k: None, 0, hh=290, them=d + duong_giong("emp", x, 70, w, 185, "#f0803c", 8) + chu(240, 282, "Độ cao của giọng vút lên ở từ được nhấn", 17, "#4c6b71"), mota="Giọng vút lên ở từ tin vui") + \
        '<div style="font-size:19px;font-weight:700;text-align:center;padding-top:8px">Hôm nay mình có <span style="color:#d9641c;font-size:1.35em">tin vui</span> muốn kể</div>'


def h_cuoi_cau():
    o = ""
    for i, (n, t, g, m) in enumerate((("drop", "❌ Cuối câu tụt hơi", "", "#c9403a"), ("full", "✅ Rõ đến chữ cuối", "", "#1f8a5b"))):
        v = DO_TO[n]; y = 95 + 160 * i
        o += chu(24, y - 58, t, 22, m, "start") + "".join(f'<path d="M{28 + 424 * k / 43:.0f} {y - max(3, 72 * q) / 2:.0f}v{max(3, 72 * q):.0f}" stroke="{m}" stroke-width="5" stroke-linecap="round"/>' for k, q in enumerate(v))
    return anh(lambda c, k: None, 0, hh=310, them=o, mota="So sánh độ to: câu tụt hơi ở cuối và câu rõ đến chữ cuối")


# ---------- khung bài ----------
def khung(tieu_de, trong, ghi=""):
    g = f'<div style="font-size:14px;color:var(--mute);margin-top:8px">{e(ghi)}</div>' if ghi else ""
    return f'<div style="border:1px solid var(--line);border-radius:14px;padding:12px;background:var(--card)"><div style="font-weight:800;font-size:18px;margin-bottom:10px">{e(tieu_de)}</div><div style="max-width:460px;margin:0 auto">{trong}</div>{g}</div>'


def buoc(so, ten, hinh, lam, dat_, sai, lieu):
    li = "".join(f'<li style="margin:5px 0">{e(x)}</li>' for x in lam)
    return (f'<div style="border:1px solid var(--line);border-radius:14px;padding:12px;background:var(--card)"><div style="display:flex;gap:10px;align-items:center;margin-bottom:10px">'
            f'<span style="flex:none;width:34px;height:34px;border-radius:50%;background:#12343b;color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center">{so}</span>'
            f'<b style="font-size:18px;line-height:1.3">{e(ten)}</b></div><div style="max-width:460px;margin:0 auto">{hinh}</div>'
            f'<ol style="margin:12px 0 8px;padding-left:22px;font-size:16.5px;line-height:1.55">{li}</ol>'
            f'<div style="font-size:15.5px;line-height:1.5"><div><b style="color:#1f8a5b">✅ Đạt khi:</b> {e(dat_)}</div><div style="margin-top:4px"><b style="color:#c9403a">❌ Hay sai:</b> {e(sai)}</div>'
            f'<div style="margin-top:4px"><b>⏱️ Tập:</b> {e(lieu)}</div></div></div>')


def phim(ten, tieu_de):
    return khung(tieu_de, f'<video controls playsinline preload="none" poster="video/{ten}.jpg" src="video/{ten}.mp4" style="width:100%;max-width:300px;aspect-ratio:9/16;display:block;margin:0 auto;border-radius:12px;background:#dcebea"></video>',
                 "Cần mạng để xem video; hình và chữ bên dưới xem được cả khi mất mạng. Giọng đọc máy: bộ dữ liệu VAIS-1000 (giấy phép CC BY 4.0), qua phần mềm Piper.")
