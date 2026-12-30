"""Base structures, hunting props, Rybot's house & lawn, the basement, parallax road scenery, ground and UI textures."""
from kit import *
from machines import tracks, rybot
from gear import V, up, luggage, person, LOOKS
S, C = math.sin, math.cos; META = {}; T = 1.3576  # iso tile side in metres -> 96x48 px at 50 ppm

def tree(kind='leafA', h=4.5, seed=0, trunk='bark'):
    rg = random.Random(seed)
    if kind == 'pine':
        cyl((0, 0, 0), (0, 0, h), .13 * h / 4, trunk, .03)
        for i in range(7): t = i / 7; [cyl((0, 0, h * (.2 + t * .72)), (C(a) * h * .26 * (1 - t), S(a) * h * .26 * (1 - t), h * (.13 + t * .72)), .16 * h / 4, 'pine', .02, 5) for a in (rg.random() + k * math.tau / 9 for k in range(9))]; cyl((0, 0, h * (.16 + t * .72)), (0, 0, h * (.36 + t * .72)), h * .22 * (1 - t) + .05, 'pine', .02, 9, False)
        return
    pts = [(0, 0, 0), (.1 * rg.random(), .05, h * .3), (0, 0, h * .52)]; limb(pts, .055 * h, trunk, trunk, 1.0)
    for i in range(6): a = i * 1.05 + rg.random(); cyl((0, 0, h * (.35 + .04 * i)), (C(a) * h * .24, S(a) * h * .24, h * (.55 + .06 * rg.random())), .02 * h, trunk, .008 * h, 6)
    if kind != 'bare':
        for i in range(11): a = i * 2.4; q = .27 * math.sqrt(i / 11) * h; rock(C(a) * q, S(a) * q, h * (.62 + .2 * rg.random() * (1 - i / 14)), h * (.13 + .06 * rg.random()), kind, (1, 1, .75), seed * 20 + i, 2, .45)
def joshua(seed=0, h=3.2):
    rg = random.Random(seed)
    def br(p, d, L, n):
        q = [p[i] + d[i] * L for i in range(3)]; cyl(p, q, .1 + .03 * n, 'bark', .09 + .02 * n, 7)
        if n == 0:
            for i in range(26): a = rg.random() * 6.3; e = rg.random() * 2 - .4; cyl(q, (q[0] + C(a) * C(e) * .42, q[1] + S(a) * C(e) * .42, q[2] + S(e) * .42), .035, 'grass', .004, 4)
            return
        for k in range(2 + (rg.random() > .6)): a = rg.random() * 6.3; br(q, (C(a) * .65, S(a) * .65, .75), L * .72, n - 1)
    br((0, 0, 0), (.05, 0, 1), h * .38, 2)
def saguaro(h=2.6): cyl((0, 0, 0), (0, 0, h), .2, 'leafB', .17, 10); ball(0, 0, h, .17, 'leafB'); [limb([(0, 0, z), (.5 * s, 0, z + .05), (.55 * s, 0, z + .8)], .13, 'leafB', 'leafB', 1) for s, z in ((1, h * .4), (-1, h * .55))]
def palm(h=6, seed=0):
    limb([(0, 0, 0), (.1, 0, h * .35), (.25, 0, h * .7), (.3, 0, h)], .14, 'bark', 'bark', 1.05)
    for i in range(13): a = i / 13 * 6.28; d = Vector((C(a), S(a), 0)); p = Vector((.3, 0, h)); [box(*(p + d * (.35 + j * .42) + Vector((0, 0, .25 - (j - .6) ** 2 * .17))), .5, .24 - .04 * j, .03, 'leafB', 0, rz=math.degrees(a), ry=-14 + j * 24) for j in range(4)]
def bush(k='leafB', r=.6, seed=0): [rock(C(i * 2.2) * r * .5, S(i * 2.2) * r * .5, r * .5, r * .6, k, (1, 1, .85), seed * 9 + i, 2, .5) for i in range(5)]
def sandbags(L, y=0, n=3):
    for r in range(n): [ball(-L / 2 + .25 + i * .42 + (r % 2) * .2, y, .13 + r * .2, .25, 'sand', sc=(1, .62, .5), seg=10) for i in range(int(L / .42))]
def barrel_(m='red', x=0, y=0, h=.9): cyl((x, y, 0), (x, y, h), .3, m, seg=18); [torus(x, y, z, .3, .025, m) for z in (.05, h * .35, h * .65, h - .03)]; cyl((x + .12, y, h), (x + .12, y, h + .03), .05, 'steel')
def crate(x=0, y=0, s=.8, m='wood', z=0): box(x, y, z + s / 2, s, s, s, m, .04); [box(x + a * s * .5, y, z + b * s, .05, s * 1.02, .1, 'brown', .1) for a in (1, -1) for b in (.07, .93)]; [box(x, y + a * s * .5, z + s / 2, s * 1.2, .04, .1, 'brown', .1, ry=42) for a in (1, -1)]
def ammo_box(x=0, y=0): box(x, y, .22, .9, .42, .4, 'olive', .08); box(x, y, .44, .94, .46, .08, 'olive', .1); [box(x + i, y - .22, .36, .08, .04, .14, 'chrome') for i in (-.25, .25)]
def conc(L=1.6): prism([(-.32, 0), (.32, 0), (.28, .18), (.12, .4), (.1, .82), (-.1, .82), (-.12, .4), (-.28, .18)], -L / 2, L / 2, 'concrete', .02)
def wreck(k, seed=0):
    v = V[k]; v['b']()
def lamp(h=4.2, on=True): cyl((0, 0, 0), (0, 0, h), .07, 'dark', .05); limb([(0, 0, h), (.5, 0, h + .2), (1.0, 0, h + .12)], .045, 'dark', 'dark', 1); box(1.05, 0, h + .06, .45, .2, .09, 'dark', .3); on and box(1.05, 0, h, .36, .15, .03, 'eAmber', 0)
def panels(z, n=2): [box(0, -.3 + i * .6, z, 1.05, .52, .04, 'glass', 0, rx=28) for i in range(n)]

# ------------------------------------------------ structures: id -> (footprint tiles, height m, builder)
def pad(n=1): box(0, 0, .05, T * n * .96, T * n * .96, .1, 'concrete', .2)
def ped(m='olive'): pad(); sandbags(1.0, -.45, 2); cyl((0, 0, .1), (0, 0, .75), .2, 'dark', .14); cyl((0, 0, .7), (0, 0, .85), .3, 'steel'); [box(C(a) * .33, S(a) * .33, .25, .4, .1, .1, m, .2, rz=math.degrees(a), ry=30) for a in (0, 1.57, 3.14, 4.71)]
def tower(h=2.6):
    pad(); [cyl((x, y, 0), (x * .8, y * .8, h), .07, 'wood') for x in (.5, -.5) for y in (.5, -.5)]; [cyl((x * .97, -.49, z), (-x * .85, -.44, z + h * .4), .04, 'wood') for x in (.5, -.5) for z in (.15, h * .5)]; [cyl((-.49 * s, x * .97, z), (-.44 * s, -x * .85, z + h * .4), .04, 'wood') for x in (.5, -.5) for z in (.15, h * .5) for s in (1,)]
    box(0, 0, h, 1.25, 1.25, .1, 'wood', .1); [box(x, y, h + .3, sx, sy, .4, 'wood', .1) for x, y, sx, sy in ((0, .6, 1.25, .06), (0, -.6, 1.25, .06), (.6, 0, .06, 1.25), (-.6, 0, .06, 1.25))]
def shed(n=2, h=1.7, wall='siding', roof='shingle', door='eWindow', extra=None):
    pad(n); w = T * n * .82; box(0, 0, h / 2 + .1, w, w, h, wall, .02); prism([(-w * .56, h + .05), (0, h + .75), (w * .56, h + .05)], -w * .56, w * .56, roof, .03); box(-w * .2, -w / 2 - .01, .75, .5, .06, 1.2, 'panel', .05); box(w * .22, -w / 2 - .01, 1.15, .6, .05, .5, door, 0); box(w * .22, -w / 2 - .03, 1.15, .68, .04, .06, 'white'); box(-w / 2 - .01, 0, 1.15, .05, .6, .5, door, 0)
    if extra: extra(w, h)
