"""الدور الثالث (المرحلة الثانوية) - Blender 5.3 / bpy
المقاسات مستخرجة من فيديو المشي بالتصوير المساحي (SfM)، والمقياس من بلاطة الأرضية 60 سم.
الإحداثيات نفس إحداثيات المبنى في blender/build7.py: متر، X شرق، Y شمال. الأرضية Z0 = 11.56
  python floor3.py          يبني ويحفظ floor3.blend"""
import bpy, math, os, random
from mathutils import Vector as V
HERE = os.path.dirname(os.path.abspath(__file__)); TEX = HERE + '/tex/'; random.seed(3)
Z0 = .76 + 3 * 3.6
# من وحدات الفيديو إلى متر المبنى: الممر الرئيسي (m) وممر الفصول (c) لكل واحد مقياسه
KM, KC = 1.373, 1.278
mx = lambda x: x * KM + 20.35
my = lambda y: y * KM + 13.36
cy = lambda y: 10.522 + (y + 2.067) * KC
CE, CW = 10.21, 7.37                       # جدارا ممر الفصول
HP, HT = 2.50, 2.57                        # السقف: الإطار، والوسط المرتفع
CAP0, CAP1, BASE = 1.075, 1.19, .18        # الوزرة
TH = .25                                   # سماكة الجدار

bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
lin = lambda c: tuple((x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) for x in c)
M = {}
def mat(n, c=(.8, .8, .8), r=.5, me=0, img=None, em=0, alpha=1, tr=0, size=None, bump=0):
    m = bpy.data.materials.new('F3_' + n); m.use_nodes = True; nt = m.node_tree
    p = next(x for x in nt.nodes if x.type == 'BSDF_PRINCIPLED'); p.inputs['Base Color'].default_value = (*lin(c), 1)
    p.inputs['Roughness'].default_value = r; p.inputs['Metallic'].default_value = me; m.diffuse_color = (*lin(c), 1)
    if tr: p.inputs['Transmission Weight'].default_value = tr; p.inputs['IOR'].default_value = 1.05
    if alpha < 1: p.inputs['Alpha'].default_value = alpha
    if em: p.inputs['Emission Color'].default_value = (*lin(c), 1); p.inputs['Emission Strength'].default_value = em
    if img:
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(TEX + img, check_existing=True)
        nt.links.new(t.outputs[0], p.inputs['Base Color'])
        if em: nt.links.new(t.outputs[0], p.inputs['Emission Color'])
    M[n] = (m, size); return m
mat('floor', img='g_floor.jpg', r=.09, size=1.8); mat('gran', img='g_wall.jpg', r=.13, size=1.8)
mat('brown', img='g_brown.jpg', r=.09, size=1.8); mat('olive', img='g_olive.jpg', r=.09, size=1.8); mat('black', img='g_black.jpg', r=.07, size=1.8)
mat('wall', (.905, .90, .91), .62); mat('ceil', (.86, .865, .87), .75); mat('ceilp', (.90, .90, .90), .8)
mat('wood', img='wood.jpg', r=.38, size=.55); mat('woodd', (.17, .125, .105), .4)
mat('ddoor', (.175, .18, .195), .42); mat('dframe', (.13, .135, .145), .4); mat('gdoor', (.70, .71, .70), .38); mat('gframe', (.60, .61, .60), .4)
mat('steel', (.72, .72, .73), .2, 1); mat('steelb', (.74, .735, .72), .17, 1); mat('mirror', (.80, .80, .82), .06, 1); mat('alu', (.70, .71, .72), .35, .8)
mat('blk', (.04, .04, .045), .45); mat('red', (.72, .05, .07), .3); mat('white', (.90, .90, .90), .4); mat('plast', (.84, .84, .82), .4)
mat('film', (.31, .375, .46), .14); mat('filmg', (.36, .47, .48), .16); mat('frost', (.56, .64, .61), .25, alpha=.90); mat('glass', (.80, .88, .85), .02, alpha=.10)
mat('gedge', (.42, .60, .54), .1); mat('lamp', (1, .985, .97), .5, em=7); mat('vis', (.80, .80, .73), .12, em=.55); mat('viso', (.93, .74, .55), .15, em=.75); mat('visg', (.80, .82, .84), .1, em=.25)
mat('tilew', (.87, .88, .88), .12); mat('tileb', (.33, .35, .43), .14); mat('tilef', (.85, .82, .77), .2); mat('tilep', (.86, .80, .77), .25); mat('grout', (.62, .62, .62), .8)
mat('pink', (.92, .895, .925), .3); mat('chair', (.07, .07, .08), .6); mat('jug', (.86, .86, .76), .45); mat('bag', (.03, .03, .035), .28); mat('bin', (.36, .38, .41), .5)
mat('mop', (.55, .05, .13), .4); mat('wstick', (.66, .47, .30), .6); mat('pipe', (.45, .20, .13), .45); mat('desk', (.42, .12, .25), .4); mat('dtop', (.83, .80, .74), .4)
mat('board', (.62, .63, .64), .5); mat('grn', (.1, .9, .3), .4, em=3); mat('led', (.95, .10, .08), .4, em=3); mat('lcd', (.55, .55, .56), .4); mat('slot', (.12, .12, .125), .7)
PICW = {}
def pmat(k, em=0):
    if 'pic_' + k not in M: mat('pic_' + k, img=k + '.png', r=.32, em=em); im = M['pic_' + k][0].node_tree.nodes['Image Texture'].image if 'Image Texture' in M['pic_' + k][0].node_tree.nodes else None
    return 'pic_' + k

class Geo:
    def __init__(s, name): s.n = name; s.v = []; s.f = []; s.m = []; s.u = []; s.sm = []; s.names = []
    def mi(s, m):
        if m not in s.names: s.names.append(m)
        return s.names.index(m)
    def poly(s, m, pts, uv=None, smooth=False):
        b = len(s.v); pts = [V(p) for p in pts]; s.v += [tuple(p) for p in pts]; s.f.append(tuple(range(b, b + len(pts)))); s.m.append(s.mi(m)); s.sm.append(smooth)
        if uv is None:
            sz = M[m][1] or 1; n = (pts[1] - pts[0]).cross(pts[-1] - pts[0]); a = max(range(3), key=lambda i: abs(n[i]))
            uv = [((p.y if a == 0 else p.x) / sz, (p.y if a == 2 else p.z - Z0) / sz) for p in pts]
        s.u += uv
    def box(s, m, x0, x1, y0, y1, z0, z1, skip=''):
        x0, x1 = sorted((x0, x1)); y0, y1 = sorted((y0, y1)); z0, z1 = sorted((z0, z1)); P = lambda *i: [((x0, x1)[a], (y0, y1)[b], (z0, z1)[c]) for a, b, c in i]
        for k, i in (('b', ((0, 1, 0), (1, 1, 0), (1, 0, 0), (0, 0, 0))), ('t', ((0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1))), ('s', ((0, 0, 0), (1, 0, 0), (1, 0, 1), (0, 0, 1))),
                     ('n', ((1, 1, 0), (0, 1, 0), (0, 1, 1), (1, 1, 1))), ('w', ((0, 1, 0), (0, 0, 0), (0, 0, 1), (0, 1, 1))), ('e', ((1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)))):
            if k not in skip: s.poly(m, P(*i))
    def cyl(s, m, a, b, r, r2=None, n=20, caps=True):
        a, b = V(a), V(b); r2 = r if r2 is None else r2; d = (b - a).normalized(); t = V((1, 0, 0)) if abs(d.x) < .8 else V((0, 1, 0)); e = d.cross(t).normalized(); f = d.cross(e)
        R = lambda c, q, k: c + (e * math.cos(2 * math.pi * k / n) + f * math.sin(2 * math.pi * k / n)) * q
        for k in range(n): s.poly(m, [R(a, r, k), R(a, r, k + 1), R(b, r2, k + 1), R(b, r2, k)], smooth=True)
        if caps: s.poly(m, [R(a, r, k) for k in range(n)][::-1]); s.poly(m, [R(b, r2, k) for k in range(n)])
    def tube(s, m, P, r, n=8):
        for a, b in zip(P, P[1:]): s.cyl(m, a, b, r, n=n)
    def done(s):
        me = bpy.data.meshes.new(s.n); me.from_pydata(s.v, [], s.f); [me.materials.append(M[k][0]) for k in s.names]
        me.polygons.foreach_set('material_index', s.m); me.polygons.foreach_set('use_smooth', s.sm); uv = me.uv_layers.new(name='UV')
        uv.data.foreach_set('uv', [c for p in s.u for c in p]); o = bpy.data.objects.new(s.n, me); S.collection.objects.link(o); me.validate(); return o
W, D_, P_, C_, X_ = (Geo('F3_' + n) for n in ('Walls', 'Doors', 'Signs', 'Ceiling', 'Props')); FL_ = Geo('F3_Floor'); GL = Geo('F3_Glass')

