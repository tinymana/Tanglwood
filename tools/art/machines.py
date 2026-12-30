"""Every machine species, boss and Rybot. Models face +X, feet at z=0, metres."""
from kit import *
S, C = math.sin, math.cos
def sw(f, ph=0): return S(math.tau * (f + ph))
def lift(f, ph=0): return max(0, C(math.tau * (f + ph)))

def leg(hx, hy, hz, f, ph, r=.07, m='steel', stride=.3, back=False, jm='joint', splay=0, guard=None):
    s = sw(f, ph) * stride; l = lift(f, ph) * hz * .16; k = -1 if back else 1; y = hy + splay
    knee = (hx + .1 * hz * k + s * .45, (hy + y) / 2 + splay * .3, hz * .52 + l); hock = (hx - .12 * hz * k + s * .85, y, hz * .2 + l); foot = (hx + s, y, .03 + l * .8)
    cyl((hx, hy, hz), knee, r * 1.5, m, r * 1.05); cyl(knee, hock, r * .9, jm, r * .7); cyl(hock, foot, r * .75, m, r * .55)
    ball(hx, hy, hz, r * 1.7, jm, seg=10); ball(*knee, r * 1.15, jm, seg=10); ball(*hock, r * .9, jm, seg=8)
    box(foot[0] + r * .8, y, .04 + l * .8, r * 3, r * 2, .08, m)
    if guard: box((hx + knee[0]) / 2, hy + (.05 if hy > 0 else -.05) + splay * .3, (hz + knee[2]) / 2, r * 3.2, r * 1.6, hz * .42, guard, ry=-12 * k)

def quad(f, L=1.6, H=.8, W=.45, body='steel', m2='joint', eye='eRed', head='wolf', tail=True, ribs=True, core='eCore', antler=False, bulk=1.0, legr=.07, stride=.32, guard=None, spine=False, hs=1.0, neck=.25, extra=None):
    bob = abs(sw(f)) * .03 * H; z = H + W * .35 + bob
    for x, b in ((L * .36, False), (-L * .36, True)):
        for y, ph in ((W * .55, 0), (-W * .55, .5)): leg(x, y, H * .98, f, ph + (.5 if b else 0), legr, m2 if not guard else 'steel', stride * H, b, guard=guard)
    w1, w2 = W * .56 * bulk, W * .47 * bulk; d = W * bulk
    prism([(L * .5, z + d * .1), (L * .42, z + d * .5), (L * .16, z + d * .46), (L * .08, z + d * .05), (L * .2, z - d * .5), (L * .44, z - d * .42)], -w1, w1, body, .035 * L)
    prism([(-L * .5, z + d * .05), (-L * .42, z + d * .42), (-L * .2, z + d * .44), (-L * .12, z), (-L * .24, z - d * .34), (-L * .44, z - d * .3)], -w2, w2, body, .035 * L)
    for y in (1, -1):
        cyl((L * .34, y * w1 * .8, z), (L * .34, y * (w1 + .05 * L), z), d * .34, guard or body, d * .26, 12); cyl((L * .34, y * w1, z), (L * .34, y * (w1 + .06 * L), z), d * .13, 'chrome', seg=8)
        cyl((-L * .34, y * w2 * .8, z), (-L * .34, y * (w2 + .05 * L), z), d * .32, guard or body, d * .24, 12); cyl((-L * .34, y * w2, z), (-L * .34, y * (w2 + .06 * L), z), d * .12, 'chrome', seg=8)
        cyl((L * .2, y * W * .2, z + d * .5), (-L * .25, y * W * .2, z + d * .44), .022 * L, m2)
    box(L * .3, 0, z + d * .5, L * .16, W * .3, .05 * L, m2, .2); box(-L * .32, 0, z + d * .44, L * .16, W * .26, .05 * L, m2, .2); box(-L * .32, 0, z + d * .47, L * .08, W * .12, .04 * L, eye, .2)
    box(0, 0, z - .02, L * .42, W * .5, W * .5, m2, .2)
    if ribs:
        for i in range(4):
            x = -L * .12 + i * L * .075; torus(x, 0, z, W * .42, .025 * L / 1.6, body, ry=90, seg=14, sseg=6)
        if core: ball(0, 0, z, W * .3, core, sc=(1.6, .9, .9))
    if spine:
        for i in range(7): box(-L * .42 + i * L * .14, 0, z + W * .58 * bulk, .05 * L, .05, .22 * W + .05, m2, .1, ry=-20, taper=(.2, .6))
    hx, hz = L * .52, z + neck * H
    limb([(L * .42, 0, z + .05), (L * .5, 0, (z + hz) / 2 + .05), (hx + .1, 0, hz)], W * .24, m2, 'joint', 1.1)
    with at(hx + .12 * hs, 0, hz, s_=hs * W / .45):
        if head == 'wolf':
            prism([(-.16, -.1), (.02, -.14), (.42, -.06), (.44, .02), (.12, .14), (-.14, .15)], -.13, .13, body, .03)
            prism([(.0, -.2), (.36, -.15), (.36, -.1), (.02, -.13)], -.08, .08, m2, .01)
            for i in range(5):
                for y in (.075, -.075): cyl((.12 + i * .06, y, -.08), (.12 + i * .06, y, -.15), .014, 'chrome', .002, 6)
            for y in (.1, -.1): ball(.15, y, .075, .055, eye, sc=(1.5, .7, .8), seg=8); prism([(-.12, .12), (-.2, .3), (-.02, .14)], y - .02, y + .02, body)
        elif head == 'deer':
            prism([(-.12, -.05), (.05, -.12), (.4, -.12), (.42, -.04), (.12, .1), (-.1, .12)], -.09, .09, body, .025)
            for y in (.085, -.085): ball(.08, y, .04, .05, eye, seg=8); prism([(-.1, .1), (-.26, .18), (-.08, .04)], y - .015 + (.05 if y > 0 else -.05), y + .015 + (.05 if y > 0 else -.05), body)
        elif head == 'cat':
            ball(0, 0, 0, .17, body, sc=(1.15, 1, .85)); box(.17, 0, -.05, .16, .16, .11, m2, .2)
            for y in (.08, -.08): ball(.13, y, .055, .048, eye, seg=8); prism([(-.05, .1), (-.09, .24), (.03, .12)], y - .02, y + .02, body)
        elif head == 'box':
            box(.05, 0, 0, .34, .3, .24, body, .15); box(.23, 0, .03, .02, .24, .06, eye, 0)
        elif head == 'sensor':
            cyl((-.05, 0, 0), (.22, 0, 0), .12, m2); cyl((.2, 0, 0), (.24, 0, 0), .095, eye); torus(.22, 0, 0, .11, .025, body, ry=90)
    if antler:
        for y in (1, -1):
            a = [(hx + .1, .07 * y, hz + .1), (hx - .02, .22 * y, hz + .3), (hx - .02, .42 * y, hz + .52), (hx + .1, .5 * y, hz + .78)]
            limb(a, .026, 'copper', 'copper', 1.1)
            for p, q in ((a[1], (hx + .22, .26 * y, hz + .42)), (a[2], (hx + .2, .5 * y, hz + .68)), (a[2], (hx - .16, .54 * y, hz + .66)), (a[3], (hx + .22, .5 * y, hz + .92))): cyl(p, q, .02, 'copper', .006, 8)
    if tail:
        w = sw(f) * .12; limb([(-L * .5, 0, z + .05), (-L * .62, w * .5, z + .12), (-L * .78, w, z + .06), (-L * .92, w * 1.6, z + .1)], .04 * L / 1.6, m2, body, 1.4)
    if extra: extra(z, hx, hz)