ST = {
 'barricade': (1, 1.2, lambda: [sandbags(1.25, -.15, 3), sandbags(1.25, .2, 2), box(.1, .3, .5, .16, .05, 1.1, 'wood', .1, rx=-12), box(-.35, .3, .5, .16, .05, 1.0, 'wood', .1, rx=-12, ry=10)]),
 'wall': (1, 1.6, lambda: [box(0, 0, .65, T * .98, T * .5, 1.3, 'concrete', .06), box(0, 0, .65, T * .5, T * .98, 1.3, 'concrete', .06), box(0, 0, .7, T * .62, T * .62, 1.5, 'steel', .08), [box(x, y, 1.3, .3, .08, .08, 'yellow', .1) for x in (-.4, .4) for y in (0,)]]),
 'gate': (1, 1.6, lambda: [box(x, 0, .8, .16, .3, 1.6, 'dark', .1) for x in (-.6, .6)] + [box(0, 0, .3 + i * .33, 1.1, .08, .24, ('yellow', 'black')[i % 2], .1) for i in range(4)] + [ball(-.6, 0, 1.68, .08, 'eAmber')]),
 'watchtower': (1, 3.8, lambda: [tower(2.6), [cyl((x, y, 2.6), (x, y, 3.5), .04, 'wood') for x in (.55, -.55) for y in (.55, -.55)], prism([(-.8, 3.45), (0, 3.85), (.8, 3.45)], -.8, .8, 'blue', .02)]),
 'turret_mount': (1, 1.0, ped), 'sniper_nest': (1, 2.8, lambda: [tower(2.0), sandbags(1.1, -.5, 1)]),
 'porch_mount': (1, 1.0, lambda: [pad(), crate(0, 0, .62), cyl((0, 0, .6), (0, 0, .85), .14, 'dark'), sandbags(1.1, -.5, 2)]), 'energy_mount': (1, 1.1, lambda: [pad(), cyl((0, 0, .1), (0, 0, .75), .36, 'bone', .24, 8), torus(0, 0, .4, .36, .04, 'eCyan'), cyl((0, 0, .75), (0, 0, .87), .32, 'dark')]),
 'electric_fence': (1, 1.4, lambda: [[cyl((x, 0, 0), (x, 0, 1.2), .06, 'dark') for x in (-.6, 0, .6)], [cyl((-.65, 0, z), (.65, 0, z), .02, 'eCyan') for z in (.35, .65, .95)], [ball(x, 0, 1.22, .07, 'white') for x in (-.6, 0, .6)], box(0, -.12, .5, .3, .05, .22, 'yellow', .1)]),
 'emp_tower': (1, 3.0, lambda: [pad(), cyl((0, 0, .1), (0, 0, 2.2), .16, 'dark', .1), [torus(0, 0, .6 + i * .28, .34 - i * .03, .05, 'copper') for i in range(6)], ball(0, 0, 2.5, .32, 'chrome'), torus(0, 0, 2.5, .42, .035, 'eCyan')]),
 'shield_gen': (1, 1.8, lambda: [pad(), cyl((0, 0, .1), (0, 0, .5), .5, 'steel', .4, 8), [limb([(C(a) * .42, S(a) * .42, .4), (C(a) * .5, S(a) * .5, 1.0), (C(a) * .2, S(a) * .2, 1.5)], .06, 'bone') for a in (.5, 2.6, 4.7)], ball(0, 0, .95, .28, 'eCyan')]),
 'drone_hangar': (2, 1.8, lambda: [pad(2), prism([(-1, .1), (-1, .7), (-.7, 1.2), (.7, 1.2), (1, .7), (1, .1)], -.3, 1.05, 'steel', .03), box(0, -.32, .55, 1.4, .04, .8, 'black'), cyl((0, -.75, .1), (0, -.75, .14), .42, 'dark'), torus(0, -.75, .15, .34, .03, 'eAmber'), ball(0, -.75, .3, .17, 'white', sc=(1.2, 1, .5)), cyl((.6, .6, 1.2), (.6, .6, 1.9), .03, 'dark'), ball(.6, .6, 1.92, .05, 'eRed')]),
 'searchlight': (1, 1.9, lambda: [pad(), [cyl((C(a) * .5, S(a) * .5, .1), (0, 0, 1.2), .04, 'yellow') for a in (.5, 2.6, 4.7)], cyl((0, .15, 1.4), (.0, -.3, 1.3), .27, 'yellow', .32), ball(0, -.3, 1.3, .27, 'eWhite', sc=(1, .4, 1))]),
 'repair_station': (1, 2.0, lambda: [pad(), box(0, .2, .45, 1.0, .5, .7, 'red', .06), [box(0, -.06, .25 + i * .2, .8, .02, .03, 'chrome') for i in range(3)], limb([(-.3, .2, .8), (-.35, .1, 1.4), (.1, -.1, 1.7), (.35, -.35, 1.3)], .06, 'yellow'), ball(.38, -.38, 1.25, .08, 'eAmber'), cyl((.35, .3, .8), (.35, .3, 1.0), .12, 'steel')]),
 'decoy': (1, 1.9, lambda: [pad(), cyl((0, 0, .1), (0, 0, .7), .04, 'steel'), box(0, 0, 1.0, .34, .46, .5, 'plaid', .3), ball(0, 0, 1.45, .16, 'white'), cyl((0, 0, 1.56), (0, 0, 1.7), .2, 'red', .08), [cyl((0, .22 * s, 1.15), (.05, .6 * s, 1.35), .06, 'plaid') for s in (1, -1)], box(.25, 0, .25, .35, .3, .22, 'black'), ball(.44, 0, .26, .07, 'eAmber')]),
 'machine_trap': (1, .5, lambda: [torus(0, 0, .08, .55, .05, 'dark'), [cyl((C(a) * .5, S(a) * .5, .1), (C(a) * .38, S(a) * .38, .36), .05, 'chrome', .005, 5) for a in (i / 12 * 6.28 for i in range(12))], cyl((0, 0, .04), (0, 0, .1), .22, 'orange'), cyl((.5, 0, .06), (.68, .3, .05), .03, 'steel')]),
 'generator': (1, 1.3, lambda: [pad(), box(0, 0, .55, 1.1, .7, .7, 'yellow', .08), box(-.2, -.36, .55, .5, .03, .4, 'black'), [box(-.2, -.38, .42 + i * .09, .46, .02, .03, 'steel') for i in range(4)], cyl((.35, .1, .9), (.35, .1, 1.35), .05, 'dark'), torus(.36, -.36, .55, .13, .02, 'chrome', rx=90), ball(.36, -.37, .72, .04, 'eGreen')]),
 'solar': (1, 1.1, lambda: [pad(), cyl((0, 0, .1), (0, 0, .65), .06, 'steel'), box(0, 0, .75, 1.2, 1.1, .05, 'glass', 0, rx=30), box(0, .01, .73, 1.26, 1.16, .04, 'chrome', 0, rx=30)] + [box(-.4 + i * .4, -.02, .79, .02, 1.1, .02, 'chrome', 0, rx=30) for i in range(3)]),
 'battery': (1, 1.3, lambda: [pad(), [box(-.35 + i * .35, 0, .55, .3, .7, .85, ('steel', 'dark', 'steel')[i], .08) for i in range(3)], [box(-.35 + i * .35, -.36, .5 + .1 * k, .16, .03, .05, 'eGreen', 0) for i in range(3) for k in range(3)], [cyl((-.35 + i * .35, 0, .97), (-.35 + i * .35, 0, 1.08), .05, 'copper') for i in range(3)]]),
 'water_collector': (1, 1.9, lambda: [pad(), cyl((0, 0, .1), (0, 0, 1.05), .42, 'blue', seg=18), [torus(0, 0, z, .42, .02, 'steel') for z in (.3, .7, 1.03)], cyl((0, 0, 1.05), (0, 0, 1.6), .1, 'canvas', .66, 10), cyl((.42, 0, .3), (.55, 0, .3), .04, 'copper')]),
 'greenhouse': (2, 2.0, lambda: [pad(2), [prism([(-1.05, .1), (-1.05, 1.1), (0, 1.75), (1.05, 1.1), (1.05, .1), (1.0, .1), (1.0, 1.07), (0, 1.68), (-1.0, 1.07), (-1.0, .1)], y - .03, y + .03, 'white', 0) for y in (-1.05, -.35, .35, 1.05)], [cyl((x, -1.05, z), (x, 1.05, z), .025, 'white') for x, z in ((-1.03, 1.1), (1.03, 1.1), (0, 1.73), (-1.03, .5), (1.03, .5))], [box(x, 0, .25, .5, 1.9, .28, 'wood', .1) for x in (-.6, .1, .75)], [bush('leafB', .2, i) if 0 else rock((-.6, .1, .75)[i % 3], -.8 + (i // 3) * .32, .5, .19, ('leafB', 'pine', 'leafB')[i % 3], seed=i, jag=.5) for i in range(18)], [ball((-.6, .1, .75)[i % 3], -.7 + (i // 3) * .5, .66, .06, 'red') for i in range(9)]]),
 'kitchen': (2, 2.4, lambda: shed(2, 1.6, 'brick', 'red', extra=lambda w, h: [cyl((w * .25, .3, h), (w * .25, .3, h + 1.1), .13, 'steel'), box(-.1, -w * .5 - .35, .5, 1.0, .5, .08, 'wood'), cyl((.0, -w * .5 - .35, .55), (.0, -w * .5 - .35, .72), .16, 'dark')])),
 'medical': (2, 2.4, lambda: shed(2, 1.6, 'white', 'canvas', extra=lambda w, h: [box(w * .22, -w * .5 - .05, 1.72, .12, .04, .4, 'eRed', 0), box(w * .22, -w * .5 - .05, 1.72, .4, .04, .12, 'eRed', 0)])),
 'ammo_shop': (2, 2.4, lambda: shed(2, 1.6, 'olive', 'steel', extra=lambda w, h: [crate(.75, -w * .5 - .4, .42, 'olive'), crate(.3, -w * .5 - .45, .36), cyl((-w * .3, .3, h), (-w * .3, .3, h + .8), .08, 'dark')])),
 'research_lab': (2, 2.6, lambda: shed(2, 1.6, 'steel', 'dark', 'eCyan', extra=lambda w, h: [cyl((0, .2, h + .5), (0, .2, h + 1.2), .04, 'dark'), cyl((0, .2, h + 1.1), (.1, .05, h + 1.35), .05, 'white', .42)])),
 'fabricator': (2, 2.4, lambda: [pad(2), box(0, .2, .85, 2.0, 1.4, 1.5, 'bone', .05), box(0, -.55, .5, 1.6, .5, .2, 'dark'), box(0, -.52, .95, 1.3, .06, .5, 'eAmber', 0), limb([(-.8, -.2, 1.6), (-.8, -.5, 2.2), (-.1, -.7, 2.1), (.1, -.7, 1.3)], .09, 'yellow'), [cyl((.5 + i * .3, .5, 1.6), (.5 + i * .3, .5, 2.2), .09, 'steel') for i in range(2)]]),
 'storage': (2, 2.2, lambda: [pad(2), box(0, .2, .8, 2.3, 1.2, 1.4, 'blue', .02), [box(-1.05 + i * .19, -.41, .8, .07, .04, 1.3, 'blue', .1) for i in range(12)], crate(.7, -.85, .5), crate(.1, -.9, .4), barrel_('red', -.6, -.85, .75)]),
 'housing': (2, 2.6, lambda: shed(2, 1.7, 'panel', 'shingle', extra=lambda w, h: [cyl((-w * .25, .3, h), (-w * .25, .3, h + .95), .09, 'dark'), box(-w * .2, -w * .5 - .3, .15, .8, .5, .1, 'wood')])),
 'robot_bay': (2, 2.4, lambda: [pad(2), prism([(-1.1, .1), (-1.1, 1.6), (1.1, 1.6), (1.1, .1), (.8, .1), (.8, 1.3), (-.8, 1.3), (-.8, .1)], -.2, 1.1, 'yellow', .03), box(0, 1.05, .7, 1.7, .05, 1.2, 'dark'), box(0, -.4, .12, 1.4, 1.2, .06, 'steel'), [ball(x, -.22, 1.45, .09, 'eCyan') for x in (-.5, 0, .5)]]),
}
def house():
    """Rybot's split-level: gray siding, stone base, warm windows, chimney. 9.5 x 6.8 m (7x5 tiles)."""
    L, W, H = 9.3, 6.6, 3.5; box(0, 0, .55, L, W, 1.1, 'rock', .02); box(0, 0, 2.2, L, W, 2.5, 'siding', .01); [box(0, y, 1.3 + i * .27, L + .02, .03, .02, 'steel', 0) for i in range(8) for y in (-W / 2,)]; [box(-L / 2, 0, 1.3 + i * .27, .03, W + .02, .02, 'steel', 0) for i in range(8)]
    with at(rz=90): prism([(-W * .57, H - .1), (0, H + 1.45), (W * .57, H - .1), (0, H + 1.2)], -L * .55, L * .55, 'shingle', .03); prism([(-W * .5, H - .1), (0, H + 1.25), (W * .5, H - .1)], -L * .5, L * .5, 'siding')
    box(2.8, 1.0, H + 1.2, .9, .9, 2.2, 'brick', .03); box(2.8, 1.0, H + 2.35, 1.05, 1.05, .15, 'concrete')
    def win(x, w, z=2.4, h=1.0): box(x, -W / 2 - .02, z, w, .06, h, 'eWindow', 0); [box(x + s * w / 2, -W / 2 - .05, z, .07, .06, h + .1, 'white') for s in (-1, 0, 1)]; [box(x, -W / 2 - .05, z + s * h / 2, w + .1, .06, .07, 'white') for s in (-1, 1)]; [box(x + s * (w / 2 + .22), -W / 2 - .04, z, .3, .05, h + .1, 'black') for s in (-1, 1)]
    win(-3.2, 1.5, 2.6, .7); win(2.3, 2.6); box(-.6, -W / 2 - .03, 2.15, .95, .08, 2.0, 'panel', .03); box(-.6, -W / 2 - .06, 2.15, 1.15, .04, 2.15, 'white'); box(-.6, -W / 2 - .09, 2.12, .92, .04, 1.95, 'panel'); ball(.1, -W / 2 - .15, 2.7, .11, 'eAmber')
    [box(-.6, -W / 2 - .3 - i * .3, 1.0 - i * .22, 1.7, .32, .22 + .0 * i, 'concrete', .05) for i in range(5)]; box(-.6, -W / 2 - .5, .5, 1.6, .9, 1.0, 'rock', .02)
    [cyl((x, -W / 2 - 1.5, .2), (x, -W / 2 - .3, 1.95), .035, 'dark') for x in (-1.45, .25)]; box(3.6, -W / 2 - .02, .55, 1.0, .08, 1.0, 'eWindow', 0); box(3.6, -W / 2 - .05, .55, 1.15, .05, 1.1, 'dark'); box(3.6, -W / 2 - .08, .55, .95, .05, .95, 'panel'); box(3.6, -W / 2 - .12, .7, .3, .04, .3, 'eAmber')
    box(-L / 2 - .02, 1, 2.5, .06, 1.5, .8, 'eWindow', 0); [box(-L / 2 - .04, 1 + s * .75, 2.5, .06, .07, .9, 'white') for s in (-1, 0, 1)]
    [bush(('leafA', 'leafB', 'red')[i % 3] if i % 3 < 2 else 'leafA', .55, i) if 0 else rock(-3.6 + i * .62 + (2.2 if i > 3 else 0), -W / 2 - .6, .45, .5, ('leafA', 'leafB')[i % 2], seed=i, jag=.5) for i in range(8)]
def nhouse(wall, roof): # neighbour
    box(0, 0, 1.4, 6, 5, 2.8, wall, .01)
    with at(rz=90): prism([(-2.9, 2.7), (0, 4.3), (2.9, 2.7)], -3.3, 3.3, roof, .03)
    box(-.4, -2.53, 1.2, .9, .06, 1.9, 'panel'); [box(x, -2.53, 1.6, 1.1, .05, .9, 'glass', 0) for x in (-2, 1.6)]; [box(x, -2.56, 1.6, 1.2, .03, .08, 'white') for x in (-2, 1.6)]; box(-3.03, 0, 1.6, .05, 1.2, .9, 'glass', 0)

PR = {  # hunting props: id -> (cell w, cell h, builder)
 **{f'pine{i}': (3.2, 5.2, (lambda i: lambda: tree('pine', 4.4 + i * .5, i))(i)) for i in range(3)}, **{f'autumn{i}': (3.8, 4.8, (lambda i: lambda: tree(('leafA', 'red', 'leafB')[i], 4.2, i + 5))(i)) for i in range(3)},
 'bare0': (3, 4.4, lambda: tree('bare', 4.0, 3)), 'joshua0': (3.4, 4.2, lambda: joshua(1)), 'joshua1': (3.4, 4.2, lambda: joshua(8, 3.6)), 'cactus0': (2, 3.4, saguaro), 'palm0': (4, 6.6, lambda: palm(5.6)), 'bush0': (1.8, 1.6, lambda: bush('leafB', .6, 1)), 'bush1': (1.8, 1.6, lambda: bush('leafA', .6, 2)), 'bush2': (1.8, 1.6, lambda: bush('grass', .55, 3)),
 **{f'rock{i}': (2.6, 2.2, (lambda i: lambda: [rock(0, 0, .4, .9, 'rock', seed=i), rock(.7, -.3, .2, .4, 'rock', seed=i + 9)])(i)) for i in range(2)}, 'redrock0': (3.2, 3, lambda: [rock(0, 0, .6, 1.1, 'redrock', (1, .8, 1.1), 4), rock(-.8, -.3, .2, .5, 'redrock', seed=5)]), 'snowrock0': (2.6, 2.2, lambda: [rock(0, 0, .4, .9, 'rock', seed=3), rock(0, 0, .75, .78, 'snow', (1, 1, .5), 3)]),
 'barrel_red': (1.0, 1.4, lambda: barrel_('red')), 'barrel_blue': (1.0, 1.4, lambda: barrel_('blue')), 'crate': (1.3, 1.5, lambda: crate()), 'ammo_box': (1.4, 1.0, ammo_box), 'barrier': (1.2, 2.6, conc), 'sandbags': (2.6, 1.4, lambda: sandbags(2.2)),
 'dumpster': (2.8, 2.4, lambda: [box(0, 0, .7, 2.2, 1.2, 1.2, 'green', .04), box(0, 0, 1.35, 2.3, 1.3, .08, 'dark'), [box(-.8 + i * .4, -.61, .7, .06, .05, 1.1, 'green') for i in range(5)]]), 'container': (7, 4.6, lambda: [box(0, 0, 1.25, 6, 2.3, 2.5, 'orange', .01), [box(-2.85 + i * .3, -1.16, 1.25, .12, .05, 2.3, 'orange', .1) for i in range(20)]]), 'hay': (1.8, 1.9, lambda: [cyl((-.6, 0, .65), (.6, 0, .65), .65, 'sand', seg=20), torus(-.6, 0, .65, .4, .05, 'sand', ry=90)]), 'pump': (1.4, 2.6, lambda: [box(0, 0, .1, 1.0, .7, .2, 'concrete'), box(0, 0, 1.0, .7, .45, 1.6, 'red', .08), box(0, -.24, 1.35, .5, .03, .4, 'white'), box(0, 0, 1.95, .8, .5, .3, 'cream', .2)]),
 'wall_seg': (4.4, 3, lambda: [box(0, 0, .9, 4, .35, 1.8, 'brick', .01), rock(1.8, 0, 1.6, .5, 'brick', seed=2), rock(-1.9, -.4, .1, .35, 'brick', seed=3)]), 'fence': (3.4, 1.7, lambda: [[box(-1.5 + i * .3, 0, .55, .22, .05, 1.1, 'white', .1) for i in range(11)], [box(0, .05, z, 3.2, .05, .1, 'white') for z in (.3, .85)]]), 'lamp': (3, 5, lambda: lamp()), 'mailbox': (1, 1.6, lambda: [box(0, 0, .5, .1, .1, 1, 'wood'), box(0, 0, 1.1, .28, .55, .28, 'blue', .3), box(.16, .1, 1.3, .03, .05, .25, 'red')]),
 'corn': (1.6, 2.6, lambda: [[cyl((x, y, 0), (x + .05, y, 1.9), .035, 'leafB'), [box(x + .2 * s, y, z, .5, .07, .02, 'grass', 0, ry=-35 * s) for s in (1, -1) for z in (.6, 1.0, 1.4)], cyl((x, y, 1.9), (x, y, 2.1), .05, 'gold', .01)] for x in (-.4, 0, .4) for y in (-.3, .3)]), 'tent': (3, 2.6, lambda: prism([(-1.2, 0), (0, 1.6), (1.2, 0)], -1.2, 1.2, 'canvas', .02)), 'wreck_sedan': (4.6, 3.4, lambda: wreck('sedan')), 'wreck_pickup': (6, 3.8, lambda: wreck('pickup')), 'wreck_bus': (10.4, 5.6, lambda: wreck('school_bus')), 'ac_unit': (1.6, 1.6, lambda: [box(0, 0, .5, 1.1, 1.0, .9, 'white', .05), cyl((0, 0, .95), (0, 0, .98), .42, 'dark'), torus(0, 0, .98, .42, .03, 'steel')]), 'flamingo': (.9, 1.4, lambda: [cyl((0, 0, 0), (0, 0, .6), .02, 'steel'), ball(0, 0, .7, .2, '#e0607e', sc=(1.4, .8, .8)), limb([(.22, 0, .75), (.32, 0, 1.05), (.2, 0, 1.2), (.36, 0, 1.22)], .04, '#e0607e', '#e0607e', 1)]),
}
def rig(e): reset(); sun(); area((-60, -30, 60), (0, 0, 0), 5200, (.62, .74, 1), 60)
def one(name, rel, w, h, ppm, elev, fn, foot=.2, rot=0, r=2, q=86, samples=None):
    rig(0); samples and setattr(bpy.context.scene.cycles, 'samples', samples)
    with at(rz=rot): fn()
    se = math.sin(math.radians(elev)); ce = math.cos(math.radians(elev)); ortho_cam(elev, max(w, h), (0, 0, (.5 - foot) * h / ce)); save(paint(render(w * ppm, h * ppm, name), r), rel, q); return dict(w=round(w * ppm), h=round(h * ppm), ax=.5, ay=round(1 - foot, 3), ppm=ppm)

# ------------------------------------------------ parallax scenery
W_ = 40.0
def fbm(x, y, seed, sc, per=W_, oct=5):
    from mathutils import noise
    a = x / per * math.tau; R = per / math.tau / sc; return sum(noise.noise(Vector((C(a) * R * 2 ** o + seed * 7.1, S(a) * R * 2 ** o + seed * 3.3, y / sc * 2 ** o))) / 2 ** o for o in range(oct))
def terrain(m, y0, y1, h, sc, seed, z0=0, ridge=False, nx=220, ny=36, mesa=False, slope=0):
    bm = bmesh.new(); V_ = []
    for j in range(ny + 1):
        y = y0 + (y1 - y0) * j / ny; row = []
        for i in range(nx + 1):
            x = -W_ * .75 + W_ * 1.5 * i / nx; n = fbm(x, y, seed, sc)
            if ridge: n = 1 - abs(n) * 2.2
            else: n = .5 + n
            if mesa: n = min(1, max(0, (n - .42) * 6)) * .8 + max(0, n) * .2
            env = math.sin(math.pi * min(1, j / ny * 1.0 + .0)) if not slope else j / ny
            row.append(bm.verts.new((x, y, z0 + max(-.2, n) * h * (.25 + .75 * env))))
        V_.append(row)
    for j in range(ny):
        for i in range(nx): bm.faces.new((V_[j][i], V_[j][i + 1], V_[j + 1][i + 1], V_[j + 1][i]))
    from kit import _obj
    return _obj(bm, m, not mesa, Matrix.Identity(4))
def scatter(fn, n, seed, y=(0, 6), zf=None, s=(.8, 1.3)):
    rg = random.Random(seed)
    for i in range(n):
        x = -W_ / 2 + (i + rg.random() * .9) * W_ / n; yy = y[0] + rg.random() * (y[1] - y[0]); k = s[0] + rg.random() * (s[1] - s[0]); rot = rg.random() * 360; sd = rg.randrange(999)
        for dx in (-W_, 0, W_):
            if abs(x + dx) < W_ * .5 + 5:
                with at(x + dx, yy, zf(x, yy) if zf else 0, rz=rot if fn not in FLAT else 0, s_=k): fn(sd)
def bldg(sd, lo=4, hi=14):
    rg = random.Random(sd); w, h = 2 + rg.random() * 2.5, lo + rg.random() * (hi - lo); m = rg.choice(['concrete', 'brick', 'dark', 'steel']); box(0, 0, h / 2, w, w, h, m, .01)
    for z in range(int(h / .8)):
        for x in range(int(w / .6)): box(-w / 2 + .4 + x * .6, -w / 2 - .01, .6 + z * .8, .34, .03, .42, 'eWindow' if rg.random() < .09 else 'black', 0)
    rg.random() < .5 and box(rg.random() - .5, 0, h, w * .8, w * .8, 1.2, m, .02, ry=rg.random() * 20); cyl((0, 0, h), (0, 0, h + 1.6), .05, 'dark')
def silo(sd): cyl((0, 0, 0), (0, 0, 4.5), 1, 'steel', seg=18); ball(0, 0, 4.5, 1, 'steel', sc=(1, 1, .6)); box(2.6, 0, 1.4, 3, 2.6, 2.8, 'red', .01); prism([(.9, 2.7), (1.5, 4.0), (3.7, 4.0), (4.3, 2.7)], -1.5, 1.5, 'dark')
def stack(sd): cyl((0, 0, 0), (0, 0, 6), .6, 'brick', .42); torus(0, 0, 5.6, .46, .1, 'red'); box(2.2, 0, 1.4, 3.4, 3, 2.8, 'steel', .01); [box(1 + i * .8, -1.52, 1.8, .5, .03, .6, 'eDimRed', 0) for i in range(4)]
def pole(sd): cyl((0, 0, 0), (0, 0, 5), .09, 'wood'); box(0, 0, 4.5, 1.6, .1, .1, 'wood'); box(0, 0, 4.1, 1.2, .1, .1, 'wood')
def board(sd):
    [box(x, 0, 1.6, .16, .16, 3.2, 'dark') for x in (-1.5, 1.5)]; box(0, 0, 3.8, 5, .16, 2.2, 'cream', .01); t = ['STAY INDOORS', 'OBEY KIOSK 9', 'NEXT GAS: NEVER', "PAPA'S PIES", 'HUMANS: YIELD', 'TANGLWOOD ->'][sd % 6]; text(t, 0, -.1, 3.95, .55, ('#9c2a1f', '#27446b', '#1c1c1c')[sd % 3]); box(0, -.09, 3.2, 4, .02, .12, 'red', 0)
def sign(sd): cyl((0, 0, 0), (0, 0, 2), .05, 'steel'); box(0, -.06, 2.1, .9, .05, .7, 'green', .1); text(['I-80', 'I-40', '66', 'I-70'][sd % 4], 0, -.1, 2.1, .32, '#f0eee0')
def deadcar(sd): v = V[['sedan', 'pickup', 'wagon', 'minivan'][sd % 4]]; v['b'](lights=False)
def shouse(sd): nhouse(['siding', 'cream', 'brick', 'white', 'blue'][sd % 5], ['shingle', 'red', 'dark'][sd % 3])
def mill(sd): cyl((0, 0, 0), (0, 0, 4.6), .13, 'white', .08); [cyl((0, -.2, 4.6), (C(a) * 2, -.2, 4.6 + S(a) * 2), .11, 'white', .02) for a in (.4 + sd, 2.5 + sd, 4.6 + sd)]
FLAT = {bldg, silo, stack, pole, board, sign, deadcar, shouse, mill}
t_ = lambda k, h: (lambda sd: tree(k, h, sd))
BIO = {  # biome -> (far, mid, near) builders. far/mid/near rendered as tiling strips
 'socal': (lambda: [terrain('rock', 10, 40, 5, 9, 1, ridge=True)], lambda: [terrain('sand', 4, 24, 2.4, 7, 2), scatter(lambda s: bldg(s, 3, 6.4), 9, 3, (12, 18)), scatter(lambda s: palm(4.2, s), 9, 4, (3, 8))], lambda: [scatter(lambda s: palm(5, s), 4, 5, (2, 4)), scatter(deadcar, 2, 6, (1, 2), s=(1, 1)), scatter(board, 1, 0, (3, 4)), scatter(lambda s: bush('leafB', .5, s), 9, 7, (0, 3))]),
 'desert': (lambda: [terrain('rock', 10, 40, 5.6, 9, 11, ridge=True)], lambda: [terrain('sand', 4, 26, 2.6, 8, 12), scatter(joshua, 12, 13, (4, 16)), scatter(lambda s: rock(0, 0, .3, .9, 'rock', seed=s), 10, 14, (4, 12))], lambda: [scatter(joshua, 5, 15, (1, 4), s=(1.1, 1.6)), scatter(lambda s: rock(0, 0, .2, .7, 'rock', seed=s), 9, 16, (0, 3)), scatter(lambda s: bush('grass', .5, s), 12, 17, (0, 3)), scatter(deadcar, 2, 18, (1, 2), s=(1, 1)), scatter(board, 1, 3, (4, 5))]),
 'canyon': (lambda: [terrain('redrock', 10, 40, 6.6, 9, 21, mesa=True)], lambda: [terrain('redrock', 5, 26, 4, 7, 22, mesa=True), scatter(lambda s: rock(0, 0, .4, 1.2, 'redrock', seed=s), 12, 23, (3, 8))], lambda: [scatter(lambda s: rock(0, 0, .4, 1.1, 'redrock', seed=s), 9, 24, (0, 4)), scatter(lambda s: saguaro(2.8), 4, 25, (1, 4)), scatter(lambda s: bush('grass', .5, s), 12, 26, (0, 3)), scatter(sign, 1, 27, (.5, 1)), scatter(lambda s: tree('bare', 3, s), 3, 28, (1, 4))]),
 'mountain': (lambda: [terrain('rock', 10, 40, 6.6, 8, 31, ridge=True), terrain('snow', 20, 40, 7.6, 8, 31, -.5, ridge=True)], lambda: [terrain('pine', 4, 24, 2.6, 8, 32), scatter(t_('pine', 3.8), 30, 33, (4, 14))], lambda: [scatter(t_('pine', 5), 11, 34, (1, 5)), scatter(lambda s: rock(0, 0, .3, .9, 'rock', seed=s), 8, 35, (0, 3)), scatter(sign, 1, 37, (.5, 1)), scatter(lambda s: bush('leafB', .5, s), 8, 36, (0, 3))]),
 'plains': (lambda: [terrain('grass', 10, 40, 2.4, 14, 41)], lambda: [terrain('sand', 4, 26, 1.4, 12, 42), scatter(mill, 5, 43, (12, 20)), scatter(silo, 2, 44, (7, 10)), scatter(t_('leafB', 4), 5, 45, (6, 12))], lambda: [scatter(pole, 4, 46, (2, 2.5), s=(1, 1)), scatter(lambda s: bush('grass', .5, s), 22, 47, (0, 3)), scatter(deadcar, 1, 48, (1, 2), s=(1, 1)), scatter(board, 1, 4, (4, 5)), scatter(lambda s: PR['hay'][2](), 4, 49, (2, 5))]),
 'farmland': (lambda: [terrain('leafB', 10, 40, 3, 12, 51)], lambda: [terrain('grass', 4, 26, 1.4, 10, 52), scatter(silo, 4, 53, (6, 12)), scatter(t_('leafB', 5), 9, 54, (5, 14)), scatter(t_('leafA', 5), 5, 55, (5, 14))], lambda: [scatter(lambda s: PR['corn'][2](), 24, 56, (1, 4), s=(1, 1.4)), scatter(pole, 4, 57, (.5, 1), s=(1, 1)), scatter(board, 1, 1, (5, 6))]),
 'industrial': (lambda: [terrain('dark', 10, 40, 2, 12, 61), scatter(lambda s: bldg(s, 4, 10), 15, 62, (14, 24))], lambda: [terrain('concrete', 4, 20, .8, 10, 63), scatter(stack, 6, 64, (6, 13)), scatter(lambda s: bldg(s, 2.5, 5), 7, 65, (5, 10))], lambda: [scatter(deadcar, 4, 66, (1, 3), s=(1, 1)), scatter(lambda s: lamp(5, s % 2), 4, 67, (.5, 1), s=(1, 1)), scatter(lambda s: PR['container'][2](), 2, 68, (3, 5), s=(.9, 1)), scatter(lambda s: PR['barrier'][2](), 6, 69, (0, 1)), scatter(board, 1, 4, (5, 6))]),
 'south': (lambda: [terrain('pine', 10, 40, 4, 10, 71)], lambda: [terrain('leafB', 4, 24, 2, 8, 72), scatter(t_('leafB', 4.6), 24, 73, (4, 14))], lambda: [scatter(t_('leafB', 5.5), 7, 74, (2, 5)), scatter(lambda s: bush('leafB', .7, s), 18, 75, (0, 3)), scatter(pole, 3, 76, (.5, 1), s=(1, 1)), scatter(deadcar, 1, 77, (1, 2), s=(1, 1)), scatter(board, 1, 2, (5, 6))]),
 'appalachia': (lambda: [terrain('leafA', 10, 40, 6, 10, 81), terrain('pine', 8, 24, 4, 9, 82)], lambda: [terrain('leafA', 4, 22, 2.4, 8, 83), scatter(t_('leafA', 4), 18, 84, (4, 13)), scatter(t_('pine', 4.4), 10, 85, (4, 13)), scatter(t_('red', 4), 5, 86, (4, 12))], lambda: [scatter(t_('leafA', 5), 6, 87, (2, 5)), scatter(t_('pine', 5), 4, 88, (2, 5)), scatter(lambda s: bush('leafA', .6, s), 14, 89, (0, 3)), scatter(sign, 1, 90, (.5, 1)), scatter(lambda s: rock(0, 0, .2, .7, 'rock', seed=s), 6, 91, (0, 2))]),
 'suburb': (lambda: [terrain('leafA', 10, 40, 6, 10, 81), terrain('pine', 8, 24, 4, 9, 82)], lambda: [terrain('grass', 4, 22, 1.4, 9, 93), scatter(shouse, 5, 94, (8, 13), s=(.95, 1.05)), scatter(t_('leafA', 5), 9, 95, (5, 14)), scatter(t_('pine', 5.5), 6, 96, (6, 14))], lambda: [scatter(lambda s: lamp(4.4), 3, 97, (.5, .8), s=(1, 1)), scatter(lambda s: PR['mailbox'][2](), 4, 98, (.5, 1), s=(1, 1)), scatter(lambda s: PR['fence'][2](), 7, 99, (2, 2), s=(1, 1)) if 0 else None, scatter(t_('leafA', 5), 4, 100, (2.5, 5)), scatter(lambda s: bush('leafA', .5, s), 9, 101, (1, 3)), scatter(lambda s: PR['flamingo'][2](), 2, 5, (1, 2), s=(1, 1))]),
}
def strip(name, layer, fn, w, h, elev, zc, q):
    reset(); bpy.context.scene.cycles.samples = 14; sun((62, 0, -52), 3.6, (1, .8, .58)); area((-60, -30, 60), (0, 0, 0), 5200, (.6, .7, 1), 60); fn(); hm = W_ * h / w; ortho_cam(elev, W_, (0, 0, zc + hm / 2 / math.cos(math.radians(elev))))
    im = paint(render(w, h, f's_{name}_{layer}'), 3 if layer != 'near' else 2, ink=0 if layer == 'far' else 1, sat=1.15); save(im, f'scene/{name}_{layer}.webp', q)

# ------------------------------------------------ basement
def basement():
    reset(); s = bpy.context.scene; s.cycles.samples = 90; s.cycles.max_bounces = 6; world((.05, .07, .14), .5)
    L, W = 11, 8; mat('carpet', '#5a4a2e', rust=.5, metal=0, rough=1, scale=9, rustc='#46381f'); mat('ceil', '#b7ad96', rust=.2, metal=0)
    box(0, 0, -.06, L, W, .1, MATS['carpet'], 0); [box(-L / 2 + .275 + i * .55, W / 2, 1.3, .53, .08, 2.6, 'panel', .06) for i in range(20)]; [box(-L / 2, -W / 2 + .275 + i * .55, 1.3, .08, .53, 2.6, 'panel', .06) for i in range(15)]; box(0, W / 2 - .06, .08, L, .05, .16, 'brown'); box(-L / 2 + .06, 0, .08, .05, W, .16, 'brown')
    # tv + console on back wall
    with at(-1.2, 3.4): box(0, 0, .3, 1.9, .6, .6, 'wood', .05); box(0, .0, 1.1, 1.4, .7, 1.0, 'brown', .08); box(-.12, -.36, 1.13, .95, .03, .74, 'eScreen', .1); [cyl((.52, -.36, 1.35 - i * .22), (.52, -.41, 1.35 - i * .22), .06, 'chrome') for i in range(3)]; [cyl((0, 0, 1.6), (x, 0, 2.15), .012, 'chrome') for x in (-.35, .4)]
    with at(-1.2, 2.55): box(0, 0, .06, .45, .3, .1, 'black'); box(0, 0, .12, .2, .1, .03, 'red'); torus(.45, -.1, .04, .12, .02, 'black')
    with at(-1.2, .9, rz=180): box(0, 0, .3, 2.5, .95, .36, 'plaid', .2); box(0, -.42, .65, 2.5, .28, .75, 'plaid', .3); [box(x, 0, .5, .28, .95, .62, 'plaid', .3) for x in (-1.25, 1.25)]; [box(x, .08, .52, 1.05, .75, .18, 'plaid', .35) for x in (-.56, .56)]; box(.5, -.2, .75, .4, .2, .35, 'yellow', .4, rx=-15)
    box(-1.2, 1.75, .22, 1.2, .55, .06, 'wood', .1); [cyl((-1.2 + x, 1.75 + y, 0), (-1.2 + x, 1.75 + y, .2), .03, 'wood') for x in (.5, -.5) for y in (.2, -.2)]; [cyl((-1.4 + i * .3, 1.8, .25), (-1.4 + i * .3, 1.8, .38), .045, 'red') for i in range(3)]
    with at(1.0, 3.45): box(0, 0, .5, .75, .7, 1.0, 'white', .08); box(.25, -.37, .6, .04, .04, .4, 'chrome'); box(-.1, -.36, .75, .22, .02, .14, 'yellow')
    # pool table
    with at(2.6, .2): box(0, 0, .72, 2.7, 1.5, .24, 'wood', .08); box(0, 0, .85, 2.4, 1.2, .03, 'teal', 0); [cyl((x, y, 0), (x, y, .62), .1, 'wood') for x in (1.1, -1.1) for y in (.55, -.55)]; [ball(.4 + (i % 4) * .13, (i % 3 - 1) * .14, .92, .055, ('red', 'yellow', 'blue', 'white', 'purple')[i % 5], seg=10) for i in range(9)]; cyl((-1.1, -.3, .95), (.3, .1, .93), .015, 'wood')
    # workbench left wall
    with at(-4.85, .3, rz=90): box(0, 0, .85, 2.4, .8, .09, 'wood', .1); [box(x, y, .42, .1, .1, .82, 'wood') for x in (1.1, -1.1) for y in (.3, -.3)]; box(0, .45, 1.6, 2.4, .04, 1.0, 'dark'); [cyl((-1 + i * .3, .42, 1.3), (-1 + i * .3, .42, 1.8), .025, ('red', 'chrome', 'yellow')[i % 3]) for i in range(7)]; box(.5, 0, 1.0, .5, .3, .2, 'red'); cyl((-.6, 0, .9), (-.6, 0, 1.1), .1, 'steel'); box(-.1, -.1, .93, .8, .12, .08, 'bone')
    with at(-4.75, 2.9): [box(x, 0, .5, .75, .75, 1.0, 'white', .06) for x in (0, .85)]; cyl((0, -.38, .5), (0, -.41, .5), .24, 'glass'); torus(0, -.4, .5, .25, .03, 'chrome', rx=90); box(.85, 0, 1.06, .5, .4, .12, 'plaid', .3); box(.4, .3, 1.5, 1.6, .3, .05, 'wood'); [box(i * .25, .3, 1.65, .16, .18, .26, ('orange', 'blue', 'white')[i % 3], .1) for i in range(5)]
    with at(-4.7, -2.7, rz=90): box(0, 0, .55, 1.5, .85, .9, 'yellow', .06); box(-.2, -.44, .55, .7, .03, .5, 'black'); [box(-.2, -.46, .4 + i * .1, .64, .02, .03, 'steel') for i in range(4)]; cyl((.5, .2, 1), (.5, .2, 2.5), .07, 'steel'); ball(.45, -.45, .75, .05, 'eGreen'); barrel_('red', 1.25, 0, .8)
    with at(3.9, 3.5): box(0, 0, .35, .4, .3, .65, 'cream', .15); [box(0, -.16, .2 + i * .07, .28, .02, .025, 'dark') for i in range(4)]; ball(.1, -.16, .57, .02, 'eGreen')
    # stairs right/back
    [box(4.9, 3.6 - i * .32, 2.3 - i * .24, 1.1, .34, .08, 'wood', .1) for i in range(10)]; box(4.33, 2.1, 1.25, .06, 3.2, .1, 'wood', .1, rx=37)
    # black & gold football decor
    for i in range(3): box(-3.6 + i * .5, W / 2 - .07, 1.9, .4, .02, .5, ('black', 'yellow', 'black')[i], 0)
    text('33', -3.1, W / 2 - .09, 1.9, .34, '#101010'); [prism([(2.0 + i * .42, 2.4), (2.38 + i * .42, 2.4), (2.19 + i * .42, 1.95)], W / 2 - .09, W / 2 - .07, ('yellow', 'black')[i % 2]) for i in range(7)]; ball(3.2, W / 2 - .25, 1.45, .15, 'brown', sc=(1.6, 1, 1)); box(3.2, W / 2 - .2, 1.27, .9, .3, .05, 'wood')
    [ball(-L / 2 + .3 + i * .5, W / 2 - .1, 2.5 - abs(S(i * 1.57)) * .12, .035, ('eAmber', 'eRed', 'eGreen')[i % 3], seg=6) for i in range(21)]
    torus(-1.2, 1.7, .01, 1.7, .5, 'red', seg=40) if 0 else box(-1.2, 1.6, .0, 3.6, 2.4, .03, 'red', .2); [box(-1.2, 1.6, .02, 3.6 - i * .5, 2.4 - i * .5, .012, ('yellow', 'red', 'black')[i % 3], .2) for i in range(1, 4)]
    crate(4.6, -1.0, .8); crate(4.7, -1.9, .65, 'olive'); ammo_box(4.4, -2.9); box(1.6, 3.6, .3, .8, .5, .6, 'cream', .1); [box(-3.0 + i * .36, 3.55, .06, .28, .5, .1, ('brown', 'white', 'red', 'blue')[i], .4) for i in range(4)]
    point((2.6, .2, 2.0), 120, (1, .68, .32), .3); point((-1.6, 1.3, 2.3), 130, (1, .7, .4), .4); point((-4.4, .4, 2.2), 70, (1, .75, .45), .3); point((-1.3, 2.4, 1.2), 14, (.2, .8, 1), .3); point((4.6, 2.6, 2.3), 50, (.6, .75, 1), .3); point((-4.2, -2.4, 1.6), 30, (1, .6, .25), .3)
    ortho_cam(38, 12.6, (.0, .3, .95), 33); im = render(1600, 1250, 'basement'); save(paint(im, 2, ink=1, con=1.08, lift=1.2), 'scene/basement.webp', 88)

def house_side():
    """Arrival cinematic: house front, driveway, Rybot out front."""
    reset(); bpy.context.scene.cycles.samples = 40; sun((58, 0, -48), 2.6, (1, .72, .45)); area((-30, -30, 30), (0, 0, 0), 2400, (.5, .6, 1), 30); house(); [point((x, -4.2, 2.2), 60, (1, .6, .25)) for x in (-.6, 2.4)]
    with at(-7.2, -1): tree('leafA', 6, 3)
    with at(7.4, 1): tree('pine', 7, 4)
    with at(8.8, -1): tree('leafA', 5, 7)
    with at(-4.6, -6): PR['mailbox'][2]()
    with at(6.2, -5): PR['flamingo'][2]()
    with at(6.9, -5.4, rz=30): PR['flamingo'][2]()
    ortho_cam(9, 19, (0, 0, 3.55)); save(paint(render(1400, 640, 'house_side'), 2), 'scene/house_side.webp', 88)

def ground_iso():
    """The whole lot in one isometric painting: lawn, street, driveway, walk. 34x34 tiles."""
    N = 34; reset(); bpy.context.scene.cycles.samples = 24; sun(); area((-60, -30, 60), (0, 0, 0), 9000, (.62, .74, 1), 60); G_ = N * T
    mat('lawn', '#4d5b2a', rust=.45, metal=0, rough=1, scale=.55, rustc='#66602a', dark=.6, bump=.5); mat('asphalt', '#3a3c42', rust=.3, metal=0, rough=.9, scale=1.2, rustc='#2a2b30'); mat('drive', '#8a877f', rust=.35, metal=0, rough=.95, scale=1, rustc='#6d6a63')
    with at(rz=45):
        box(0, 0, -.1, G_ * 1.02, G_ * 1.02, .2, MATS['lawn'], 0)
        def tb(x0, y0, x1, y1, z, m, b=0): box(((x0 + x1) / 2 - N / 2) * T, -((y0 + y1) / 2 - N / 2) * T, z, (x1 - x0) * T, (y1 - y0) * T, .06, m, b)
        tb(0, 25, N, 30, .0, MATS['asphalt']); tb(0, 24, N, 24.8, .02, 'concrete'); tb(0, 30.2, N, 31, .02, 'concrete'); [tb(i * 2 + .3, 27.4, i * 2 + 1.5, 27.6, .015, 'yellow') for i in range(17)]
        tb(20, 14, 23, 25, .015, MATS['drive']); tb(15.6, 15, 16.8, 24, .015, 'concrete'); [tb(20, 14 + i * 1.8, 23, 14.06 + i * 1.8, .02, 'dark') for i in range(1, 6)]
        rg = random.Random(4)
        for i in range(1500):
            x, y = rg.random() * N, rg.random() * N; k = 24.8 < y < 30.2
            if rg.random() < (.35 if k else .8): box((x - N / 2) * T, -(y - N / 2) * T, .05, .1 + rg.random() * .12, .08, .015, rg.choice(['leafA', 'red', 'orange', 'leafA']), 0, rz=rg.random() * 180)
        for i in range(1700):
            x, y = rg.random() * N, rg.random() * N
            if y > 24 and y < 31 or 15 < x < 17 and y > 14 or 20 < x < 23 and y > 13: continue
            cyl(((x - N / 2) * T, -(y - N / 2) * T, 0), ((x - N / 2) * T + rg.random() * .15, -(y - N / 2) * T, .16 + rg.random() * .16), .05, 'grass', .004, 4)
    ortho_cam(30, G_ * math.sqrt(2)); w = N * 96; im = render(w, w // 2, 'ground'); save(paint(im, 2, ink=0, con=1.06), 'scene/ground_iso.webp', 80)

# ------------------------------------------------ flat textures
def tnoise(n, sc, seed, oct=5):
    rg = np.random.default_rng(seed); out = np.zeros((n, n), np.float32); amp = 1; tot = 0
    for o in range(oct):
        k = max(2, int(n / sc * 2 ** o)); k = min(k, n); g = rg.random((k, k)).astype(np.float32); g = np.pad(g, 2, mode='wrap'); g = cv2.resize(g, None, fx=n / k, fy=n / k, interpolation=cv2.INTER_CUBIC); p = int(2 * n / k); out += g[p:p + n, p:p + n][:n, :n] * amp; tot += amp; amp *= .55
    return out / tot
def ground_tex(name, cols, seed, spots=0, scol=None, cracks=False, lines=None):
    n = 512; a, b, c_ = [np.array([int(h[i:i + 2], 16) for i in (5, 3, 1)], np.float32) for h in cols]; t1, t2 = tnoise(n, 170, seed), tnoise(n, 46, seed + 1); t = np.clip((t1 * .6 + t2 * .4 - .32) * 2.8, 0, 1)[..., None]; im = a * (1 - t) + b * t; m = np.clip((tnoise(n, 90, seed + 2) - .56) * 7, 0, 1)[..., None]; im = im * (1 - m) + c_ * m; rg = np.random.default_rng(seed)
    big = np.tile(im, (3, 3, 1)).copy()
    for i in range(spots):
        x, y = rg.integers(0, n, 2); r = rg.integers(1, 5); hx = str(rg.choice(scol)); col = [int(hx[k:k + 2], 16) for k in (5, 3, 1)]
        for dx in (0, n, 2 * n):
            for dy in (0, n, 2 * n): cv2.ellipse(big, (int(x + dx), int(y + dy)), (int(r + 1), int(max(1, r * .6))), int(rg.integers(0, 180)), 0, 360, col, -1, cv2.LINE_AA)
    if cracks:
        for i in range(5):
            x, y = rg.integers(0, n, 2).astype(float); ang = rg.random() * 6.3; P = [(x, y)]
            for k in range(26): ang += rg.normal(0, .5); x += C(ang) * 11; y += S(ang) * 11; P.append((x, y))
            for dx in (0, n, 2 * n):
                for dy in (0, n, 2 * n): cv2.polylines(big, [np.int32([(px + dx, py + dy) for px, py in P])], False, (24, 22, 24), 2, cv2.LINE_AA)
    im = kuwahara(big, 3)[n:2 * n, n:2 * n]; os.makedirs(f'{OUT}/ground', exist_ok=True); cv2.imwrite(f'{OUT}/ground/{name}.webp', np.clip(im, 0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 80])
def textures():
    ground_tex('desert', ('#8a6a45', '#a98657', '#6f5236'), 1, 260, ['#5c452e', '#c2a171', '#6d7038']); ground_tex('canyon', ('#8d4a2c', '#a9603a', '#6a3420'), 2, 220, ['#5a2b1a', '#c47c50']); ground_tex('mountain', ('#34452f', '#4c5c36', '#5d4d34'), 3, 420, ['#6d7a40', '#28351f', '#7a6644']); ground_tex('snow', ('#a9b9cb', '#cfdbe6', '#8296ad'), 4, 160, ['#e8eff5', '#7f90a5'])
    ground_tex('plains', ('#7d7038', '#988744', '#5f5c30'), 5, 520, ['#b19c52', '#575628', '#8f7a3a']); ground_tex('farmland', ('#5b4a2e', '#6d6a34', '#4a3a24'), 6, 420, ['#7f7d3c', '#3a2d1c', '#94883f']); ground_tex('industrial', ('#46484d', '#575a5e', '#36383d'), 7, 200, ['#6b6d70', '#8a4f28', '#2a2b2f'], True); ground_tex('south', ('#3c4a26', '#50602f', '#4b3d26'), 8, 460, ['#69793a', '#2c371c']); ground_tex('appalachia', ('#4d4a2a', '#63582f', '#6e3d1f'), 9, 520, ['#a8481d', '#c9731f', '#7f2f18', '#59612f']); ground_tex('suburb', ('#475427', '#59652f', '#4a4a28'), 10, 420, ['#a8481d', '#c9731f', '#38431f']); ground_tex('socal', ('#7a6a4e', '#8f7d5c', '#5e5a4c'), 11, 240, ['#a2906b', '#5b613a'], True)
    # UI: paper map, dash metal, wood panel
    n = 512; g = tnoise(n, 200, 20) * .6 + tnoise(n, 24, 21) * .4; im = np.array([150, 194, 222], np.float32) * (.78 + .36 * g[..., None]); st = np.clip((tnoise(n, 120, 23) - .58) * 6, 0, 1)[..., None]; im = im * (1 - st * .22); cv2.imwrite(f'{OUT}/ui_paper.webp', np.clip(im, 0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 70])
    g = cv2.GaussianBlur(np.random.default_rng(5).random((n, n)).astype(np.float32), (0, 0), 14, sigmaY=.6); g = (g - g.min()) / (g.max() - g.min()); im = np.array([46, 42, 40], np.float32) * (.7 + .6 * g[..., None]); r = np.clip((tnoise(n, 60, 31) - .63) * 7, 0, 1)[..., None]; im = im * (1 - r * .3) + np.array([22, 40, 70], np.float32) * r * .3; cv2.imwrite(f'{OUT}/ui_metal.webp', np.clip(kuwahara(im, 1), 0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 72])
    im = np.zeros((n, n, 3), np.float32); rg = np.random.default_rng(8)
    for i in range(4): x0 = i * 128; t = rg.random() * .3 + .8; gr = cv2.resize(rg.random((8, 40)).astype(np.float32), (128, n), interpolation=cv2.INTER_CUBIC); im[:, x0:x0 + 128] = np.array([22, 44, 88], np.float32) * t * (.65 + .6 * gr[..., None]); im[:, x0:x0 + 5] *= .25; im[:, x0 + 5:x0 + 8] *= 1.35
    cv2.imwrite(f'{OUT}/ui_wood.webp', np.clip(kuwahara(im, 2), 0, 255).astype(np.uint8), [cv2.IMWRITE_WEBP_QUALITY, 78])

if __name__ == '__main__':
    what = sys.argv[1:] or ['textures', 'structures', 'props', 'house', 'ground', 'basement', 'strips']; mp = f'{OUT}/places.json'
    if os.path.exists(mp): META.update(json.load(open(mp)))
    if 'textures' in what: textures(); print('textures', flush=True)
    if 'structures' in what:
        for k, (n, h, fn) in ST.items(): w = T * n * 1.414 + .7; hh = h * .866 + T * n * .707 + .5; META['st_' + k] = {**one('st_' + k, f'build/{k}.webp', w, hh, 50, 30, fn, foot=(T * n * .3535 + .2) / hh, rot=-45, r=1 if n == 1 else 2), 'tiles': n}; print(k, flush=True)
    if 'nh' in what:
        for i, (a, b) in enumerate((('cream', 'red'), ('blue', 'shingle'), ('brick', 'dark'))): META[f'ip_nhouse{i}'] = one(f'nh{i}', f'build/p_nhouse{i}.webp', 9.4, 7.6, 50, 30, lambda: nhouse(a, b), foot=.3, rot=45)
        META['ip_house'] = one('house', 'build/p_house.webp', 13.6, 11, 50, 30, house, foot=.32, rot=45, samples=40)
    if 'props' in what:
        for k, (w, h, fn) in PR.items(): META['pr_' + k] = one('pr_' + k, f'props/{k}.webp', w, h, 58, 58, fn, foot=.3 if h < 4 else .2)
        for k in ('pine0', 'pine1', 'autumn0', 'autumn1', 'bush0', 'bush1', 'lamp', 'mailbox', 'flamingo', 'fence', 'wreck_sedan'): w, h, fn = PR[k]; META['ip_' + k] = one('ip_' + k, f'build/p_{k}.webp', w * 1.2, h * 1.1, 50, 30, fn, foot=.14, rot=-45)
        for i, (a, b) in enumerate((('cream', 'red'), ('blue', 'shingle'), ('brick', 'dark'))): META[f'ip_nhouse{i}'] = one(f'nh{i}', f'build/p_nhouse{i}.webp', 9.4, 7.6, 50, 30, lambda: nhouse(a, b), foot=.3, rot=45)
        print('props', flush=True)
    if 'house' in what: META['ip_house'] = one('house', 'build/p_house.webp', 13.6, 11, 50, 30, house, foot=.32, rot=45, samples=40); house_side(); print('house', flush=True)
    if 'ground' in what: ground_iso(); print('ground', flush=True)
    if 'basement' in what: basement(); print('basement', flush=True)
    if 'strips' in what:
        for k, (f, m, n) in BIO.items():
            strip(k, 'far', f, 1536, 420, 6, 0, 80)
            if 'faronly' in what: continue
            strip(k, 'mid', m, 1792, 460, 8, 0, 82); strip(k, 'near', n, 2048, 420, 8, -.3, 84); print('strip', k, flush=True)
        reset(); sun((62, 0, -52), 2.4, (1, .6, .35)); area((-60, -30, 60), (0, 0, 0), 5200, (.5, .6, 1), 60)
        from machines import walker
        with at(rz=-25): walker(.1, 6, 4.6, 2.1, 'dark', legs=4, legr=.26, reach=2.4)
        ortho_cam(4, 13, (0, 0, 3.6)); save(paint(render(700, 430, 'strider'), 2), 'scene/strider.webp')
    json.dump(META, open(mp, 'w'))