class Fr:   # إطار جدار: u على طول الجدار، n للخارج باتجاه الممر، z من أرضية الدور
    def __init__(s, side, at): s.s = side; s.a = at; s.flip = side in 'SE'
    def p(s, u, n, z):
        z += Z0; return {'N': (u, s.a - n, z), 'S': (u, s.a + n, z), 'E': (s.a - n, u, z), 'W': (s.a + n, u, z)}[s.s]
    def box(s, g, m, u0, u1, n0, n1, z0, z1, skip=''):
        a, b = s.p(u0, n0, z0), s.p(u1, n1, z1); g.box(m, a[0], b[0], a[1], b[1], a[2], b[2], skip)
    def quad(s, g, m, u0, u1, n, z0, z1, uv=False):
        u0, u1 = sorted((u0, u1))
        if s.flip: u0, u1 = u1, u0
        g.poly(m, [s.p(u0, n, z0), s.p(u1, n, z0), s.p(u1, n, z1), s.p(u0, n, z1)], [(0, 0), (1, 0), (1, 1), (0, 1)] if uv else None)
    def pic(s, k, u0, u1, n, z0, z1, t=.012, back='white', em=0):
        s.box(P_, back, u0, u1, n - t, n - .001, z0, z1); s.quad(P_, pmat(k, em), u0, u1, n, z0, z1, True)
def wall(F, u0, u1, ops=(), top=None, w=True, wm='wall', ends=(0, 0), b0=0, b1=0):
    """جدار بفتحاته ووزرته. ops: (u0,u1,z0,z1)"""
    top = top or HT + .12; ops = sorted(ops); c = u0 + b0
    for a, b, z0, z1 in ops:
        if a > c: F.box(W, wm, c, a, -TH, 0, 0, top)
        if z0 > 0: F.box(W, wm, a, b, -TH, 0, 0, z0)
        F.box(W, wm, a, b, -TH, 0, z1, top); c = b
    if u1 - b1 > c: F.box(W, wm, c, u1 - b1, -TH, 0, 0, top)
    if not w: return
    c = u0; e0 = ends[0]
    for a, b in [(a, b) for a, b, z0, z1 in ops if z0 < CAP1] + [(u1, None)]:
        last = b is None; wains(F, c, a, e0, ends[1] if last else 1)
        if not last: c = b; e0 = 1
def wains(F, a, b, l=0, r=0):
    if b - a < .03: return
    t = .11 if b - a > .3 else .05; F.box(W, 'gran', a, b, 0, .018, BASE, CAP0, 'tb'); F.box(W, 'black', a, b, 0, .024, 0, BASE, 'b'); F.box(W, 'black', a - .004 * (not l), b + .004 * (not r), 0, .036, CAP0, CAP1)
    if l: F.box(W, 'black', a, a + t, 0, .024, BASE, CAP0)
    if r: F.box(W, 'black', b - t, b, 0, .024, BASE, CAP0)
def rrect(F, g, m, u0, u1, n, z0, z1, r, k=6):   # مستطيل بزوايا دائرية
    P = []
    for cu, cz, s in ((u1 - r, z0 + r, -90), (u1 - r, z1 - r, 0), (u0 + r, z1 - r, 90), (u0 + r, z0 + r, 180)):
        for i in range(k + 1): a = math.radians(s + 90 * i / k); P.append((cu + r * math.cos(a), cz + r * math.sin(a)))
    if F.flip: P = P[::-1]
    g.poly(m, [F.p(u, n, z) for u, z in P])
class Hin(Fr):   # إطار باب مفتوح يدور حول المفصلة
    def __init__(s, F, hu, hn, deg, sg): s.F = F; s.hu = hu; s.hn = hn; s.c = math.cos(math.radians(deg)); s.q = math.sin(math.radians(deg)); s.sg = sg; s.flip = F.flip; s.s = F.s
    def p(s, u, n, z): d = (u - s.hu); m = n - s.hn; return s.F.p(s.hu + d * s.c + m * s.q * s.sg, s.hn - abs(d) * s.q + m * s.c, z)
    def box(s, g, m, u0, u1, n0, n1, z0, z1, skip=''):
        q = [s.p(u, n, z) for z in (z0, z1) for u, n in ((u0, n0), (u1, n0), (u1, n1), (u0, n1))]
        for f in ((3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)): g.poly(m, [q[i] for i in f])
def lever(L, u, n, d):
    L.box(D_, 'steel', u - .022, u + .022, n, n + .008, .93, 1.14); a, b = L.p(u, n, 1.06), L.p(u, n + .05, 1.06); D_.cyl('steel', a, b, .011, n=10); D_.cyl('steel', b, L.p(u + d * .12, n + .05, 1.06), .010, n=10)
def knob(L, u, n):
    for z, r in ((1.07, .030), (.97, .022)): D_.cyl('steel', L.p(u, n, z), L.p(u, n + .012, z), r, n=16); D_.cyl('steel', L.p(u, n + .012, z), L.p(u, n + .055, z), r * .55, r * .95, n=16)
def door(F, u0, u1, top, style, hinge=0, deg=0, dep=.20, paper=None, vis='vis', kick=False):
    """باب مفرد: hinge=0 المفصلة عند u0. deg زاوية الفتح للداخل"""
    fr, lf = {'wood': ('wood', 'wood'), 'dark': ('dframe', 'ddoor'), 'grey': ('gframe', 'gdoor'), 'wc': ('dframe', 'ddoor')}[style]; t = .085
    for a, b in ((u0, u0 + t), (u1 - t, u1)): F.box(D_, fr, a, b, -TH, .022, 0, top)
    F.box(D_, fr, u0 + t, u1 - t, -TH, .022, top - t, top)
    if style in ('dark', 'wood'): F.box(W, 'white', u0 - .014, u0, 0, .02, 0, top); F.box(W, 'white', u1, u1 + .014, 0, .02, 0, top)
    a, b = u0 + t, u1 - t; hu = b if hinge else a; L = Hin(F, hu, -dep, deg, 1 if not hinge else -1) if deg else F; w = b - a; z1 = top - t - .005
    L.box(D_, lf, a + .004, b - .004, -dep - .04, -dep, .012, z1); n = -dep; fx = b - .075 if not hinge else a + .075
    (knob if style in ('dark', 'wood', 'wc') else lambda L, u, n: lever(L, u, n, -1 if not hinge else 1))(L, fx, n + .001)
    if style in ('dark', 'wood'):
        c = (a + b) / 2; rrect(L, D_, 'steel' if style == 'wood' else 'dframe', c - .135, c + .135, n + .003, 1.27, 1.88, .07); rrect(L, D_, vis, c - .118, c + .118, n + .006, 1.29, 1.86, .06)
        if vis == 'viso': [L.box(D_, 'wood' if style == 'wood' else 'desk', c - .115, c + .115, n + .0065, n + .008, z, z + .018) for z in (1.42, 1.58)]; L.box(D_, 'wood' if style == 'wood' else 'desk', c - .01, c + .01, n + .0065, n + .008, 1.44, 1.86)
        if deg: rrect(L, D_, vis, c - .118, c + .118, -dep - .043, 1.29, 1.86, .06)
        if paper: L.pic(paper, c - .175, c + .175, n + .006, .70, 1.19, .004)
    if kick: L.box(D_, 'steel', a + .03, b - .03, n, n + .004, .05, .19)
def door2(F, u0, u1, top, vis=False, note=False, hs=1):
    t = .07
    for a, b in ((u0, u0 + t), (u1 - t, u1)): F.box(D_, 'gframe', a, b, -TH, .015, 0, top)
    F.box(D_, 'gframe', u0 + t, u1 - t, -TH, .015, top - t, top); a, b = u0 + t, u1 - t; c = (a + b) / 2; n = -.045
    for l, r in ((a, c), (c, b)): F.box(D_, 'gdoor', l + .003, r - .003, n - .045, n, .01, top - t - .004)
    F.box(D_, 'gframe', c - .012, c + .012, n, n + .006, .01, top - t); lever(F, c + hs * .075, n, hs); F.box(D_, 'gdoor', a, b, -TH + .01, -TH + .03, 0, top)
    if vis:
        for u in ((a + c) / 2, (c + b) / 2): F.box(D_, 'white', u - .165, u + .165, n, n + .010, 1.10, 1.77); F.quad(D_, 'visg', u - .135, u + .135, n + .012, 1.13, 1.74)
    if note: F.pic('a4l', c + .01, c + .35, n + .012, 1.60, 1.86, .008)
def window(F, u0, u1, z0=1.25, z1=1.71, m='film'):
    d = -.17; F.box(D_, 'alu', u0, u1, d - .04, d + .03, z0, z0 + .035); F.box(D_, 'alu', u0, u1, d - .04, d + .03, z1 - .035, z1); w = (u1 - u0) / 3
    for i in range(4): u = min(max(u0 + i * w, u0 + .02), u1 - .02); F.box(D_, 'alu', u - .02, u + .02, d - .04, d + .028 - .012 * (i % 2), z0 + .035, z1 - .035)
    F.box(D_, 'alu', u0 + w + .05, u0 + w + .075, d - .02, d + .01, z0 + .035, z1 - .035); F.box(D_, m, u0 + .001, u1 - .001, d - .03, d, z0 + .001, z1 - .001)