def spider(f, n=6, R=.35, H=.4, reach=.9, body='steel', m2='joint', eye='eRed', legr=.035, shell=None, claws=False, abdomen=True, eyes=3, extra=None):
    z = H + abs(sw(f)) * .02
    ball(0, 0, z, R, body, sc=(1.15, 1, .6)); torus(0, 0, z, R * .98, R * .1, m2)
    if abdomen: ball(-R * 1.3, 0, z + R * .25, R * .85, shell or body, sc=(1.25, 1, .8)); ball(-R * 1.3, 0, z + R * .1, R * .6, 'eDimRed', sc=(1.6, .5, .3))
    if shell and not abdomen: ball(-.05 * R, 0, z + R * .1, R * 1.12, shell, sc=(1.15, 1, .72))
    for i in range(eyes): ball(R * 1.02, (i - (eyes - 1) / 2) * R * .38, z + R * .12, R * .12, eye, seg=8)
    for i in range(n):
        side = 1 if i % 2 else -1; k = i // 2; t = (k + .5) / (n / 2); a = math.radians(35 + t * 110) * side; ph = (.5 if (k + (side > 0)) % 2 else 0)
        s = sw(f, ph) * .13; l = lift(f, ph) * H * .35; a += s
        d = Vector((C(a), S(a), 0)); h = Vector((0, 0, 1))
        p0 = d * R * .8 + h * z; p1 = d * (R + reach * .38) + h * (z + H * .75 + l); p2 = d * (R + reach * .8) + h * (z * .55 + l); p3 = d * (R + reach) + h * (.02 + l)
        cyl(p0, p1, legr * 1.3, body, legr); cyl(p1, p2, legr, m2, legr * .8); cyl(p2, p3, legr * .8, body, legr * .15); ball(*p1, legr * 1.6, m2, seg=8); ball(*p2, legr * 1.3, m2, seg=8)
    if claws:
        for y in (1, -1):
            o = sw(f) * .06; limb([(R * .8, R * .6 * y, z), (R * 1.7, R * 1.15 * y, z + .08), (R * 2.3, R * .8 * y + o, z - .02)], legr * 1.6, m2)
            with at(R * 2.35, R * .8 * y + o, z - .02): prism([(0, -.02), (.3 * R / .35, .05), (.12, .12), (-.04, .08)], -.05, .05, shell or body, .01); prism([(0, .0), (.26 * R / .35, -.08), (.05, -.1)], -.04, .04, shell or body, .01)
    if extra: extra(z)

def biped(f, H=1.9, W=.55, body='olive', m2='joint', eye='eRed', head='visor', gun=None, shield=False, bulk=1.0, stride=.32, backpack=True, extra=None):
    hip = H * .5; bob = abs(sw(f)) * .03; T = H * .3
    for y, ph in ((W * .28, 0), (-W * .28, .5)):
        s = sw(f, ph) * stride; l = lift(f, ph) * .14
        k = (s * .5 + .08, y * 1.1, hip * .52 + l); ft = (s, y * 1.15, .06 + l)
        cyl((0, y, hip), k, .085 * bulk, body, .07 * bulk); cyl(k, ft, .06 * bulk, m2, .05 * bulk); ball(*k, .085 * bulk, m2, seg=10); box(k[0] + .06, k[1], k[2], .07, .13 * bulk, .16, body); box(ft[0] + .06, ft[1], .06 + l, .3 * bulk, .15 * bulk, .11, body, .2)
    zt = hip + T * .62 + bob
    box(0, 0, hip + .02, .24 * bulk, W * .62, .16, m2, .2); box(.02, 0, zt, .34 * bulk, W, T, body, .18, taper=(1.05, 1.15)); box(.2 * bulk, 0, zt + .03, .05, W * .5, T * .5, m2, .2); ball(.2 * bulk, 0, zt - T * .1, .05, 'eCore', seg=8)
    if backpack: box(-.25 * bulk, 0, zt, .2, W * .7, T * .8, m2, .15); cyl((-.25, W * .2, zt + T * .3), (-.25, W * .2, zt + T * .9), .012, 'joint')
    zh = zt + T * .5 + .15
    if head == 'visor': box(.03, 0, zh, .26, .24, .24, body, .25); box(.16, 0, zh + .02, .02, .2, .06, eye, 0)
    elif head == 'dome': ball(.02, 0, zh - .04, .17, body); box(.15, 0, zh, .05, .16, .05, eye, 0)
    elif head == 'eye': cyl((-.05, 0, zh), (.16, 0, zh), .1, m2); ball(.15, 0, zh, .075, eye, seg=10)
    elif head == 'cone': cyl((.02, 0, zh - .1), (.02, 0, zh + .25), .15, 'orange', .03); box(.12, 0, zh, .04, .14, .05, eye, 0)
    for y in (1, -1):
        sh = (0, W * .62 * y, zt + T * .33); s = sw(f, 0 if y < 0 else .5) * .1
        ball(*sh, .13 * bulk, body, seg=12)
        el = (.1 + s, W * .75 * y, zt - T * .15); hd = (.38 + s * .5, W * .5 * y if gun else W * .7 * y, zt - T * .2)
        cyl(sh, el, .06 * bulk, m2); cyl(el, hd, .055 * bulk, body, .045 * bulk); ball(*el, .07 * bulk, m2, seg=8); ball(*hd, .065, m2, seg=8)
    if gun == 'rifle': box(.55, -W * .3, zt - T * .15, .7, .07, .12, 'black', .15); cyl((.9, -W * .3, zt - T * .13), (1.15, -W * .3, zt - T * .13), .022, 'steel')
    if gun == 'mini':
        for i in range(5): a = i / 5 * math.tau + f * 2; cyl((.4, -W * .3 + .06 * C(a), zt - .1 + .06 * S(a)), (1.25, -W * .3 + .06 * C(a), zt - .1 + .06 * S(a)), .022, 'steel', seg=6)
        cyl((.25, -W * .3, zt - .1), (.55, -W * .3, zt - .1), .13, 'black'); box(-.1, -W * .6, zt - .25, .3, .25, .3, 'olive')
    if gun == 'cannon': cyl((.2, -W * .5, zt), (1.2, -W * .5, zt), .1, 'dark'); cyl((1.1, -W * .5, zt), (1.25, -W * .5, zt), .13, 'steel'); ball(.25, -W * .5, zt, .17, body)
    if shield:
        with at(.62, W * .1, zt - T * .35): box(0, 0, 0, .07, W * 1.9, H * .62, 'dark', .2); box(.04, 0, .1, .04, W * 1.5, H * .1, 'eCyan', .1); [box(.045, y, -.15, .03, .06, H * .34, 'yellow', .1) for y in (-.3, 0, .3)]
    if extra: extra(zt, zh)