def sign(F, k, u, z=1.80, w=.36, h=.075): F.box(P_, 'glass' if k == 's_blank' else 'lcd', u - w / 2, u + w / 2, .012, .017, z - h / 2, z + h / 2); F.quad(P_, pmat(k), u - w / 2 + .004, u + w / 2 - .004, .019, z - h / 2 + .004, z + h / 2 - .004, True); [P_.cyl('steel', F.p(u + s * (w / 2 - .018), 0, z), F.p(u + s * (w / 2 - .018), .026, z), .011, n=12) for s in (-1, 1)]
def paper(F, u, z=1.52): F.pic('a4', u - .125, u + .125, .012, z - .175, z + .175)
def socket(F, u, z=.52): F.box(P_, 'white', u - .043, u + .043, .018, .028, z - .043, z + .043)
def callpt(F, u, z=1.27): F.box(P_, 'red', u - .05, u + .05, 0, .045, z - .05, z + .05); F.quad(P_, pmat('call'), u - .05, u + .05, .0465, z - .05, z + .05, True)
def strobe(F, u, z): F.box(P_, 'red', u - .05, u + .05, 0, .05, z - .055, z + .055); P_.cyl('blk', F.p(u, .05, z), F.p(u, .062, z), .03, n=16)
def exting(F, u, z=1.21):
    a = lambda dz, du=0, n=.10: F.p(u + du, n, z + dz); X_.cyl('blk', a(0), a(.03), .078); X_.cyl('red', a(.03), a(.40), .076); X_.cyl('red', a(.40), a(.46), .076, .03); X_.cyl('steel', a(.46), a(.50), .022); X_.box('red', *[c for p in zip(F.p(u - .02, .06, 0), F.p(u + .02, .2, 0)) for c in p][:4], Z0 + z + .50, Z0 + z + .53)
    F.quad(X_, 'white', u - .045, u + .045, .179, z + .14, z + .30); h = 1 if F.s in 'E' else -1
    X_.tube('blk', [a(.48), a(.52, h * .06), a(.50, h * .12), a(.40, h * .15), a(.25, h * .155), a(.12, h * .15)], .011); X_.cyl('blk', a(.12, h * .15), a(.02, h * .145), .012, .020, n=10)
def basket(x, y, r=.15, h=.36):   # سلة مثقبة بكيس أسود
    X_.cyl('white', (x, y, Z0 + .005), (x, y, Z0 + h), r * .78, r, n=28, caps=False); X_.cyl('white', (x, y, Z0 + .004), (x, y, Z0 + .01), r * .78); X_.cyl('bag', (x, y, Z0 + h - .05), (x, y, Z0 + h + .025), r * 1.03, r * 1.10, n=24, caps=False); X_.cyl('bag', (x, y, Z0 + h - .10), (x, y, Z0 + h + .025), r * .9, r * 1.10, n=24, caps=False); X_.cyl('bag', (x, y, Z0 + h - .13), (x, y, Z0 + h - .10), r * .955, r * .965)
    rr = random.Random(5)
    for j in range(8):
        for i in range(16):
            a = 2 * math.pi * (i + .5 * (j % 2)) / 17; z = .04 + j * (h - .09) / 8; q = r * (.78 + .22 * z / h) + .0015; w = .085 + rr.random() * .05; hh = .013 + rr.random() * .008; P = []; tw = (rr.random() - .5) * .9
            for k in range(8): t = math.pi / 4 * k; b = a + w * 1.1 * math.cos(t) * (1 + .25 * math.sin(3 * t + j)); P.append((x + q * math.cos(b), y + q * math.sin(b), Z0 + z + hh * (math.sin(t) + tw * math.cos(t))))
            X_.poly('blk', P)
def rollup(k, x, y, w=.85, h=1.98, lean=.16, yaw=0, back=1):   # رول أب أمام جدار الجنوب
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); q = lambda u, v, z: (x + u * c - v * s, y + u * s + v * c, Z0 + z)
    def bx(m, u0, u1, v0, v1, z0, z1):
        p = [q(u, v, z) for z in (z0, z1) for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1))]
        for f in ((3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)): X_.poly(m, [p[i] for i in f])
    bx('alu', -w / 2 - .01, w / 2 + .01, -.05, .05, 0, .075); l = -lean
    X_.poly(pmat(k), [q(w / 2, 0, .075), q(-w / 2, 0, .075), q(-w / 2, l, h), q(w / 2, l, h)], [(0, 0), (1, 0), (1, 1), (0, 1)]); X_.poly('white', [q(-w / 2, -.004, .075), q(w / 2, -.004, .075), q(w / 2, l - .004, h), q(-w / 2, l - .004, h)])
    X_.cyl('alu', q(-w / 2, l, h), q(w / 2, l, h), .012, n=8); X_.cyl('alu', q(0, -.02, .05), q(0, l - .02, h), .008, n=6)
def boards(F, u0, u1, L, mid, R_, z0=1.25, z1=2.32):   # لوحة إعلانات بثلاث صور وترويسة. L يسار الناظر
    a, b = (u0, u1) if not F.flip else (u1, u0); at = lambda t: a + (b - a) * t
    F.box(P_, 'board', u0, u1, 0, .03, z0, z1)
    for s, e, k, y0, y1 in ((.03, .31, L, .05, .95), (.375, .60, mid, .05, .665), (.655, .945, R_, .05, .95)):
        p, q = sorted((at(s), at(e))); lo, hi = z0 + (z1 - z0) * y0, z0 + (z1 - z0) * y1; F.box(P_, 'white', p - .022, q + .022, .03, .045, lo - .022, hi + .022); F.quad(P_, pmat(k), p, q, .0465, lo, hi, True); F.box(P_, 'glass', p - .03, q + .03, .045, .10, lo - .035, lo - .025)
    p, q = sorted((at(.36), at(.625))); F.pic('hdr', p, q, .05, z0 + (z1 - z0) * .775, z0 + (z1 - z0) * .965, .02)

# ================= الأرضية =================
def flr(m, x0, x1, y0, y1, z=0):
    ox, oy = 9.05, 9.50; FL_.poly(m, [(x0, y0, Z0 + z), (x1, y0, Z0 + z), (x1, y1, Z0 + z), (x0, y1, Z0 + z)], [((x - ox) / 1.8, (y - oy) / 1.8) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))])
NW, NS = my(-2.067), my(-2.307); NE = my(-1.920); SW, SM, SE = my(-5.455), my(-5.41), my(-5.712); XE = mx(10.672)
XC = mx(-7.385); XJ = mx(-2.94); XR0, XR1 = mx(.08), mx(2.42); YR = my(-.90); XS = mx(5.45); CN = cy(21.35)
flr('floor', CW - .3, XE + .3, SE - .3, NE + .3); flr('floor', CW - .3, CE + .3, NE + .3, CN + .1); flr('floor', XR0 - .3, XR1 + .2, NE + .3, YR + .3)
# المثلثات: (x, y, الركن القائم 0 أعلى يسار 1 أعلى يمين 2 أسفل يمين 3 أسفل يسار, اللون, ممر الفصول؟) من مسقط الفيديو
TRI = [(-8.85,-2.64,2,'b',0),(-8.04,-3.0,0,'k',0),(-7.1,-2.61,2,'o',0),(-6.21,-3.04,2,'b',0),(-5.37,-2.56,0,'k',0),(-5.33,-3.92,2,'o',0),(-4.42,-4.8,2,'b',0),(-4.45,-3.04,2,'o',0),(-3.63,-2.56,0,'b',0),(-3.62,-3.88,0,'k',0),(-2.74,-4.74,0,'o',0),(-2.68,-3.04,2,'b',0),(-1.87,-5.16,2,'b',0),(-1.87,-2.56,0,'o',0),(-1.83,-3.91,2,'b',0),(-.97,-4.77,2,'k',0),(-1.0,-3.04,2,'k',0),(-3.55,-5.16,2,'o',0),(.36,-2.59,2,'o',0),(.7,-4.72,0,'o',0),(1.14,-3.4,0,'b',0),(1.63,-4.11,2,'o',0),(2.07,-3.26,2,'o',0),(2.5,-4.72,2,'b',0),(2.95,-2.41,2,'b',0),(3.34,-2.98,0,'o',0),(4.18,-4.7,0,'o',0),(4.2,-2.34,0,'b',0),(4.23,-5.16,2,'b',0),(4.23,-3.87,2,'b',0),(5.55,-3.04,2,'o',0),(5.51,-4.7,2,'b',0),(6.3,-5.1,0,'k',0),(6.35,-2.55,0,'b',0),(6.36,-3.85,0,'o',0),(7.2,-4.67,0,'b',0),(7.26,-3.04,2,'k',0),(8.1,-5.12,2,'o',0),(8.1,-3.87,2,'b',0),(8.95,-4.72,2,'o',0),(9.78,-3.86,0,'o',0),(9.77,-5.05,0,'b',0),(9.9,-2.42,2,'b',0),(.95,-1.42,0,'o',0),
 (-9.04,18.93,0,'b',1),(-9.02,17.98,0,'b',1),(-9.02,15.61,0,'k',1),(-9.02,14.68,0,'o',1),(-9.0,12.13,0,'b',1),(-9.0,12.82,0,'o',1),(-8.98,4.85,0,'b',1),(-8.98,7.68,0,'o',1),(-8.97,19.8,2,'o',1),(-8.97,6.96,0,'k',1),(-8.95,13.65,2,'b',1),(-8.92,5.73,2,'o',1),(-8.93,16.92,2,'b',1),(-8.96,-.79,0,'k',1),(-8.92,3.34,2,'b',1),(-8.92,.05,2,'b',1),(-9.0,1.5,0,'b',1),(-8.08,20.09,0,'k',1),(-8.08,17.95,0,'o',1),(-8.07,13.52,0,'b',1),(-8.06,8.4,0,'b',1),(-8.02,19.08,2,'b',1),(-8.02,17.17,2,'b',1),(-8.02,16.03,2,'o',1),(-8.01,10.43,2,'k',1),(-8.0,14.84,2,'b',1),(-8.0,2.19,2,'k',1),(-7.98,6.9,2,'b',1),(-8.0,1.0,2,'b',1),(-8.45,9.55,2,'o',1),(-8.5,11.35,0,'o',1),(-9.0,21.0,0,'k',1),(-7.98,-.72,2,'b',1)]
TR = {'b': 'brown', 'o': 'olive', 'k': 'black'}
for x, y, k, c, cl in TRI:
    X, Y = (CE + (x + 7.385) * KC, cy(y)) if cl else (mx(x), my(y)); h = .3; Q = [(X - h, Y + h), (X + h, Y + h), (X + h, Y - h), (X - h, Y - h)]; q = [Q[k], Q[k - 1], Q[(k + 1) % 4]]
    FL_.poly(TR[c], [(*p, Z0 + .0012) for p in ([q[0], q[1], q[2]] if ((q[1][0] - q[0][0]) * (q[2][1] - q[0][1]) - (q[1][1] - q[0][1]) * (q[2][0] - q[0][0])) > 0 else [q[0], q[2], q[1]])])

# ================= الجدران =================
FN1, FNS, FN2 = Fr('N', NW), Fr('N', NS), Fr('N', NE); FS1, FS2, FS3 = Fr('S', SW), Fr('S', SM), Fr('S', SE); FEE = Fr('E', XE); FCE, FCW = Fr('E', CE), Fr('W', CW); FCN = Fr('N', CN); FR_ = Fr('N', YR)
# شمال الممر الرئيسي، غرب الدرج
wall(FN1, XC, XJ + .1); boards(FN1, mx(-5.984), mx(-4.18), 'p_nasna', 'p_huna', 'p_mawh', 1.285, 2.36)
u = mx(-3.64); X_.cyl('blk', FN1.p(u, .018, .45), FN1.p(u, .10, .45), .125, .10, n=28); X_.cyl('lcd', FN1.p(u, .10, .45), FN1.p(u, .103, .45), .05)
SD0, SD1 = mx(-1.15), mx(-.12)
wall(FNS, XJ, XR0, [(SD0, SD1, 0, 2.16)]); Fj = Fr('E', XJ); wains(Fj, NS, NW)
callpt(FNS, mx(-1.68), 1.29); [FNS.box(P_, 'white', mx(-1.68) + .16 + .11 * i, mx(-1.68) + .25 + .11 * i, 0, .012, 1.23, 1.32) for i in range(2)]; strobe(FNS, mx(-1.45), 2.28)
FNS.pic('exit', mx(-1.1) + .25, mx(-1.1) + .60, .03, 2.22, 2.39, .03, 'blk', .2)
# باب الدرج مفتوح للداخل
for a, b in ((SD0, SD0 + .07), (SD1 - .07, SD1)): FNS.box(D_, 'white', a, b, -TH, .02, 0, 2.16)
FNS.box(D_, 'white', SD0 + .07, SD1 - .07, -TH, .02, 2.09, 2.16); L = Hin(FNS, SD1 - .07, -TH, 95, -1); L.box(D_, 'gdoor', SD0 + .07, SD1 - .07, -TH - .045, -TH, .012, 2.08); L.box(D_, 'alu', SD0 + .15, SD1 - .15, -TH - .10, -TH - .045, .95, 1.02)
# ركن المصعد
Fw = Fr('W', XR0); wall(Fw, NS, YR, b0=TH); Fe = Fr('E', XR1); wall(Fe, NE, YR, b0=TH); wall(FR_, XR0, XR1, wm='gran', w=False)
LX0, LX1 = mx(.344), mx(1.256); FR_.box(W, 'black', XR0, XR1, 0, .02, 0, .15); FR_.box(W, 'black', XR0, XR1, 0, .03, CAP0, CAP1)
for a, b in ((LX0, LX0 + .17), (LX1 - .17, LX1)): FR_.box(W, 'black', a, b, 0, .07, 0, 2.27)
FR_.box(W, 'black', LX0 + .17, LX1 - .17, 0, .07, 2.11, 2.27); a, b = LX0 + .17, LX1 - .17; c = (a + b) / 2
FR_.box(D_, 'steelb', a, a + .05, 0, .05, .02, 2.11); FR_.box(D_, 'steelb', b - .05, b, 0, .05, .02, 2.11); FR_.box(D_, 'mirror', a + .05, c - .003, .002, .012, .02, 2.11); FR_.box(D_, 'mirror', c + .003, b - .05, .002, .012, .02, 2.11); FR_.box(D_, 'steelb', a, b, 0, .07, 0, .02); FR_.box(P_, 'blk', c - .12, c + .12, .07, .09, 2.29, 2.38)
FR_.box(W, 'black', mx(1.69), mx(1.69) + .11, 0, .025, .15, CAP0); u = mx(1.385); FR_.box(P_, 'plast', u - .045, u + .045, .03, .05, 1.06, 1.34); FR_.box(P_, 'led', u - .02, u + .02, .05, .052, 1.19, 1.235); FR_.pic('lift', LX1 + .01, LX1 + .32, .015, 2.17, 2.29)
door(FR_, mx(1.80), XR1 - .03, 2.18, 'grey', 1, 0, -.03)
# دعامة، ركن برادة الماء، ثم غرف الموجه
NX0, NX1 = mx(3.05), mx(3.77); wd = [(mx(6.085), mx(6.925), 2.23), (mx(7.22), mx(8.06), 2.23)]
wall(FN2, XR1, XE, [(NX0, NX1, 0, 2.16)] + [(a, b, 0, t) for a, b, t in wd], ends=(1, 0)); [FN2.box(W, 'wall', a, b, -.001, .02, 0, 2.16) for a, b in ((NX0 - .03, NX0), (NX1, NX1 + .03))]
door(FN2, *wd[0], 'wood', 0, 0, .19, vis='visg'); door(FN2, *wd[1], 'wood', 0, 32, .19, vis='visg'); exting(FN2, mx(4.02), 1.20); sign(FN2, 's_coun', mx(5.88)); sign(FN2, 's_blank', mx(8.26))
# النهاية الشرقية
wall(FEE, SE, NE, [(my(-2.735), my(-2.0), 0, 2.18), (my(-5.34), my(-3.92), 0, 2.12)], ends=(0, 0)); door(FEE, my(-2.735), my(-2.0), 2.18, 'wc', 1, 0, .18, kick=True)
door2(FEE, my(-5.34), my(-3.92), 2.12, True, hs=1); sign(FEE, 's_wc', my(-2.94)); FEE.pic('wcr', my(-3.03), my(-2.85), .012, 1.37, 1.69)
CX = mx(9.65); cy0, cy1 = my(-3.48), my(-3.27); W.box('wall', CX, CX + .38, cy0, cy1, Z0, Z0 + HT + .1)
for m, e, z0, z1 in (('gran', .012, BASE, CAP0), ('black', .018, 0, BASE), ('black', .034, CAP0, CAP1)): W.box(m, CX - e, CX + .38 + e, cy0 - e, cy1 + e, Z0 + z0, Z0 + z1)
# الجنوب
wo = (mx(5.62), mx(6.31)); wall(FS3, XS, XE, [(*wo, 0, 2.2)]); door(FS3, *wo, 2.2, 'wood', 0, 0, .16, 'w_b', 'viso'); sign(FS3, 's_blank', mx(6.50)); boards(FS3, mx(7.59), mx(9.336), 'p_azizi', 'p_nasna', 'p_yawm', 1.21, 2.29)
[FS3.box(P_, 'blk', mx(7.38) + s * .06 - .045, mx(7.38) + s * .06 + .045, 0, .03, 2.32, 2.38) for s in (-1, 1)]
wains(Fr('W', XS), SE, SM)
DA, DB = (mx(-1.664), mx(-.264)), (mx(-4.39), mx(-2.96)); wall(FS2, mx(-5.0), XS, [(*DA, 0, 2.16), (*DB, 0, 2.16)]); door2(FS2, *DA, 2.16, note=True, hs=-1); door2(FS2, *DB, 2.16, note=True, hs=-1)
boards(FS2, mx(1.70), mx(3.42), 'p_nasna', 'p_huna', 'p_tabda', 1.24, 2.31); sign(FS2, 's_cls', mx(0)); FS2.pic('qr', mx(.0) - .10, mx(.0) + .10, .008, 1.44, 1.67); FS2.box(P_, 'blk', mx(-.13) - .05, mx(-.13) + .05, 0, .04, 2.37, 2.44); sign(FS2, 's_cls', mx(-4.66))
wall(FS1, CW, mx(-5.0)); boards(FS1, mx(-7.74), mx(-5.98), 'p_offer', 'p_plain', 'p_plain', 1.29, 2.33)
rollup('r_vol', mx(.43), my(-5.17), .95, 2.08, .07, -6); rollup('r_rob', mx(-2.27), my(-5.24), .85, 2.06, .08, 3); rollup('r_body', mx(2.62), my(-5.16), .82, yaw=-3); rollup('r_purp', mx(3.30), my(-5.22), .82, yaw=-3, h=1.92); rollup('r_chem', mx(-5.10), my(-5.17), .80, yaw=10)
# النهاية الغربية: دورة المياه، دولاب الحريق، وفصول الغرب
WY = my(-3.616), my(-2.872); Wd = [(-1.70, -.89), (3.784, 4.664), (9.36, 10.264), (14.94, 15.81), (20.42, 21.28)]; Ww = [(-.44, 1.83), (5.136, 7.42), (10.72, 12.98), (16.27, 18.52)]
wall(FCW, SW, CN, [(*WY, 0, 2.2)] + [(cy(a), cy(b), 0, 2.2) for a, b in Wd] + [(cy(a), cy(b), 1.25, 1.71) for a, b in Ww])
CB = (WY[1] + .005, cy(-1.72)); F = Fr('W', CW + .22); F.box(W, 'wall', *CB, -.22, 0, 0, HT + .1); HY = my(-2.744), my(-1.936)
F.box(W, 'gran', *CB, 0, .018, BASE, .95); F.box(W, 'black', *CB, 0, .024, 0, BASE); F.box(W, 'black', HY[0] - .10, HY[1] + .10, 0, .036, .93, 1.032); [F.box(W, 'black', a, b, 0, .036, z0, CAP1) for a, b, z0 in ((CB[0], HY[0] - .10, CAP0), (HY[0] - .10, HY[0], 1.032), (HY[1], HY[1] + .10, 1.032), (HY[1] + .10, CB[1], CAP0))]; F.box(W, 'gran', CB[0], HY[0] - .1, 0, .018, .95, CAP0); F.box(W, 'gran', HY[1] + .1, CB[1], 0, .018, .95, CAP0)
F.box(D_, 'slot', HY[0] + .02, HY[1] - .02, 0, .05, 1.05, 1.86); [F.box(D_, 'steel', a, b, 0, .062, c, d) for a, b, c, d in ((HY[0], HY[0] + .035, 1.034, 1.88), (HY[1] - .035, HY[1], 1.034, 1.88), (HY[0] + .035, HY[1] - .035, 1.034, 1.065), (HY[0] + .035, HY[1] - .035, 1.85, 1.88))]; [F.box(D_, 'steelb', a, b, .05, .058, 1.07, 1.84) for a, b in ((HY[0] + .042, HY[0] + .305), (HY[0] + .325, HY[1] - .042))]; [X_.cyl('blk', F.p(HY[0] + v, .058, 1.48), F.p(HY[0] + v, .066, 1.48), .028) for v in (.24, .40)]; F.box(P_, 'red', HY[0] + .60, HY[0] + .78, .058, .0585, 1.60, 1.615)
basket(CW + .52, my(-2.23), .195, .46)
for a, b in ((WY[0], WY[0] + .085), (WY[1] - .085, WY[1])): FCW.box(D_, 'dframe', a, b, -TH, .022, 0, 2.2)
FCW.box(D_, 'dframe', WY[0] + .085, WY[1] - .085, -TH, .022, 2.115, 2.2)
for i, (a, b) in enumerate(Wd): door(FCW, cy(a), cy(b), 2.2, 'dark', 0 if i != 3 else 1, 60 if i == 3 else 0, .21, 'w_a' if i < 1 else 'w_b', 'viso' if i in (0,) else 'vis')
for a, b in Ww: window(FCW, cy(a), cy(b), m='film' if a < 14 else 'filmg')
for a in (-.665, 4.93, 10.49, 16.05, 20.02): sign(FCW, 's_cls', cy(a), 1.79, .34); paper(FCW, cy(a))
for a in (2.42, 8.97, 19.28): socket(FCW, cy(a))
# شرق ممر الفصول
Ed = [(-1.86, -.985), (3.76, 4.64), (9.38, 10.28), (14.98, 15.88), (20.42, 21.28)]; Ew = [(-.544, 1.76), (5.10, 7.36), (10.73, 13.01), (16.33, 18.65)]
wall(FCE, NW, CN, [(cy(a), cy(b), 0, 2.2) for a, b in Ed] + [(cy(a), cy(b), 1.25, 1.71) for a, b in Ew], b0=TH)
for i, (a, b) in enumerate(Ed): door(FCE, cy(a), cy(b), 2.2, 'dark', 0, 9 if i == 4 else 0, .21, 'w_b' if i == 3 else 'w_a' if i < 4 else None, 'viso' if i == 3 else 'vis')
for a, b in Ew: window(FCE, cy(a), cy(b))
for a in (-.775, 4.86, 10.49, 16.09, 20.15): sign(FCE, 's_cls', cy(a), 1.79, .34); paper(FCE, cy(a))
exting(FCE, cy(14.80), 1.20); basket(CE - .26, cy(14.72), .195, .46)
# نهاية ممر الفصول: مخرج الطوارئ
cx = lambda x: CE + (x + 7.385) * KC; EX = cx(-9.665), cx(-8.825); wall(FCN, CW, CE, [(*EX, 0, 2.2)], w=False); FCN.box(W, 'black', EX[1], CE, 0, .024, 0, BASE); FCN.box(W, 'black', CW, EX[0], 0, .024, 0, BASE)
for a, b in ((EX[0], EX[0] + .10), (EX[1] - .08, EX[1])): FCN.box(D_, 'gframe', a, b, -TH, .03, 0, 2.2)
FCN.box(D_, 'gframe', EX[0] + .10, EX[1] - .08, -TH, .03, 2.12, 2.2); FCN.pic('exit', cx(-9.39), cx(-9.10), .04, 2.255, 2.44, .04, 'blk', .2); strobe(FCN, cx(-8.59), 2.25); callpt(FCN, cx(-8.59), 1.28)
L = Hin(FCN, EX[0] + .10, -TH, 84, 1); L.box(D_, 'gdoor', EX[0] + .10, EX[1] - .08, -TH - .045, -TH, .012, 2.10); L.box(D_, 'red', EX[0] + .2, EX[1] - .2, -TH - .10, -TH - .06, .98, 1.03)