def drone(f, R=.45, z=1.3, body='white', m2='joint', eye='eRed', arms=4, extra=None, bodyh=.22):
    z += sw(f) * .05; ball(0, 0, z, R * .62, body, sc=(1.25, 1, bodyh / R * .9)); box(0, 0, z + bodyh * .4, R * .7, R * .5, .06, m2, .2); ball(R * .62, 0, z - .03, R * .17, eye, seg=10)
    for i in range(arms):
        a = math.tau * (i + .5) / arms; p = (C(a) * R * 1.35, S(a) * R * 1.35, z + .06); cyl((C(a) * R * .4, S(a) * R * .4, z), p, .03, m2); cyl((p[0], p[1], z), (p[0], p[1], z + .12), .05, body); torus(p[0], p[1], z + .1, R * .5, .02, m2, seg=18, sseg=5)
        b = f * math.tau * 1.3 + i
        for k in (0, math.pi): cyl((p[0], p[1], z + .13), (p[0] + C(b + k) * R * .46, p[1] + S(b + k) * R * .46, z + .13), .018, 'steel', .008, 5)
    if extra: extra(z)

def bird(f, span=1.5, L=.7, z=1.4, body='black', m2='joint', eye='eRed', beak='steel', jet=False, extra=None):
    z += sw(f, .2) * .05; fl = sw(f) * (.05 if jet else .32)
    ball(0, 0, z, L * .3, body, sc=(1.7, .75, .7)); ball(L * .52, 0, z + .08, L * .17, body); cyl((L * .62, 0, z + .07), (L * .88, 0, z + .03), L * .07, beak, .005, 8)
    for y in (.09, -.09): ball(L * .6, y * L, z + .11, L * .045, eye, seg=8)
    for y in (1, -1):
        for i in range(6):
            t = (i + 1) / 6; x = -.05 - i * .045 * L; yy = y * span * .5 * t; box(x + .05 - .12 * L, yy * .62, z + .05 + fl * t * .55, L * (.5 - .03 * i), span * .11, .025, body if i % 2 else m2, .1, rx=math.degrees(fl * .9) * y, rz=-14 * y)
        cyl((0, .1 * y, z + .06), (-.05, span * .46 * y, z + .06 + fl * .6), .025, m2, .012)
    for i in range(3): box(-L * .62, (i - 1) * .09, z, L * .4, .08, .02, body, .1, rz=(i - 1) * -10)
    if jet:
        for y in (.18, -.18): cyl((-.45, y * span * .6, z), (.05, y * span * .6, z), .09, m2); ball(-.47, y * span * .6, z, .07, 'eAmber', seg=8)
    if extra: extra(z)

def tracks(L, W, h=.45, m='rubber', y0=None):
    for y in (1, -1):
        yy = y * (y0 or W / 2)
        prism([(-L / 2, h * .5), (-L * .4, h), (L * .4, h), (L / 2, h * .55), (L * .38, 0), (-L * .38, 0)], yy - W * .12, yy + W * .12, m, .03)
        for i in range(5): cyl((-L * .34 + i * L * .17, yy - W * .14, h * .42), (-L * .34 + i * L * .17, yy + W * .14, h * .42), h * .27, 'steel', seg=12)

def tank(f, L=1.8, W=1.3, body='olive', gun='cannon', turret=True, eye='eRed', extra=None):
    tracks(L, W); j = sw(f, 0) * .015
    prism([(-L * .46, .35), (-L * .42, .75), (L * .22, .8), (L * .47, .5), (L * .42, .35)], -W * .36, W * .36, body, .04); [box(-L * .3 + i * .12, 0, .78 + j, .06, W * .4, .05, 'joint', 0) for i in range(4)]
    if turret:
        with at(0, 0, .8 + j):
            cyl((0, 0, 0), (0, 0, .12), W * .3, 'joint'); box(-.05, 0, .28, L * .42, W * .55, .32, body, .2, taper=(.8, .8)); box(L * .2, 0, .3, .04, W * .3, .06, eye, 0)
            if gun == 'cannon': cyl((.2, 0, .3), (L * .75, 0, .42), .07, 'dark'); cyl((L * .7, 0, .41), (L * .8, 0, .43), .1, 'steel')
            if gun == 'mortar': cyl((-.05, 0, .3), (L * .35, 0, 1.0), .15, 'dark', .13); torus(L * .33, 0, .97, .14, .03, 'steel', ry=60)
            if gun == 'rockets': [cyl((-.1, y * .16, .5 + k * .16), (.42, y * .16, .62 + k * .16), .065, 'dark') for y in (-1.5, -.5, .5, 1.5) for k in (0, 1)]
    if extra: extra(j)