# ================= السقف =================
def tray(x0, x1, y0, y1, ox0, ox1, oy0, oy1):
    for a in ((ox0, ox1, oy0, y0), (ox0, ox1, y1, oy1), (ox0, x0, y0, y1), (x1, ox1, y0, y1)):
        if a[1] > a[0] and a[3] > a[2]: C_.box('ceilp', *a, Z0 + HP, Z0 + HT + .15)
    C_.box('ceil', x0, x1, y0, y1, Z0 + HT, Z0 + HT + .15)
tray(mx(-8.96), mx(9.50), my(-4.95), my(-2.33), CW - .3, XE + .3, SE - .3, NW); C_.box('ceilp', XC - .3, XE + .3, NW, YR + .3, Z0 + HP, Z0 + HT + .15)
tray(cx(-9.21), cx(-7.84), cy(-1.6), cy(20.9), CW - .3, CE + .3, NW, CN + .1)
LI = []
def lamp(x, y):
    z = Z0 + HT; C_.box('white', x - .31, x + .31, y - .31, y + .31, z - .012, z + .01); C_.poly('lamp', [(x - .285, y + .285, z - .014), (x + .285, y + .285, z - .014), (x + .285, y - .285, z - .014), (x - .285, y - .285, z - .014)]); LI.append((x, y, z - .03))
def diff(x, y):
    z = Z0 + HT; C_.box('white', x - .29, x + .29, y - .29, y + .29, z - .014, z + .01); C_.box('slot', x - .24, x + .24, y - .24, y + .24, z - .016, z - .0135)
    for i in range(9): v = -.22 + i * .055; C_.poly('white', [(x - .24, y + v, z - .017), (x + .24, y + v, z - .017), (x + .24, y + v - .012, z - .030), (x - .24, y + v - .012, z - .030)]); C_.poly('white', [(x - .24, y + v - .012, z - .0301), (x + .24, y + v - .012, z - .0301), (x + .24, y + v, z - .0171), (x - .24, y + v, z - .0171)])
def sprk(x, y): z = Z0 + HT; C_.cyl('steel', (x, y, z), (x, y, z - .012), .035, n=14); C_.cyl('steel', (x, y, z - .012), (x, y, z - .06), .010, n=8); C_.cyl('steel', (x, y, z - .06), (x, y, z - .064), .020, n=10)
def smoke(x, y): z = Z0 + HT; C_.cyl('white', (x, y, z), (x, y, z - .045), .055, .042, n=20)
def dome(x, y): z = Z0 + HT; C_.cyl('white', (x, y, z), (x, y, z - .03), .06); C_.cyl('blk', (x, y, z - .03), (x, y, z - .075), .045, .025)
for x in (-6.41, -4.52, -2.84, -1.13, .55, 2.65, 4.44, 6.15, 8.35): lamp(mx(x), my(-2.96))
for x in (-8.09, -6.36, -4.57, -2.84, -1.27, .43, 2.2, 4.37, 6.17, 8.35): lamp(mx(x), my(-4.69))
for x, y in ((-5.53, -2.96), (-3.25, -2.96), (-.65, -2.96), (3.14, -2.53), (5.31, -2.96), (8.78, -2.96), (-5.55, -4.6), (-3.24, -4.6), (-.87, -4.6), (1.29, -4.6), (3.07, -4.6), (5.24, -4.6), (8.78, -4.69)): diff(mx(x), my(y))
for x, y in ((-5.2, -3.8), (-1.3, -3.8), (.7, -3.8), (2.6, -3.8), (3.5, -3.85), (7.4, -3.4), (-2.9, -2.45), (9.1, -4.8)): (smoke if x in (-5.2, 2.6) else sprk)(mx(x), my(y))
dome(mx(6.7), my(-3.86)); dome(mx(-9.25), my(-2.97))
LCX = cx(-8.51)
for y in (-.52, 3.17, 5.09, 6.49, 8.81, 11.68, 13.07, 14.96, 16.83, 18.71): lamp(LCX, cy(y))
for y in (-1.10, .33, 2.67, 7.83, 12.40, 14.30, 16.20, 19.35): diff(LCX, cy(y))
for i, y in enumerate((1.8, 4.6, 7.3, 10.05, 12.0, 14.0, 17.8, 20.7)): (smoke if i in (0, 4) else sprk)(LCX, cy(y))

# ================= المكتب الزجاجي =================
gx, gy = mx(-5.77), my(-3.66); H = HP; fz = 1.07; gy1 = my(-4.66)
def gpan(x0, x1, y0, y1, f=True, top=H):
    if f: GL.box('frost', x0, x1, y0, y1, Z0 + .01, Z0 + fz); GL.box('glass', x0, x1, y0, y1, Z0 + fz, Z0 + top)
    else: GL.box('glass', x0, x1, y0, y1, Z0 + .01, Z0 + top)
xs = [CW + .02, mx(-9.1), mx(-8.45), mx(-7.4), gx - .05]
for a, b in zip(xs, xs[1:]): gpan(a + .004, b - .004, gy - .006, gy + .006); X_.box('steel', b - .008, b + .008, gy - .012, gy + .012, Z0, Z0 + H) if b == mx(-7.4) else None
gpan(gx - .006, gx + .006, gy1, gy - .05); X_.box('steel', gx - .035, gx + .035, gy - .035, gy + .035, Z0, Z0 + H); X_.box('steel', gx - .012, gx + .012, gy1 - .03, gy1, Z0, Z0 + H); X_.box('steel', CW, gx, gy - .02, gy + .02, Z0 + H - .04, Z0 + H); X_.box('steel', gx - .02, gx + .02, SM, gy, Z0 + H - .04, Z0 + H); X_.box('steel', CW, gx, gy - .015, gy + .015, Z0, Z0 + .02)
gpan(gx - 1.55, gx - .72, my(-5.27), my(-5.262)); gpan(gx - .006, gx + .006, SM + .02, my(-5.29))
for s in (-1, 1): X_.cyl('steel', (mx(-8.62), gy + s * .05, Z0 + .95), (mx(-8.62), gy + s * .05, Z0 + 1.45), .012, n=10); X_.cyl('steel', (mx(-8.32), gy + s * .05, Z0 + .95), (mx(-8.32), gy + s * .05, Z0 + 1.45), .012, n=10)
X_.box('white', mx(-8.95), mx(-8.72), gy + .007, gy + .012, Z0 + 1.33, Z0 + 1.62); X_.box('plast', mx(-9.0), mx(-8.66), gy + .007, gy + .014, Z0 + 1.72, Z0 + 1.80)
dx = gx - 1.05; X_.box('dtop', dx - .75, dx, my(-4.72), my(-3.85), Z0 + .71, Z0 + .75); X_.box('woodd', dx - .72, dx - .03, my(-4.70), my(-4.66), Z0, Z0 + .71); X_.box('woodd', dx - .72, dx - .03, my(-3.90), my(-3.86), Z0, Z0 + .71); X_.box('blk', dx - .35, dx - .31, my(-4.45), my(-4.05), Z0 + .86, Z0 + 1.14); X_.box('blk', dx - .36, dx - .30, my(-4.28), my(-4.22), Z0 + .75, Z0 + .88); X_.box('white', dx - .60, dx - .39, my(-4.40), my(-4.10), Z0 + .752, Z0 + .757)
def ochair(x, y, yaw=0, s=1):   # كرسي مكتب أسود
    c_, s_ = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); q = lambda a, b, z: (x + a * c_ - b * s_, y + a * s_ + b * c_, Z0 + z)
    for k in range(5): a = 2 * math.pi * k / 5; e = q(.28 * math.cos(a), .28 * math.sin(a), .07); X_.cyl('steel', q(0, 0, .13), e, .022, .014, n=8); X_.cyl('blk', V(e) + V((-.018, 0, -.04)), V(e) + V((.018, 0, -.04)), .028, n=12)
    X_.cyl('blk', q(0, 0, .10), q(0, 0, .42), .028, n=12)
    def cush(P0, P1, w, t, m):   # وسادة مدورة
        P0, P1 = V(P0), V(P1); d = (P1 - P0); n = d.cross(V(q(1, 0, 0)) - V(q(0, 0, 0))).normalized(); r = (V(q(1, 0, 0)) - V(q(0, 0, 0))); K = 5; R_ = []
        for i in range(K + 1): f = i / K; g = w / 2 * (.86 + .14 * math.sin(math.pi * f)); c = P0 + d * f; R_.append([c - r * g - n * t / 2, c + r * g - n * t / 2, c + r * g + n * t / 2, c - r * g + n * t / 2])
        for A, B in zip(R_, R_[1:]): [X_.poly(m, [A[j], A[(j + 1) % 4], B[(j + 1) % 4], B[j]], smooth=False) for j in range(4)]
        X_.poly(m, R_[0][::-1]); X_.poly(m, R_[-1])
    cush(q(0, -.24, .46), q(0, .24, .46), .48, .08, 'chair'); cush(q(0, .24, .56), q(0, .32, .98), .44, .045, 'chair'); X_.cyl('blk', q(0, .20, .42), q(0, .29, .66), .018, n=8)
    for a in (-1, 1): X_.tube('blk', [q(a * .25, .10, .44), q(a * .29, .12, .56), q(a * .29, .10, .66), q(a * .29, -.14, .67)], .017)
ochair(gx - .55, my(-4.85), -70); ochair(dx - 1.15, my(-4.3), 90)

# ================= ركن برادة الماء =================
nx0, nx1, ny1 = NX0 - .16, NX1 + .15, my(-.25); FL_.poly('tilef', [(nx0, NE + .10, Z0 + .004), (nx1, NE + .10, Z0 + .004), (nx1, ny1, Z0 + .004), (nx0, ny1, Z0 + .004)])
def tiled(F, a, b, H=2.44):
    F.box(W, 'grout', a, b, -.10, -.004, 0, H); z = 0
    for hh, m, w in ((.30, 'tilew', .20), (.30, 'tilew', .20), (.30, 'tilew', .20), (.155, 'tileb', .20), (.155, 'tileb', .20), (.30, 'tilew', .20), (.30, 'tilew', .20), (.30, 'tilew', .20), (.33, 'tilew', .20)):
        n = max(1, round((b - a) / w)); s = (b - a) / n
        for i in range(n): F.box(W, m, a + i * s + .0012, a + (i + 1) * s - .0012, -.004, 0, z + .0012, z + hh - .0012)
        z += hh