def walker(f, L=5, H=3.2, W=1.6, body='dark', m2='joint', legs=4, legr=.18, reach=1.6, eye='eRed', windows=True, stacks=True, extra=None):
    z = H + sw(f) * .05
    prism([(-L * .45, z - .45), (-L * .5, z + .2), (-L * .3, z + .55), (L * .2, z + .6), (L * .5, z + .15), (L * .47, z - .15), (L * .2, z - .5)], -W * .5, W * .5, body, .08)
    box(-L * .05, 0, z + .75, L * .45, W * .7, .35, m2, .1); box(L * .15, 0, z - .6, L * .3, W * .5, .3, m2, .15)
    prism([(L * .3, z + .05), (L * .52, z + .02), (L * .52, z + .14), (L * .3, z + .2)], -W * .48, W * .48, eye)
    if stacks: [cyl((-L * .3 + i * .3, (i % 2 - .5) * W * .5, z + .7), (-L * .3 + i * .3, (i % 2 - .5) * W * .5, z + 1.5 - i * .1), .07, m2) for i in range(4)]
    if windows: [box(-L * .35 + i * L * .09, y * W * .5, z + .05, .12, .04, .12, 'eWindow', 0) for i in range(7) for y in (1, -1) if (i * 7 + y) % 3]
    for i in range(legs):
        side = 1 if i % 2 else -1; k = i // 2; n = legs // 2; x = L * .34 - k * (L * .68 / max(1, n - 1)); ph = .5 if (k + (side > 0)) % 2 else 0; s = sw(f, ph) * .35; l = lift(f, ph) * .4; fx = (1 if x > 0 else -1) * .7 * reach * .5
        p0 = (x, W * .45 * side, z - .1); p1 = (x + fx * .5 + s * .4, (W * .5 + reach * .55) * side, z + .55 + l); p2 = (x + fx + s, (W * .5 + reach) * side, .25 + l)
        cyl(p0, p1, legr * 1.15, body, legr); box(*[(a + b) / 2 for a, b in zip(p0, p1)], legr * 3, legr * 2.4, legr * 2.4, m2, .2); cyl(p1, p2, legr * 1.1, body, legr * .75); ball(*p1, legr * 1.5, m2); cyl((p1[0], p1[1], p1[2]), ((p1[0] + p2[0]) / 2 + .1, (p1[1] + p2[1]) / 2 + .15 * side, (p1[2] + p2[2]) / 2), legr * .5, 'chrome'); box(p2[0], p2[1], .14 + l, legr * 4, legr * 3.4, .28, body, .2)
    if extra: extra(z)

def worm(f, n=9, r=.42, body='yellow', m2='joint', eye='eRed', seg=.55, drill=True, extra=None):
    for i in range(n):
        x = -i * seg; a = f * math.tau + i * .8; y = S(a) * .28; z = r * .9 + max(0, C(a + .5)) * .18; k = 1 - i / n * .5
        with at(x, y, z, rz=C(a) * -16): cyl((-seg * .42, 0, 0), (seg * .42, 0, 0), r * k, body if i % 2 == 0 else m2, r * k * .96); torus(seg * .42, 0, 0, r * k * .95, .05, m2, ry=90); [cyl((0, 0, 0), (0, S(b) * r * k * 1.25, C(b) * r * k * 1.25), .05, 'steel', .01, 6) for b in (1.2, -1.2, 2.2, -2.2)]
    if drill:
        with at(seg * .5, S(f * math.tau) * .28, r * .9 + max(0, C(f * math.tau + .5)) * .18, rx=f * 90):
            cyl((0, 0, 0), (r * 2.2, 0, 0), r * .95, 'steel', .03, 12); [torus(r * (.3 + i * .42), 0, 0, r * .95 * (1 - (.3 + i * .42) / 2.25), .05, 'chrome', ry=80) for i in range(5)]
            for a in (0, 2.1, 4.2): ball(.05, C(a) * r * 1.0, S(a) * r * 1.0, .09, eye, seg=8)

def balloon(f, R=.8, z=2.0, body='canvas', eye='eRed'):
    z += sw(f) * .08; ball(0, 0, z, R, body, sc=(1.35, .9, .9)); [torus(x * R, 0, z, R * .9 * math.sqrt(1 - (x / 1.35) ** 2), .025, 'joint', ry=90) for x in (-.7, -.2, .3, .8)]
    for a in (0, 90, 180, 270):
        with at(-R * 1.2, 0, z, rx=a): prism([(-.35, .1), (.1, .1), (0, .5), (-.35, .55)], -.02, .02, 'red')
    box(.05, 0, z - R * 1.05, R * .8, .32, .28, 'dark', .15); ball(.42, 0, z - R * 1.08, .13, eye); cyl((-.3, 0, z - R * 1.05), (-.55, 0, z - R * 1.05), .05, 'steel'); b = f * 9
    for k in (0, math.pi): cyl((-.55, 0, z - R * 1.05), (-.55, S(b + k) * .35, z - R * 1.05 + C(b + k) * .35), .03, 'steel', .01, 5)
    for x in (-.2, .3): cyl((x, .1, z - R * .8), (x * .7, .1, z - R * .95), .015, 'joint')

def wheel(x, y, r, w=.18, hub='steel', f=0, z=None):
    z = r if z is None else z; cyl((x, y - w / 2, z), (x, y + w / 2, z), r, 'rubber', seg=20); cyl((x, y - w * .56, z), (x, y + w * .56, z), r * .55, hub, seg=12)
    for i in range(5): a = i / 5 * math.tau + f * math.tau / 5; cyl((x + C(a) * r * .35, y - w * .6, z + S(a) * r * .35), (x + C(a) * r * .35, y + w * .6, z + S(a) * r * .35), .03 + r * .04, 'joint', seg=6)

def truck(f, body='brown', L=3.4, W=1.4, eye='eRed', arms=False):
    for x in (L * .32, -L * .3):
        for y in (W * .5, -W * .5): wheel(x, y, .36, .24, f=f)
    box(-L * .14, 0, 1.2, L * .66, W, 1.35, body, .04); box(L * .34, 0, .85, L * .28, W * .95, .85, body, .1); box(L * .42, 0, 1.15, L * .14, W * .86, .34, 'glass', .1); box(L * .485, 0, .72, .04, W * .7, .1, eye, 0); box(L * .49, 0, .45, .12, W, .16, 'chrome', .2)
    box(-L * .14, 0, 1.55, L * .67, W * 1.01, .16, 'yellow', 0); [box(-L * .14 + i * .5, 0, 1.9, .3, .3, .08, 'joint') for i in (-1, 1)]
    if arms: [limb([(L * .2, W * .5 * y, 1.4), (L * .45, W * .75 * y, 1.6), (L * .7, W * .45 * y, 1.1 + sw(f) * .1)], .07, 'steel') for y in (1, -1)]

# ---------------------------------------------------------------- species table: id -> (cell metres, builder)
def deer(f): quad(f, 1.7, .95, .38, 'bone', antler=True, head='deer', legr=.045, tail=False, neck=.55, guard='bone')
def rybot(f, armor=0, wave=False, hold=False):
    hip = .52; bob = abs(sw(f)) * .02
    for y, ph in ((.12, 0), (-.12, .5)):
        s = sw(f, ph) * .14; l = lift(f, ph) * .08; limb([(0, y, hip), (s * .5 + .03, y * 1.1, .28 + l), (s, y * 1.15, .08 + l)], .05, 'cream', 'joint', 1.2); box(s + .06, y * 1.15, .06 + l, .26, .14, .1, 'cream', .3)
        if armor: box(s * .5 + .06, y * 1.15, .3 + l, .12, .17, .24, 'steel', .2)
    z = .78 + bob; box(0, 0, z, .3, .42, .42, 'black', .2, taper=(1, 1.1)); box(0, 0, hip + .02, .22, .3, .12, 'joint', .2)
    with at(0, 0, z): text('33', .156, 0, .02, .27, '#f2c21b', 90, 90, .008); text('33', -.156, 0, .02, .27, '#f2c21b', 90, -90, .008)
    for y in (1, -1):
        s = sw(f, 0 if y < 0 else .5) * .12; sh = (0, .27 * y, z + .13)
        if y > 0 and wave: el, hd = (.05, .46, z + .22), (.08, .5 + sw(f) * .1, z + .5)
        elif y < 0 and hold: el, hd = (.08, -.36, z - .1), (.3, -.28, z + .02)
        else: el, hd = (.04 + s, .33 * y, z - .1), (.14 + s, .33 * y, z - .27)
        cyl(sh, el, .075, 'black', .07); m = [sh[i] * .35 + el[i] * .65 for i in range(3)]; m2 = [sh[i] * .15 + el[i] * .85 for i in range(3)]; cyl(m, m2, .08, 'yellow'); ball(*sh, .09, 'black', seg=12); cyl(el, hd, .045, 'cream'); ball(*el, .055, 'joint', seg=8); ball(*hd, .06, 'cream', seg=10)
        if y < 0 and hold: cyl((hd[0] + .04, hd[1], hd[2] - .02), (hd[0] + .04, hd[1], hd[2] + .14), .04, 'red'); cyl((hd[0] + .04, hd[1], hd[2] + .14), (hd[0] + .04, hd[1], hd[2] + .15), .036, 'chrome')
    if armor:
        [ball(0, .31 * y, z + .17, .13, 'yellow', sc=(1, 1, .8)) for y in (1, -1)]; box(-.24, 0, z + .05, .18, .36, .4, 'steel', .2)
    if armor > 1:
        for y in (1, -1): cyl((-.1, .34 * y, z + .32), (.4, .34 * y, z + .34), .05, 'dark'); box(-.08, .34 * y, z + .32, .24, .13, .14, 'yellow', .2)
        [cyl((-.3, .1 * y, z - .1), (-.3, .1 * y, z - .28), .07, 'steel', .09) for y in (1, -1)]; [ball(-.3, .1 * y, z - .29, .06, 'eCyan', seg=8) for y in (1, -1)]
    zh = z + .42; box(.0, 0, zh, .3, .42, .32, 'cream', .22); box(.145, 0, zh, .04, .33, .22, 'black', .3); cyl((0, .2, zh), (0, .25, zh), .07, 'steel'); cyl((0, -.2, zh), (0, -.25, zh), .07, 'steel')
    for y in (.075, -.075): torus(.168, y, zh - .02, .038, .012, 'eCyan', ry=90, seg=14, sseg=5); box(.168, y, zh - .055, .03, .11, .035, 'black', 0)
    for y in (.09, .13): cyl((-.05, y, zh + .15), (-.06, y + .02, zh + .36), .008, 'steel', seg=6); ball(-.06, y + .02, zh + .37, .016, 'eAmber', seg=6)