Fa, Fb, Fc = Fr('W', nx0), Fr('E', nx1), Fr('N', ny1); tiled(Fa, NE + TH, ny1); tiled(Fb, NE + TH, ny1); tiled(Fc, nx0, nx1); C_.box('ceil', nx0, nx1, NE + TH, ny1, Z0 + 2.40, Z0 + 2.5)
for i in range(1, 4): FL_.box('grout', nx0, nx1, NE + .6 * i - .0015, NE + .6 * i + .0015, Z0 + .0042, Z0 + .0046)
FL_.box('grout', nx0 + .6, nx0 + .603, NE, ny1, Z0 + .0042, Z0 + .0046); [C_.box('grout', nx0, nx1, NE + .6 * i, NE + .6 * i + .004, Z0 + 2.399, Z0 + 2.401) for i in (1, 2)]
wx = mx(3.33) ; wy = ny1 - .02; X_.box('steelb', wx - .28, wx + .28, wy - .50, wy, Z0 + .03, Z0 + .62); X_.box('steelb', wx - .28, wx + .28, wy - .10, wy, Z0 + .62, Z0 + 1.20); [X_.box('steelb', a, b, wy - .42, wy, Z0 + .62, Z0 + 1.20) for a, b in ((wx - .28, wx - .25), (wx + .25, wx + .28))]; X_.box('steelb', wx - .28, wx + .28, wy - .44, wy, Z0 + 1.20, Z0 + 1.25); X_.box('mirror', wx - .25, wx + .25, wy - .106, wy - .10, Z0 + .66, Z0 + 1.20); X_.box('mirror', wx - .26, wx + .26, wy - .52, wy - .11, Z0 + .60, Z0 + .635)
for s in (-.13, 0, .13): X_.cyl('blk', (wx + s, wy - .11, Z0 + .92), (wx + s, wy - .17, Z0 + .92), .016, n=10); X_.cyl('steel', (wx + s, wy - .165, Z0 + .92), (wx + s, wy - .175, Z0 + .84), .009, n=8)
X_.box('white', wx - .27, wx + .27, wy - .20, wy, Z0 + 1.28, Z0 + 1.82); X_.poly(pmat('hamd'), [(wx - .07, wy - .202, Z0 + 1.755), (wx + .07, wy - .202, Z0 + 1.755), (wx + .07, wy - .202, Z0 + 1.79), (wx - .07, wy - .202, Z0 + 1.79)], [(0, 0), (1, 0), (1, 1), (0, 1)]); [X_.cyl('blk', (wx - .23, wy - .20, Z0 + z), (wx - .23, wy - .21, Z0 + z), .014, n=12) for z in (1.47, 1.53)]
for i in (0, 1): X_.box('white', wx - .52 + .09 * i, wx - .44 + .09 * i, wy - .012, wy, Z0 + 1.18, Z0 + 1.26); X_.box('blk', wx - .50 + .09 * i, wx - .46 + .09 * i, wy - .05, wy - .012, Z0 + 1.20, Z0 + 1.24); X_.tube('blk', [(wx - .48 + .09 * i, wy - .04, Z0 + 1.2), (wx - .46 + .07 * i, wy - .04, Z0 + 1.0), (wx - .36 + .02 * i, wy - .05, Z0 + .7), (wx - .30, wy - .05, Z0 + .55)], .006, 6)
X_.cyl('jug', (wx - .42, wy - .16, Z0 + .01), (wx - .42, wy - .16, Z0 + .27), .085, n=20); X_.cyl('jug', (wx - .42, wy - .16, Z0 + .27), (wx - .42, wy - .16, Z0 + .33), .085, .03, n=20); ochair(nx0 + .02, NE + .92, 205)
bx_, by_ = nx1 - .20, NE + .62; P = [(-.15, -.19), (.15, -.19), (.15, .19), (-.15, .19)]
for i in range(4): a, b = P[i], P[(i + 1) % 4]; X_.poly('bin', [(bx_ + a[0] * .78, by_ + a[1] * .78, Z0 + .01), (bx_ + b[0] * .78, by_ + b[1] * .78, Z0 + .01), (bx_ + b[0], by_ + b[1], Z0 + .58), (bx_ + a[0], by_ + a[1], Z0 + .58)]); X_.poly('bag', [(bx_ + a[0] * 1.04, by_ + a[1] * 1.04, Z0 + .52 + .02 * (i % 2)), (bx_ + b[0] * 1.04, by_ + b[1] * 1.04, Z0 + .50 + .03 * (i % 2)), (bx_ + b[0] * 1.06, by_ + b[1] * 1.06, Z0 + .61), (bx_ + a[0] * 1.06, by_ + a[1] * 1.06, Z0 + .61)])
X_.poly('bag', [(bx_ + a * .95, by_ + b * .95, Z0 + .42) for a, b in P])
for (a, b, m) in (((nx1 - .10, NE + .36, .02), (nx1 - .03, NE + .42, 1.45), 'mop'), ((nx1 - .22, NE + .34, .02), (nx1 - .02, NE + .62, 1.38), 'mop'), ((nx1 - .08, NE + .98, .02), (nx1 - .03, NE + 1.05, 1.42), 'wstick')): X_.cyl(m, (a[0], a[1], Z0 + a[2]), (b[0], b[1], Z0 + b[2]), .012, n=10)
X_.box('filmg', nx1 - .30, nx1 - .06, NE + .27, NE + .37, Z0 + .005, Z0 + .10)

# ================= ما يظهر خلف الأبواب المفتوحة =================
def shell(x0, x1, y0, y1, wm='wall', fm='tilef', h=2.7, skip='', em=None):   # غرفة من الداخل فقط
    z0, z1 = Z0 + .003, Z0 + h; FL_.poly(fm, [(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)]); C_.poly('ceil', [(x0, y1, z1), (x1, y1, z1), (x1, y0, z1), (x0, y0, z1)])
    for k, a, b in (('s', (x1, y0), (x0, y0)), ('n', (x0, y1), (x1, y1)), ('w', (x0, y0), (x0, y1)), ('e', (x1, y1), (x1, y0))):
        if k not in skip: W.poly(wm, [(*a, z0), (*b, z0), (*b, z1), (*a, z1)])
RL = []
o = CW - TH; shell(o - 3.0, o, WY[0] - 1.4, WY[1] + 1.2, 'pink', 'tilep', skip='e'); RL.append((o - 1.3, WY[0] + .4, 30, (1, .95, .98)))
xn = o - 3.0
for y in (WY[0] + .50, WY[0] + 1.20, WY[0] + 1.90): X_.cyl('white', (xn + .16, y, Z0), (xn + .16, y, Z0 + .70), .07, .085); X_.cyl('white', (xn + .24, y, Z0 + .70), (xn + .24, y, Z0 + .84), .11, .25); X_.cyl('pink', (xn + .24, y, Z0 + .835), (xn + .24, y, Z0 + .842), .20); X_.tube('steel', [(xn + .05, y, Z0 + .84), (xn + .05, y, Z0 + .97), (xn + .18, y, Z0 + .97)], .012)
W.box('tileb', xn, o, WY[1] + 1.19, WY[1] + 1.199, Z0 + .95, Z0 + 1.25); W.box('tileb', xn + .001, xn + .006, WY[0] - 1.4, WY[1] + 1.2, Z0 + .95, Z0 + 1.25); X_.box('tilew', o - 1.5, o - .10, WY[0] + .02, WY[0] + .12, Z0, Z0 + 1.18); [FL_.box('grout', o - 2.6, o, WY[0] - 1.4 + .3 * i, WY[0] - 1.398 + .3 * i, Z0 + .0032, Z0 + .0036) for i in range(12)]; [FL_.box('grout', o - .3 * i - .002, o - .3 * i, WY[0] - 1.4, WY[1] + 1.2, Z0 + .0032, Z0 + .0036) for i in range(1, 9)]
c0, c1 = cy(10.4), cy(15.95); shell(o - 6.2, o, c0, c1, skip='e'); RL.append((o - 2.5, (c0 + c1) / 2, 90, (1, .97, .9)))
for i in range(4):
    for j in range(4): x, y = o - 1.2 - i * 1.25, c1 - .9 - j * 1.35; X_.box('dtop', x - .22, x + .22, y - .33, y + .33, Z0 + .72, Z0 + .75); X_.box('desk', x - .20, x + .20, y - .31, y + .31, Z0 + .58, Z0 + .72); [X_.cyl('blk', (x + a * .19, y + b * .29, Z0), (x + a * .19, y + b * .29, Z0 + .6), .013, n=8) for a in (-1, 1) for b in (-1, 1)]; X_.box('desk', x - .62, x - .24, y - .19, y + .19, Z0 + .43, Z0 + .46); X_.box('desk', x - .64, x - .61, y - .19, y + .19, Z0 + .46, Z0 + .82)
r0, r1 = wd[1][0] - .3, wd[1][1] + 1.6; shell(r0, r1, NE + TH, NE + TH + 3.4, skip='s'); RL.append(((r0 + r1) / 2, NE + 2, 60, (1, .98, .93))); X_.box('woodd', r1 - 1.9, r1 - .4, NE + 2.2, NE + 2.9, Z0, Z0 + .75)
e0, e1 = cy(20.3), cy(22.3); shell(CE + TH, CE + TH + 5, cy(16.6), e1, skip='w'); RL.append((CE + 2.2, cy(19.5), 70, (1, .93, .82)))