HX = lambda *fs: (lambda *a: [g(*a) for g in fs])
M = {
 # passive
 'scrap_squirrel': (1.3, lambda f: quad(f, .55, .2, .2, 'copper', head='cat', legr=.028, core=None, ribs=False, hs=1.1, tail=False, neck=.3, extra=lambda z, hx, hz: limb([(-.26, 0, z), (-.42, 0, z + .18), (-.38, 0, z + .42), (-.22, 0, z + .5)], .075, 'brown', 'copper', 1.2))),
 'mech_deer': (3.5, deer),
 'solar_grazer': (3.4, lambda f: quad(f, 1.8, .7, .62, 'white', head='box', tail=False, guard='teal', neck=-.15, extra=lambda z, hx, hz: [box(-.1, y * .45, z + .5, 1.3, .8, .04, 'glass', 0, rx=-14 * y) for y in (1, -1)] + [box(-.55 + i * .3, y * .45, z + .53, .02, .8, .03, 'chrome', 0, rx=-14 * y) for i in range(4) for y in (1, -1)])),
 'recycling_beetle': (1.8, lambda f: spider(f, 6, .34, .22, .42, 'green', shell='green', abdomen=False, eyes=2, legr=.035, extra=lambda z: [box(-.1, 0, z + .24, .5, .03, .06, 'joint'), box(.42, 0, z - .06, .16, .5, .1, 'steel')])),
 'maintenance_crab': (2.3, lambda f: spider(f, 6, .4, .3, .6, 'orange', shell='orange', abdomen=False, claws=True, eyes=2, legr=.05)),
 'mower_tortoise': (2.0, lambda f: spider(f, 4, .45, .2, .3, 'red', shell='red', abdomen=False, eyes=1, eye='eAmber', legr=.07, extra=lambda z: [cyl((-.45, 0, z + .3), (-.8, 0, z + .75), .025, 'steel'), cyl((-.8, -.2, z + .75), (-.8, .2, z + .75), .025, 'rubber'), cyl((0, 0, z + .3), (0, 0, z + .42), .13, 'dark')])),
 'vac_hare': (1.3, lambda f: quad(f, .5, .26, .24, 'white', head='cat', legr=.03, ribs=False, core=None, tail=False, eye='eAmber', extra=lambda z, hx, hz: [cyl((hx, y * .06, hz + .1), (hx - .18, y * .1, hz + .45), .035, 'white') for y in (1, -1)])),
 'cart_ox': (3.4, lambda f: quad(f, 1.9, .75, .72, 'chrome', head='box', guard='red', tail=True, neck=-.1, ribs=True, extra=lambda z, hx, hz: [cyl((hx + .1, y * .2, hz + .15), (hx + .3, y * .5, hz + .3), .05, 'steel', .01) for y in (1, -1)])),
 # scouts
 'surveillance_crow': (1.9, lambda f: bird(f, 1.4, .65, 1.1)),
 'delivery_drone': (2.1, lambda f: drone(f, .5, 1.1, 'white', extra=lambda z: [box(0, 0, z - .32, .42, .42, .34, '#a9793f', .05), box(0, 0, z - .32, .43, .08, .345, '#d8c08a', 0)])),
 'signal_spider': (2.0, lambda f: spider(f, 8, .24, .45, .55, 'steel', extra=lambda z: [cyl((-.3, 0, z + .2), (-.3, 0, z + .75), .02, 'joint'), cyl((-.3, 0, z + .7), (-.18, 0, z + .82), .02, 'white', .22), ball(-.16, 0, z + .84, .035, 'eRed')])),
 'recon_hound': (2.2, lambda f: quad(f, 1.05, .58, .3, 'steel', head='sensor', legr=.045, core=None, tail=False, extra=lambda z, hx, hz: cyl((-.3, 0, z + .1), (-.36, 0, z + .6), .012, 'joint'))),
 'sentinel_balloon': (3.4, lambda f: balloon(f)),
 'parking_moth': (1.8, lambda f: bird(f, 1.3, .5, 1.0, 'yellow', beak='joint', eye='eAmber')),
 'doorbell_owl': (1.7, lambda f: bird(f, 1.15, .62, 1.0, 'cream', beak='copper', eye='eCyan')),
 # hunters
 'razor_wolf': (2.8, lambda f: quad(f, 1.5, .75, .42, 'steel', spine=True, legr=.06)),
 'patrol_hound': (2.4, lambda f: quad(f, 1.2, .62, .36, 'dark', head='box', legr=.055, guard='yellow')),
 'stalker': (2.7, lambda f: quad(f, 1.5, .6, .34, 'black', head='cat', legr=.045, core='eViolet', eye='eViolet', neck=.05)),
 'mech_cougar': (2.9, lambda f: quad(f, 1.7, .68, .44, 'orange', head='cat', legr=.065, bulk=1.05)),
 'ambush_spider': (2.8, lambda f: spider(f, 8, .38, .5, .85, 'dark', shell='olive', legr=.05, eyes=4)),
 'chain_badger': (2.2, lambda f: quad(f, 1.0, .34, .46, 'red', head='wolf', legr=.06, hs=.9, tail=False, neck=.0, ribs=False, core=None, extra=lambda z, hx, hz: [box(hx + .55, 0, hz - .08, .6, .06, .14, 'chrome', .2), torus(hx + .55, 0, hz - .08, .12, .03, 'joint', rx=90)])),
 'nail_wasp': (1.7, lambda f: bird(f, .95, .75, 1.1, 'yellow', beak='chrome', extra=lambda z: [torus(-.15 - i * .12, 0, z, .13 - i * .02, .03, 'black', ry=90) for i in range(3)] + [cyl((-.45, 0, z - .03), (-.75, 0, z - .15), .035, 'chrome', .003)])),
 'highway_boar': (2.8, lambda f: quad(f, 1.4, .5, .62, 'brown', head='wolf', legr=.08, spine=True, neck=-.05, tail=False, bulk=1.05, extra=lambda z, hx, hz: [cyl((hx + .4, y * .16, hz - .12), (hx + .62, y * .24, hz + .12), .035, 'chrome', .005) for y in (1, -1)])),
 # military
 'infantry': (2.5, lambda f: biped(f, 1.9, .55, 'olive', gun='rifle')),
 'shield_unit': (2.8, lambda f: biped(f, 2.05, .66, 'steel', head='dome', shield=True, bulk=1.25)),
 'heavy_gunner': (3.2, lambda f: biped(f, 2.3, .85, 'olive', head='dome', gun='mini', bulk=1.6)),
 'siege_walker': (6.0, lambda f: walker(f, 3.0, 2.1, 1.2, 'olive', legr=.13, reach=1.0, windows=False, stacks=False, extra=lambda z: [cyl((.2, 0, z + .9), (2.0, 0, z + 1.05), .13, 'dark'), box(-.1, 0, z + .9, .9, .7, .4, 'olive')])),
 'artillery_crawler': (3.6, lambda f: tank(f, 2.2, 1.5, 'olive', 'mortar')),
 'aerial_interceptor': (3.0, lambda f: bird(f, 2.3, 1.2, 1.5, 'dark', jet=True, beak='red')),
 'mine_layer': (2.6, lambda f: tank(f, 1.5, 1.1, 'yellow', None, False, extra=lambda j: [cyl((-.5 + i * .3, y * .2, .8), (-.5 + i * .3, y * .2, .92), .13, 'red') for i in range(3) for y in (1, -1)] + [ball(.5, 0, .75, .12, 'eRed')])),
 'riot_drummer': (2.8, lambda f: biped(f, 2.0, .7, 'blue', head='dome', gun=None, bulk=1.3, extra=lambda zt, zh: [cyl((.35, 0, zt - .45), (.35, 0, zt - .1), .3, 'dark'), torus(.35, 0, zt - .1, .3, .03, 'eAmber')])),
 # industrial
 'auto_harvester': (5.2, lambda f: HX(lambda f: tank(f, 3.0, 2.0, 'green', None, False), lambda f: [box(-.3, 0, 1.3, 1.9, 1.3, 1.0, 'green', .1), box(.75, 0, 1.55, .6, 1.0, .6, 'glass', .15), box(1.08, 0, 1.2, .05, .8, .1, 'eRed', 0), cyl((2.0, -1.5, .5), (2.0, 1.5, .5), .22, 'joint'), cyl((-.8, .5, 1.8), (-.8, .5, 2.5), .08, 'steel')] + [box(2.0 + C(a + f * 6) * .42, 0, .5 + S(a + f * 6) * .42, .06, 3.0, .1, 'yellow', 0) for a in (0, 1.05, 2.1, 3.14, 4.2, 5.2)])(f)),
 'mining_titan': (6.4, lambda f: walker(f, 3.2, 2.2, 1.7, 'yellow', legs=6, legr=.17, reach=.95, windows=False, extra=lambda z: [cyl((1.7, 0, z), (2.4, 0, z - .35), .5, 'steel', .28), [cyl((2.4 + C(a) * .1, S(a + f * 6) * .35, z - .35 + C(a + f * 6) * .35), (2.75, S(a + f * 6) * .42, z - .55 + C(a + f * 6) * .42), .08, 'chrome', .01, 6) for a in (0, 1.25, 2.5, 3.77, 5.0)]])),
 'construction_walker': (5.4, lambda f: biped(f, 3.8, 1.3, 'yellow', head='cone', bulk=2.5, stride=.5, gun=None, extra=lambda zt, zh: [cyl((.4, -.75, zt), (1.5, -.7, zt + .2), .14, 'steel'), box(1.6, -.7, zt + .1, .35, .5, .7, 'dark', .2), cyl((.3, .75, zt), (1.5, .75, zt - .4), .18, 'steel', .06)])),
 'excavation_worm': (6.6, lambda f: HX(lambda f: STACK.append(STACK[-1] @ Matrix.Translation((1.6, 0, 0))), lambda f: worm(f, 9, .5, 'yellow'), lambda f: STACK.pop())(f)),
 'scrap_compactor': (4.4, lambda f: HX(lambda f: tank(f, 2.6, 2.0, 'red', None, False), lambda f: [box(-.4, 0, 1.25, 1.6, 1.5, .9, 'red', .06), box(.75 + abs(sw(f)) * .12, 0, 1.2, .3, 1.7, 1.3, 'steel', .1), box(1.35, 0, 1.2, .22, 1.7, 1.3, 'dark', .1), [box(1.36, y, 1.2, .3, .12, 1.3, 'yellow', 0) for y in (-.6, 0, .6)], ball(-.1, .6, 1.85, .14, 'eRed'), ball(-.1, -.6, 1.85, .14, 'eRed')])(f)),
 'cable_eel': (4.6, lambda f: HX(lambda f: STACK.append(STACK[-1] @ Matrix.Translation((1.2, 0, 0))), lambda f: worm(f, 10, .24, 'teal', seg=.34, drill=False), lambda f: [ball(.3, S(f * math.tau) * .28, .35, .24, 'teal', sc=(1.5, 1, .8)), ball(.55, S(f * math.tau) * .28 + .1, .42, .05, 'eCyan'), ball(.55, S(f * math.tau) * .28 - .1, .42, .05, 'eCyan')], lambda f: STACK.pop())(f)),
 'crane_heron': (5.0, lambda f: biped(f, 3.0, .6, 'orange', head='none', stride=.5, bulk=.9, backpack=False, extra=lambda zt, zh: [limb([(.1, 0, zt + .3), (.4, 0, zt + 1.1), (.9, 0, zt + 1.3), (1.3, 0, zt + .8 + sw(f) * .1)], .09, 'yellow'), cyl((1.3, 0, zt + .8), (2.1, 0, zt + .35), .1, 'steel', .01), ball(1.35, .1, zt + .9, .06, 'eRed'), ball(1.35, -.1, zt + .9, .06, 'eRed')])),
 # rare
 'golden_prototype': (2.6, lambda f: biped(f, 1.9, .5, 'gold', m2='chrome', head='eye', eye='eWhite')),
 'stealth_unit': (2.8, lambda f: spider(f, 6, .36, .55, .8, 'black', m2='purple', eye='eViolet', eyes=1, legr=.04, shell='purple')),
 'quantum_courier': (2.4, lambda f: quad(f, 1.25, .8, .28, 'purple', m2='chrome', eye='eCyan', core='eCyan', head='deer', legr=.035, tail=True)),
 'rogue_intelligence': (3.2, lambda f: HX(lambda f: [ball(0, 0, 1.4 + sw(f) * .06, .42, 'black'), ball(.2, 0, 1.4 + sw(f) * .06, .3, 'eRed')] + [torus(0, 0, 1.4 + sw(f) * .06, .62 + i * .16, .035, ('steel', 'copper', 'chrome')[i], rx=30 + i * 50 + f * 60, ry=i * 40 + f * 90, seg=28) for i in range(3)] + [limb([(C(a) * .3, S(a) * .3, 1.1), (C(a) * .5, S(a) * .5, .7), (C(a + sw(f) * .3) * .45, S(a + sw(f) * .3) * .45, .15)], .04, 'joint') for a in (0, 1.57, 3.14, 4.71)])(f)),
 'ancient_maintenance': (2.8, lambda f: biped(f, 2.0, .7, 'teal', head='eye', eye='eAmber', bulk=1.3, extra=lambda zt, zh: [cyl((.35, .45, .1), (.45, .45, 2.2), .03, 'wood'), box(.35, .45, .12, .12, .5, .16, 'brown', .3)])),
 'lawn_flamingo': (2.4, lambda f: biped(f, 1.5, .3, '#e0607e', head='none', bulk=.6, backpack=False, extra=lambda zt, zh: [limb([(.1, 0, zt + .1), (.3, 0, zt + .5), (.15, 0, zt + .8), (.4, 0, zt + .95)], .05, '#e0607e', '#e0607e', 1.05), cyl((.42, 0, zt + .95), (.62, 0, zt + .82), .05, 'black', .01), ball(.42, .05, zt + 1, .025, 'eRed'), ball(-.1, 0, zt, .26, '#e0607e', sc=(1.4, .9, .9))])),
}
def roadrunner(f):
    biped(f, 4.2, 1.0, 'red', head='none', stride=1.0, bulk=2.0, backpack=False, extra=lambda zt, zh: [prism([(-2.6, zt + .3), (-.6, zt - .5), (1.0, zt - .3), (1.2, zt + .4), (0, zt + .7)], -.55, .55, 'red', .06), box(.2, 0, zt + .72, .9, .8, .3, 'glass', .2), limb([(.9, 0, zt + .2), (1.5, 0, zt + 1.0), (1.9, 0, zt + 1.3)], .2, 'chrome'), prism([(1.6, zt + 1.1), (1.9, zt + 1.65), (3.1, zt + 1.3), (2.0, zt + 1.05)], -.16, .16, 'red', .03), [ball(2.05, y, zt + 1.45, .09, 'eRed') for y in (.17, -.17)], [box(-2.3 + i * .25, 0, zt + .6 + i * .1, .7, .08, .1, 'chrome', ry=25) for i in range(4)], [cyl((-1.2, y, zt - .2), (-2.2, y, zt - .1), .13, 'chrome', .17) for y in (.6, -.6)], [ball(-2.2, y, zt - .1, .13, 'eAmber') for y in (.6, -.6)]])
def mirage(f):
    bird(f, 7, 3.4, 1.8, 'white', jet=True, eye='eCyan', extra=lambda z: [prism([(-2.2, z), (1.6, z + .1), (2.4, z), (-1.8, z + .5)], -.5, .5, 'white', .05), [torus(0, 0, z, 1.2 + i * .5, .04, 'eCyan', rx=f * 90 + i * 40, seg=36) for i in range(2)]])
B = {
 'boss_roadrunner': (8.5, roadrunner), 'boss_mirage': (9.0, mirage),
 'boss_widow': (9.0, lambda f: spider(f, 8, 1.25, 1.6, 2.7, 'black', shell='red', legr=.17, eyes=6, claws=True)),
 'boss_mountain_king': (9.0, lambda f: quad(f, 4.6, 2.2, 1.5, 'bone', head='deer', antler=False, guard='steel', legr=.24, tail=False, spine=True, neck=.35, stride=.25, extra=lambda z, hx, hz: [limb([(hx, .3 * y, hz + .3), (hx - .3, 1.0 * y, hz + .7), (hx + .2, 1.6 * y, hz + .8), (hx + .9, 1.5 * y, hz + 1.1)], .16, 'copper') for y in (1, -1)] + [rock(-.8 + i * .7, 0, z + .9, .5, 'snow', seed=i) for i in range(4)])),
 'boss_harvester': (10.5, lambda f: HX(lambda f: STACK.append(STACK[-1] @ Matrix.Scale(2.0, 4)), M['auto_harvester'][1], lambda f: [limb([(-.3, y * .8, 1.7), (.6, y * 1.5, 2.4), (1.6, y * 1.4, 1.5 + sw(f) * .2)], .1, 'yellow') for y in (1, -1)] + [prism([(1.5, 1.6), (2.3, 1.3), (2.1, .9), (1.9, 1.3)], y * 1.4 - .03, y * 1.4 + .03, 'chrome') for y in (1, -1)], lambda f: STACK.pop())(f)),
 'boss_gateway': (9.0, lambda f: biped(f, 6.0, 1.9, 'chrome', head='eye', bulk=3.6, stride=.7, shield=False, gun=None, extra=lambda zt, zh: [torus(-.4, 0, zt + .2, 2.1, .22, 'chrome', rx=90, rz=90, seg=30), [ball(-.4, C(a) * 2.1, zt + .2 + S(a) * 2.1, .16, 'eCyan') for a in (.4, 1.1, 2.0, 2.7)], cyl((.6, -1.4, zt - .5), (2.6, -1.4, zt - .3), .3, 'dark', .38)])),
 'boss_iron_horse': (10.0, lambda f: HX(lambda f: STACK.append(STACK[-1] @ Matrix.Translation((-.4, 0, 0))), lambda f: [cyl((-2.4, 0, 1.7), (2.4, 0, 1.7), .95, 'black', seg=20), torus(2.4, 0, 1.7, .85, .12, 'copper', ry=90), ball(2.45, 0, 1.7, .5, 'eRed', sc=(.4, 1, 1)), box(-2.6, 0, 2.2, 1.5, 1.9, 2.0, 'red', .06), box(-2.6, 0, 3.25, 1.8, 2.2, .15, 'black'), cyl((1.6, 0, 2.5), (1.6, 0, 3.7), .2, 'black', .38), ball(.4, 0, 2.6, .35, 'copper'), prism([(2.4, .9), (3.8, .1), (2.4, .1)], -1.1, 1.1, 'red', .05), [wheel(x, y, .62, .22, 'red', f) for x in (-2.6, -1.1, .4, 1.8) for y in (1.0, -1.0)], [box(-.2 + C(f * math.tau) * .3, y, .62 + S(f * math.tau) * .3, 3.4, .1, .14, 'chrome') for y in (1.18, -1.18)]], lambda f: STACK.pop())(f)),
 'boss_butcher': (8.5, lambda f: biped(f, 4.6, 1.7, 'white', head='dome', bulk=3.0, stride=.55, gun=None, extra=lambda zt, zh: [box(.55, 0, zt - .5, .1, 1.5, 1.7, 'red', .1), cyl((.6, -1.2, zt - .3), (1.5, -1.2, zt + .5), .13, 'steel'), box(2.1, -1.2, zt + .9, 1.4, .08, .8, 'chrome', .1, ry=-40), torus(1.6, 1.2, zt - .4, .5, .1, 'chrome', rx=90, seg=12), [cyl((-.5, y, zh), (-.6, y, zh + 1.0), .1, 'steel') for y in (.3, -.3)]])),
 'boss_collector': (9.0, lambda f: walker(f, 3.6, 3.0, 1.5, 'black', legs=6, legr=.16, reach=1.7, eye='eRed', stacks=False, extra=lambda z: [ball(1.9, 0, z + .1, .45, 'eRed'), torus(1.8, 0, z + .1, .55, .1, 'gold', ry=90), [limb([(1.2, y, z - .4), (2.3, y * 1.7, z - .5), (3.0, y * 1.1, z - 1.5 + sw(f) * .2)], .1, 'gold') for y in (.6, -.6)], [cyl((-1.4 + i * .5, 0, z + .9), (-1.4 + i * .5, 0, z + 1.35), .16, 'glass') for i in range(4)], [ball(-1.4 + i * .5, 0, z + 1.1, .12, ('eCyan', 'eAmber', 'eGreen', 'eViolet')[i]) for i in range(4)]])),
 'boss_strider': (13, lambda f: walker(f, 6, 4.6, 2.1, 'dark', legs=4, legr=.26, reach=2.4)),
}
R = {'rybot': (1.9, lambda f: rybot(f)), 'rybot_mk2': (2.0, lambda f: rybot(f, 1)), 'rybot_3000': (2.2, lambda f: rybot(f, 2)), 'rybot_wave': (1.9, lambda f: rybot(f, 0, True, True))}

if __name__ == '__main__':
    which = sys.argv[1].split(',') if len(sys.argv) > 1 and sys.argv[1] != 'all' else None
    meta_p = f'{OUT}/machines.json'; meta = json.load(open(meta_p)) if os.path.exists(meta_p) else {}
    for grp, ppmH, ppmI in ((R, 62, 62), (M, 58, 50), (B, 38, 33)):
        for k, (cell, fn) in grp.items():
            if which and k not in which: continue
            foot = .22 if cell < 5 else .3
            m = {'cell_m': cell}
            m['hunt'] = sheet(fn, f'hunt/{k}', cell, ppmH, 58, foot=foot + .08, r=1 if ppmH * cell < 110 else 2)
            m['iso'] = sheet(fn, f'iso/{k}', cell, ppmI, 30, foot=foot, r=1 if ppmI * cell < 110 else 2)
            meta = json.load(open(meta_p)) if os.path.exists(meta_p) else {}
            meta[k] = m; json.dump(meta, open(meta_p, 'w')); print(k, flush=True)