# ================= درج الثانوي =================
def stairs(x0, x1, y0, yA, yB, y1, up_right=True, n=11):
    """درج من شوطين. البسطة عند y0..yA بمستوى الدور، والوسطى yB..y1"""
    c = (x0 + x1) / 2; g = .07; rh = 3.6 / (2 * n); td = (yB - yA) / (n - 1); FL_.poly('floor', [(x0, y0, Z0), (x1, y0, Z0), (x1, yA, Z0), (x0, yA, Z0)]); W.box('gran', x0, x1, y0, yA, Z0 - .25, Z0 - .002)
    for lo, sg in ((x0 if up_right else c + g, -1), (c + g if up_right else x0, 1)):
        hi = c - g if lo == x0 else x1
        for k in range(1, n):
            z = Z0 + sg * k * rh; ya = yA + (k - 1) * td; W.box('gran', lo, hi, ya, ya + td, z - rh - .14, z); W.box('black', lo, hi, ya - .004 if sg > 0 else ya + td - .03, ya + .03 if sg > 0 else ya + td + .004, z - .012, z + .002)
        z = Z0 + sg * n * rh; W.box('gran', x0, x1, yB, y1, z - .22, z)
        # الدرابزين
        e = c + (g + .05) * (1 if (lo != x0) else -1); A, B = V((e, yA - .02, Z0 + (0 if sg < 0 else rh * .5))), V((e, yB, Z0 + sg * (n - .5) * rh)); X_.cyl('steel', A + V((0, 0, .92)), B + V((0, 0, .92)), .027, n=14)
        for h in (.17, .30, .43, .56, .69): X_.cyl('steel', A + V((0, 0, h)), B + V((0, 0, h)), .010, n=8)
        for f in (0, .33, .66, 1): p = A.lerp(B, f); X_.cyl('steel', p, p + V((0, 0, .92)), .021, n=12); X_.cyl('steel', p, p + V((0, 0, .02)), .042, n=14)
    X_.cyl('steel', (c - g - .05, yA - .02, Z0 + .92), (c + g + .05, yA - .02, Z0 + .92), .027, n=12)
    zz0, zz1 = Z0 - 2.4, Z0 + 4.2
    for k, a, b in (('s', (x1, y0), (x0, y0)), ('n', (x0, y1), (x1, y1)), ('w', (x0, y0), (x0, y1)), ('e', (x1, y1), (x1, y0))):
        if k != 's': W.poly('wall', [(*a, zz0), (*b, zz0), (*b, zz1), (*a, zz1)])
    W.poly('wall', [(x1, y0, Z0 + HT), (x0, y0, Z0 + HT), (x0, y0, zz1), (x1, y0, zz1)]); C_.poly('ceil', [(x0, y1, zz1), (x1, y1, zz1), (x1, y0, zz1), (x0, y0, zz1)]); C_.poly('ceil', [(x0, yA, Z0 + 3.2), (x1, yA, Z0 + 3.2), (x1, y0, Z0 + 3.2), (x0, y0, Z0 + 3.2)])
    # وزرة الدرج المائلة
    for F, lo in ((Fr('W', x0), x0), (Fr('E', x1), c)):
        sg = -1 if (lo == x0) == up_right else 1; F.box(W, 'gran', y0, yA, 0, .015, .12, 1.05); F.box(W, 'black', y0, yA, 0, .025, 1.05, 1.17); F.box(W, 'black', y0, yA, 0, .022, 0, .12); dz = sg * n * rh
        for z0_, z1_, m, t in ((.02, 1.05, 'gran', .014), (1.05, 1.17, 'black', .025), (0, .14, 'black', .022)): q = [F.p(yA, t, z0_), F.p(yB, t, z0_ + dz), F.p(yB, t, z1_ + dz), F.p(yA, t, z1_)]; W.poly(m, q if F.s == 'W' else q[::-1])
        F.box(W, 'gran', yB, y1, 0, .015, dz + .12, dz + 1.05); F.box(W, 'black', yB, y1, 0, .025, dz + 1.05, dz + 1.17)
stairs(17.40, 20.26, NS + TH, 11.55, 14.30, 15.30); RL.append((18.3, 11.3, 11, (1, .97, .95))); FI = Fr('S', NS + TH)   # وجه الجدار من جهة الدرج
C_.cyl('lamp', (18.6, 10.95, Z0 + 3.19), (18.6, 10.95, Z0 + 3.2), .09)
u = SD0 - .35; FI.box(P_, 'white', u - .23, u + .23, .012, .02, 1.89, 2.03); FI.quad(P_, pmat('s_level'), u - .23, u + .23, .021, 1.89, 2.03, True); [P_.cyl('steel', FI.p(u + s * .205, 0, 1.96), FI.p(u + s * .205, .03, 1.96), .009, n=12) for s in (-1, 1)]
FI.box(P_, 'plast', SD0 + .26, SD0 + .58, 0, .07, 2.27, 2.35); FI.box(P_, 'grn', SD0 + .41, SD0 + .43, .07, .071, 2.275, 2.28); P_.cyl('blk', FI.p(SD0 + .40, .04, 2.35), FI.p(SD0 + .40, .04, 2.40), .025, n=12); FI.box(P_, 'white', SD0 - .17, SD0 - .09, 0, .012, 1.27, 1.35); FI.box(P_, 'plast', SD0 - .42, SD0 - .30, 0, .05, 1.21, 1.38); FI.quad(P_, pmat('phone'), SD0 - .42, SD0 - .30, .0505, 1.21, 1.38, True); FI.box(W, 'gran', 17.4, SD0 - .02, 0, .015, .12, 1.05); FI.box(W, 'black', 17.4, SD0 - .02, 0, .025, 1.05, 1.17); FI.box(W, 'black', 17.4, SD0 - .02, 0, .022, 0, .12)
# درج الطوارئ في آخر ممر الفصول
y0 = CN + TH; stairs(CW - .1, CE - .1, y0, y0 + 1.35, y0 + 3.4, y0 + 4.3, up_right=True); px_, py_ = CW + .22, y0 + 2.3; X_.cyl('pipe', (px_, py_, Z0 - 2), (px_, py_, Z0 + 1.55), .04, n=16); X_.cyl('pipe', (px_, py_, Z0 + .55), (px_, py_, Z0 + .66), .058, n=16); X_.cyl('pipe', (px_, py_, Z0 + .60), (px_ + .14, py_ - .05, Z0 + .60), .025, n=12); RL.append((CW + 1.2, y0 + .7, 38, (1, .95, .98))); area_low = (CW + .75, y0 + 2.6, Z0 + 1.45)

for g in (W, D_, P_, C_, X_, FL_, GL): g.done()
# ================= الإضاءة والكاميرات =================
def area(n, x, y, z, e, sz, col=(1, .985, .97)): l = bpy.data.lights.new(n, 'AREA'); l.energy = e; l.size = sz; l.color = col; o = bpy.data.objects.new(n, l); o.location = (x, y, z); S.collection.objects.link(o); o.visible_glossy = False; o.visible_camera = False
for i, (x, y, z) in enumerate(LI): area('F3_L%02d' % i, x, y, z, 20 if y < NW else 26, .57)
for i, (x, y, e, c) in enumerate(RL): area('F3_R%02d' % i, x, y, Z0 + 2.45, e, .8, c)
area('F3_esc', *area_low, 14, .5, (1, .95, .98)); S.world = bpy.data.worlds.new('F3'); S.world.color = (.05, .05, .05); bg = S.world.node_tree.nodes.get('Background') if S.world.node_tree else None
if bg: bg.inputs[0].default_value = (.8, .85, 1, 1); bg.inputs[1].default_value = .35
def cam(n, loc, tgt, lens=17.9): c = bpy.data.cameras.new(n); o = bpy.data.objects.new(n, c); S.collection.objects.link(o); o.location = V(loc) + V((0, 0, Z0)); c.lens = lens; c.clip_start = .03; o.rotation_euler = (V(tgt) - V(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
S.camera = cam('F3_main', (24.2, 9.0, 1.55), (12, 8.4, 1.15)); cam('F3_east', (22.5, 8.4, 1.55), (34, 8.2, 1.2)); cam('F3_class', (8.8, 11.6, 1.55), (8.8, 30, 1.2))
S.render.engine = 'CYCLES'; S.cycles.device = 'CPU'; S.cycles.samples = 64; S.cycles.use_denoising = True; S.cycles.max_bounces = 7; S.cycles.diffuse_bounces = 4; S.cycles.glossy_bounces = 4; S.cycles.transparent_max_bounces = 12; S.cycles.sample_clamp_indirect = 5
S.view_settings.view_transform = 'Standard'; S.render.resolution_x, S.render.resolution_y = 1280, 720
if __name__ == '__main__':
    for i in bpy.data.images:
        if i.source == 'FILE': i.filepath = '//tex/' + os.path.basename(i.filepath)
    bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=HERE + '/floor3.blend', compress=True); bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=HERE + '/floor3.blend', compress=True); print('F3 polys', sum(len(m.polygons) for m in bpy.data.meshes), 'lights', len(LI))
