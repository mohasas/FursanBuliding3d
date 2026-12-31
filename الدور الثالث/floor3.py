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
HP, HT = 2.43, 2.49                        # السقف: الإطار، والوسط المرتفع (من التقاطع بين 4 صور)
CAP0, CAP1, BASE = 1.075, 1.19, .18        # الوزرة
TH = .25                                   # سماكة الجدار

bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
lin = lambda c: tuple((x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4) for x in c)
M = {}
def mat(n, c=(.8, .8, .8), r=.5, me=0, img=None, em=0, alpha=1, tr=0, size=None, var=None):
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
    if var:   # تفاوت طبيعي في اللمعة: (مقياس البقع، أقل خشونة، أعلى خشونة، بروز)
        tc = nt.nodes.new('ShaderNodeTexCoord'); no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = var[0]; no.inputs['Detail'].default_value = 5; nt.links.new(tc.outputs['Object'], no.inputs['Vector'])
        mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = .32; mr.inputs['From Max'].default_value = .68; mr.inputs['To Min'].default_value = var[1]; mr.inputs['To Max'].default_value = var[2]
        nt.links.new(no.outputs[0], mr.inputs['Value']); nt.links.new(mr.outputs[0], p.inputs['Roughness'])
        if var[3]: n2 = nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = var[4]; nt.links.new(tc.outputs['Object'], n2.inputs['Vector']); bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = var[3]; bp.inputs['Distance'].default_value = .002; nt.links.new(n2.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], p.inputs['Normal'])
    M[n] = (m, size); return m
mat('floor', img='g_floor.jpg', r=.07, size=1.8, var=(1.6, .02, .06, 0)); mat('gran', img='g_wall.jpg', r=.13, size=1.8, var=(3, .09, .20, 0))
mat('brown', img='g_brown.jpg', r=.09, size=1.8); mat('olive', img='g_olive.jpg', r=.09, size=1.8); mat('black', img='g_black.jpg', r=.20, size=1.8, var=(5, .10, .26, 0))
mat('wall', (.905, .905, .895), .40, var=(2.2, .30, .46, .10, 9)); mat('ceil', (.93, .935, .935), .6, em=.12); mat('ceilp', (.94, .94, .94), .55, em=.10, var=(2, .45, .65, .08, 7))
mat('wood', img='wood.jpg', r=.38, size=.55); mat('woodd', (.17, .125, .105), .4)
mat('ddoor', (.178, .185, .20), .36, var=(7, .26, .48, .12, 160)); mat('dframe', (.168, .175, .19), .36, var=(6, .26, .46, .08, 160)); mat('gdoor', (.70, .71, .70), .38); mat('gframe', (.60, .61, .60), .4)
mat('fjnt', (.36, .36, .37), .5); mat('steel', (.80, .80, .81), .26, 1); mat('steelb', (.74, .735, .72), .17, 1); mat('mirror', (.80, .80, .82), .06, 1); mat('alu', (.80, .805, .81), .28, .8)
mat('blk', (.04, .04, .045), .45); mat('red', (.66, .10, .11), .28); mat('white', (.90, .90, .90), .4); mat('plast', (.84, .84, .82), .4)
mat('film', (.46, .55, .76), .025, 1, alpha=.60); mat('filmg', (.50, .60, .70), .03, 1, alpha=.58); mat('frost', (.80, .835, .81), .22, em=.06, alpha=.86); mat('glass', (.80, .88, .85), .02, alpha=.10)
mat('gedge', (.42, .60, .54), .1); mat('lamp', (1, .985, .97), .5, em=7); mat('vis', (.80, .82, .81), .06, em=.5); mat('vg', (.92, .92, .92), .015, 1, alpha=.10); mat('scr', (.62, .63, .64), .7); mat('seam', (.135, .135, .14), .3); mat('rub', (.03, .03, .035), .5); mat('groove', (.70, .705, .71), .8); mat('edge', (.42, .425, .43), .8); mat('plas', (.86, .86, .85), .9); mat('chrome', (.80, .80, .81), .08, 1); mat('acr', (.93, .95, .95), .03, alpha=.35); mat('stk', (.62, .66, .67), .5); mat('viso', (.93, .74, .55), .15, em=.75); mat('visg', (.80, .82, .84), .1, em=.25)
mat('tilew', (.87, .88, .88), .12); mat('tileb', (.33, .35, .43), .14); mat('tilef', (.85, .82, .77), .2); mat('tilep', (.86, .80, .77), .25); mat('grout', (.62, .62, .62), .8)
mat('pink', (.92, .895, .925), .3); mat('chair', (.07, .07, .08), .6); mat('jug', (.86, .86, .76), .45); mat('bag', (.03, .03, .035), .28); mat('bin', (.36, .38, .41), .5)
mat('mop', (.55, .05, .13), .4); mat('wstick', (.66, .47, .30), .6); mat('pipe', (.45, .20, .13), .45); mat('desk', (.42, .12, .25), .4); mat('dtop', (.83, .80, .74), .4)
mat('board', (.62, .63, .64), .5); mat('grn', (.1, .9, .3), .4, em=3); mat('grn2', (.05, .45, .28), .4); mat('led', (.95, .10, .08), .4, em=3); mat('lcd', (.55, .55, .56), .4); mat('slot', (.12, .12, .125), .7)
# داخل الفصول: الألوان من صور الداخل
mat('rceil', (.80, .81, .805), .7, var=(2, .6, .8, .10, 60)); mat('rgrv', (.48, .485, .485), .8); mat('rwall', (.765, .785, .79), .45, var=(2.4, .36, .52, .08, 10)); mat('rfront', (.635, .665, .74), .45, var=(2.4, .36, .52, .08, 10)); mat('rband', (.555, .555, .53), .42); mat('rtile', (.80, .785, .755), .20, var=(1.5, .13, .25, 0)); mat('rjnt', (.40, .39, .38), .8); mat('rskirt', (.70, .70, .69), .35)
mat('sbz', (.055, .057, .06), .3); mat('sbk', (.022, .024, .026), .10); mat('sbs', (.86, .88, .87), .12, em=.35); mat('dskt', (.90, .905, .90), .28); mat('dske', (.035, .035, .038), .5); mat('dskl', (.60, .615, .635), .34, .35); mat('dskk', (.05, .055, .065), .38); mat('wire', (.10, .10, .11), .4)
mat('chp', (.34, .10, .33), .34, var=(30, .28, .42, .10, 260)); mat('chr', (.45, .042, .055), .32, var=(30, .26, .40, .10, 260)); mat('cho', (.84, .40, .10), .30, var=(30, .24, .38, .10, 260)); mat('labw', (.885, .875, .84), .42, var=(2.4, .34, .5, .06, 10)); mat('labp', (.90, .905, .905), .32); mat('labb', (.62, .54, .44), .8, em=.10); mat('tapm', (.62, .63, .65), .28, .7); mat('sky', (.93, .94, .96), .5, em=.95); mat('stl', (.80, .09, .11), .30)
p = next(x for x in M['cho'][0].node_tree.nodes if x.type == 'BSDF_PRINCIPLED'); nt = M['cho'][0].node_tree; tc = nt.nodes.new('ShaderNodeTexCoord'); vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = 13; mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs['From Max'].default_value = .06; bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .55; bp.inputs['Distance'].default_value = .003
nt.links.new(tc.outputs['Object'], vo.inputs['Vector']); nt.links.new(vo.outputs['Distance'], mr.inputs['Value']); nt.links.new(mr.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], p.inputs['Normal'])   # نقش مضلعات
mat('blind', (.295, .325, .39), .75, em=.03); mat('acg', (.80, .81, .82), .4); mat('dl', (1, .985, .95), .5, em=14); mat('cap_y', (.80, .78, .30), .5); mat('panel', (.95, .955, .955), .6, em=.10); mat('book', (.30, .52, .66), .4)
mat('fcab', (.71, .705, .67), .27, 1, var=(3, .22, .34, 0)); mat('latch', (.60, .60, .59), .22, 1)
for k in ('floor', 'brown', 'olive', 'black'): next(x for x in M[k][0].node_tree.nodes if x.type == 'BSDF_PRINCIPLED').inputs['IOR'].default_value = 1.68   # لمعة التلميع
p = next(x for x in M['fcab'][0].node_tree.nodes if x.type == 'BSDF_PRINCIPLED'); nt = M['fcab'][0].node_tree; p.inputs['Anisotropic'].default_value = .88; tg = nt.nodes.new('ShaderNodeTangent'); tg.direction_type = 'RADIAL'; tg.axis = 'Z'; nt.links.new(tg.outputs[0], p.inputs['Tangent']); tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1, 5.5, .35); no = nt.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 1; bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .5; bp.inputs['Distance'].default_value = .02; nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], no.inputs['Vector']); nt.links.new(no.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], p.inputs['Normal'])   # ستانلس ممشّط بتموج رأسي
PICW = {}
def pmat(k, em=0):
    if 'pic_' + k not in M: mat('pic_' + k, img=k + '.png', r=.32, em=em); im = M['pic_' + k][0].node_tree.nodes['Image Texture'].image if 'Image Texture' in M['pic_' + k][0].node_tree.nodes else None
    return 'pic_' + k

def dmat(k):   # رسم مطبوع بخلفية شفافة
    if 'dec_' + k not in M:
        m = mat('dec_' + k, img=k + '.png', r=.35); nt = m.node_tree; p = next(x for x in nt.nodes if x.type == 'BSDF_PRINCIPLED'); nt.links.new(nt.nodes['Image Texture'].outputs[1], p.inputs['Alpha'])
    return 'dec_' + k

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
    top = top or HT + .20; ops = sorted(ops); c = u0 + b0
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
    if b - a < .13: return   # القطع الضيقة جنب الأبواب دهان بدون رخام
    t = .11 if b - a > .3 else .05; F.box(W, 'gran', a, b, 0, .018, BASE, CAP0, 'tb'); F.box(W, 'black', a, b, 0, .024, 0, BASE, 'b'); F.box(W, 'black', a - .004 * (not l), b + .004 * (not r), 0, .036, CAP0, CAP1)
    F.box(W, 'black', a - .004 * (not l), b + .004 * (not r), .036, .041, CAP1 - .022, CAP1 - .006)
    if l: F.box(W, 'black', a, a + t, 0, .024, BASE, CAP0)
    if r: F.box(W, 'black', b - t, b, 0, .024, BASE, CAP0)
def seams(F, a, b, l=1, r=1):   # خطوط الفواصل واللحام بين قطع الرخام الأسود
    k = a + .11 + .6
    while k < b - .05: F.box(W, 'seam', k - .0008, k + .0008, .036, .0416, CAP0 + .001, CAP1 - .022); F.box(W, 'seam', k - .0008, k + .0008, .024, .0245, .002, BASE - .002); k += .6
    for u, sg, ok in ((a, 1, l), (b, -1, r)):
        if not ok: continue
        q = [(u + sg * .004, CAP1 - .024), (u + sg * .110, CAP0 + .002), (u + sg * .1125, CAP0 + .002), (u + sg * .0065, CAP1 - .024)]; P = [F.p(x, .0365, z) for x, z in q]; W.poly('seam', P if (sg > 0) != (F.flip) else P[::-1])
        F.box(W, 'seam', u + (.002 if sg > 0 else -.108), u + (.108 if sg > 0 else -.002), .024, .0245, .70, .7016)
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
def lever(L, u, n, d):   # مقبض أفقي بوردة دائرية وقفل تحته
    for z in (1.05, .965): D_.cyl('steel', L.p(u, n, z), L.p(u, n + .009, z), .027, .025, n=28)
    a, b = L.p(u, n + .009, 1.05), L.p(u, n + .046, 1.05); D_.cyl('steel', a, b, .0105, n=14); D_.tube('steel', [b, L.p(u + d * .03, n + .054, 1.05), L.p(u + d * .125, n + .054, 1.052)], .0095, 12); D_.cyl('slot', L.p(u, n + .009, .965), L.p(u, n + .0094, .965), .009, n=16)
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
def tube_rr(L, g, m, u0, u1, n, z0, z1, r, w, k=8):   # إطار مطاطي حول الزجاج
    P = []
    for cu, cz, a0 in ((u1 - r, z0 + r, -90), (u1 - r, z1 - r, 0), (u0 + r, z1 - r, 90), (u0 + r, z0 + r, 180)):
        for i in range(k + 1): a = math.radians(a0 + 90 * i / k); P.append(L.p(cu + r * math.cos(a), n, cz + r * math.sin(a)))
    g.tube(m, P + P[:1], w, 6)
def cdoor(F, u0, u1, top, knob_side=1, tag=None, post=None, vis='vg', gap=.014, deg=0, stk=False):
    """باب فصل: حلق عريض ودرجتان، ورقة غاطسة 20 سم، زجاج بزوايا دائرية، مقبض وقفل. knob_side=1 المقبض عند u1"""
    c0, t, dep = .092, .125, .205
    for a, b, a1, b1 in ((u0, u0 + c0, u0 + c0, u0 + t), (u1 - c0, u1, u1 - t, u1 - c0)):
        F.box(D_, 'dframe', a, b, -TH, .024, 0, top); F.box(D_, 'dframe', a1, b1, -TH, .004, 0, top - c0)
    F.box(D_, 'dframe', u0 + c0, u1 - c0, -TH, .024, top - c0, top); F.box(D_, 'dframe', u0 + t, u1 - t, -TH, .004, top - t, top - c0)
    F.box(D_, 'rub', u0 + c0 - .0008, u0 + c0 + .0008, .0235, .0246, 0, top); F.box(D_, 'rub', u1 - c0 - .0008, u1 - c0 + .0008, .0235, .0246, 0, top)   # خط تجميع الحلق
    for e, sg in ((u0, -1), (u1, 1)):   # شريط الجبس الأبيض جنب الحلق، حافته غير منتظمة
        z = 0; zt = CAP1 if gap > .015 else CAP1 - .004
        while z < zt - .001:
            h = min(random.uniform(.03, .13), zt - z); w = gap * random.uniform(.60, 1.10); F.box(W, 'plas', *sorted((e, e + sg * w)), 0, .0375, z, z + h); z += h
    a, b = u0 + t, u1 - t; hu = a if knob_side > 0 else b; L = Hin(F, hu, -dep, deg, 1 if knob_side > 0 else -1) if deg else F; z1 = top - t; n = -dep
    c = (a + b) / 2; v = (c - .145, c + .145, 1.235, 1.820); r_ = .060
    for q in ((a + .003, v[0], .008, z1 - .003), (v[1], b - .003, .008, z1 - .003), (v[0], v[1], .008, v[2]), (v[0], v[1], v[3], z1 - .003)): L.box(D_, 'ddoor', q[0], q[1], n - .04, n, q[2], q[3])
    for cu, cz, ku, kz, a0 in ((v[1] - r_, v[2] + r_, v[1], v[2], -90), (v[1] - r_, v[3] - r_, v[1], v[3], 0), (v[0] + r_, v[3] - r_, v[0], v[3], 90), (v[0] + r_, v[2] + r_, v[0], v[2], 180)):   # زوايا الفتحة الدائرية
        A = [(cu + r_ * math.cos(math.radians(a0 + 15 * i)), cz + r_ * math.sin(math.radians(a0 + 15 * i))) for i in range(7)]
        for p_, q_ in zip(A, A[1:]):
            T = [L.p(ku, n, kz), L.p(*[q_[0], n, q_[1]]), L.p(*[p_[0], n, p_[1]])]; D_.poly('ddoor', T if not F.flip else T[::-1])
            T = [L.p(ku, n - .04, kz), L.p(*[p_[0], n - .04, p_[1]]), L.p(*[q_[0], n - .04, q_[1]])]; D_.poly('ddoor', T if not F.flip else T[::-1])
            T = [L.p(p_[0], n, p_[1]), L.p(q_[0], n, q_[1]), L.p(q_[0], n - .04, q_[1]), L.p(p_[0], n - .04, p_[1])]; D_.poly('rub', T if not F.flip else T[::-1])
    for q in ((a, a + .022, 0, z1), (b - .022, b, 0, z1), (a + .022, b - .022, z1 - .022, z1)): F.box(D_, 'dframe', q[0], q[1], n - .049, n - .0405, q[2], q[3])   # حلقة الإغلاق خلف الورقة
    rrect(L, D_, vis, v[0], v[1], n - .012, v[2], v[3], r_, 8); tube_rr(L, D_, 'rub', v[0] - .002, v[1] + .002, n + .001, v[2] - .002, v[3] + .002, .062, .0055)
    k = b - .052 if knob_side > 0 else a + .052; q = lambda u, m, z: L.p(u, n + m, z)
    for z, R_ in ((1.065, .0315), (.975, .0275)):   # وردة مقوسة للمقبض وأخرى للقفل
        for i in range(5): f0, f1 = (math.pi / 2 * x / 5 for x in (i, i + 1)); D_.cyl('chrome', q(k, .013 * math.sin(f0), z), q(k, .013 * math.sin(f1), z), R_ * (.62 + .38 * math.cos(f0)), R_ * (.62 + .38 * math.cos(f1)), n=28, caps=i == 4)
    D_.cyl('chrome', q(k, .012, 1.065), q(k, .034, 1.065), .0115, n=16)
    knob_oval(D_, 'chrome', V(q(k, .046, 1.065)), V(q(k + .1, .046, 1.065)) - V(q(k, .046, 1.065)), V(q(k, .146, 1.065)) - V(q(k, .046, 1.065)), 24 if knob_side > 0 else -24)
    D_.cyl('steel', q(k, .0125, .980), q(k, .0165, .980), .0085, n=18); L.box(D_, 'steel', k - .0050, k + .0050, n + .0125, n + .0158, .958, .976); L.box(D_, 'rub', k - .0011, k + .0011, n + .0165, n + .0168, .975, .985)
    F.box(D_, 'dframe', u0 + .03, u0 + t, -TH - .018, -TH, 0, top - .03); F.box(D_, 'dframe', u1 - t, u1 - .03, -TH - .018, -TH, 0, top - .03); F.box(D_, 'dframe', u0 + t, u1 - t, -TH - .018, -TH, top - t, top - .03)   # الحلق من جهة الفصل
    tube_rr(L, D_, 'rub', v[0] - .002, v[1] + .002, n - .041, v[2] - .002, v[3] + .002, .062, .0055)
    for z, R_ in ((1.065, .030), (.975, .026)): D_.cyl('chrome', q(k, -.040, z), q(k, -.050, z), R_, R_ * .8, n=24)
    D_.cyl('chrome', q(k, -.050, 1.065), q(k, -.072, 1.065), .0115, n=14); knob_oval(D_, 'chrome', V(q(k, -.086, 1.065)), V(q(k + .1, 0, 1.065)) - V(q(k, 0, 1.065)), V(q(k, 0, 1.065)) - V(q(k, .1, 1.065)), 20)
    if post: L.pic(post, c - .168, c + .168, n + .004, .675, 1.151, .003)
    for _ in range(9):   # خدوش استخدام خفيفة
        u, z, ln = random.uniform(a + .06, b - .06), random.choice((random.uniform(.10, .60), random.uniform(.10, .60), random.uniform(1.2, 1.5))), random.uniform(.004, .022); up = random.random() < .5
        if post is None or z < .66 or abs(u - c) > .18: L.box(D_, 'scr', u, u + (.0012 if up else ln), n, n + .0004, z, z + (ln if up else .0012))
    for e in (u0 + .012, u1 - .012):
        for _ in range(4): z = random.uniform(.05, 1.6); F.box(D_, 'scr', e, e + random.uniform(.001, .003), .024, .0244, z, z + random.uniform(.004, .03))
    if tag: F.quad(D_, pmat('t_%d' % tag), u0 + .085, u0 + .145, .0255, top - .027, top - .002, True)
    if tag or stk: F.quad(D_, 'stk', u0 + .001, u0 + .028, .0255, top - .036, top - .002)
def knob_oval(g, m, c, eu, en, tilt):   # المقبض البيضاوي المائل: قطع ناقص بوجه محدب
    eu, en = eu.normalized(), en.normalized(); ez = V((0, 0, 1)); t = math.radians(tilt); A = eu * math.cos(t) + ez * math.sin(t); B = ez * math.cos(t) - eu * math.sin(t); N, K = 28, 9
    ring = lambda f: [c + (A * (.0215 * math.cos(2 * math.pi * i / N)) + B * (.0335 * math.sin(2 * math.pi * i / N))) * math.cos(f) ** .7 + en * .016 * math.sin(f) for i in range(N)]
    F_ = [ring(-math.pi / 2 * .96 + math.pi * .96 * j / K) for j in range(K + 1)]
    for P, Q in zip(F_, F_[1:]): [g.poly(m, [P[i], P[(i + 1) % N], Q[(i + 1) % N], Q[i]], smooth=True) for i in range(N)]
    g.poly(m, F_[0][::-1]); g.poly(m, F_[-1])
def plate(F, k, u, z=1.80, w=.36, h=.068):   # لوحة القاعة: أكريليك شفاف فوقه صفيحة ومسماران
    F.box(P_, 'acr', u - w / 2 - .004, u + w / 2 + .010, .017, .021, z - h / 2 - .006, z + h / 2 + .006); F.box(P_, 'alu', u - w / 2, u + w / 2, .0212, .0222, z - h / 2, z + h / 2); F.quad(P_, pmat(k), u - w / 2, u + w / 2, .0225, z - h / 2, z + h / 2, True)
    for sg in (-1, 1): P_.cyl('steel', F.p(u + sg * (w / 2 - .015), 0, z), F.p(u + sg * (w / 2 - .015), .030, z), .0095, n=18); P_.cyl('steel', F.p(u + sg * (w / 2 - .015), .030, z), F.p(u + sg * (w / 2 - .015), .032, z), .0095, .007, n=18)
def sched(F, k, u, z=1.56, w=.262, h=.328):   # إطار جدول الفصل بزوايا دائرية
    for i in range(5): f = i / 4 * math.pi / 2; e = .012 * (1 - math.cos(f)); rrect(F, P_, 'white', u - w / 2 + e, u + w / 2 - e, .004 + .012 * math.sin(f), z - h / 2 + e, z + h / 2 - e, .020)
    r = .020; P = []
    for cu, cz, s0 in ((u + w / 2 - r, z - h / 2 + r, -90), (u + w / 2 - r, z + h / 2 - r, 0), (u - w / 2 + r, z + h / 2 - r, 90), (u - w / 2 + r, z - h / 2 + r, 180)):
        for i in range(7): a = math.radians(s0 + 15 * i); P.append((cu + r * math.cos(a), cz + r * math.sin(a)))
    for (a, b), (c, d) in zip(P, P[1:] + P[:1]): q = [F.p(a, 0, b), F.p(c, 0, d), F.p(c, .012, d), F.p(a, .012, b)]; P_.poly('white', q if not F.flip else q[::-1])
    F.quad(P_, pmat(k), u - w / 2 + .013, u + w / 2 - .013, .0168, z - h / 2 + .013, z + h / 2 - .013, True)
def door2(F, u0, u1, top, vis=False, note=None, hs=1, split=None):
    t = .07
    for a, b in ((u0, u0 + t), (u1 - t, u1)): F.box(D_, 'gframe', a, b, -TH, .015, 0, top)
    F.box(D_, 'gframe', u0 + t, u1 - t, -TH, .015, top - t, top); a, b = u0 + t, u1 - t; c = split or (a + b) / 2; n = -.045
    for l, r in ((a, c), (c, b)): F.box(D_, 'gdoor', l + .003, r - .003, n - .045, n, .01, top - t - .004)
    F.box(D_, 'gframe', c - .012, c + .012, n, n + .006, .01, top - t); lever(F, c + hs * .075, n, hs); F.box(D_, 'gdoor', a, b, -TH + .01, -TH + .03, 0, top)
    if vis:
        for u in ((a + c) / 2, (c + b) / 2): F.box(D_, 'white', u - .165, u + .165, n, n + .010, 1.10, 1.77); F.quad(D_, 'visg', u - .135, u + .135, n + .012, 1.13, 1.74)
    if note: F.pic('a4l', note - .17, note + .17, n + .012, 1.60, 1.86, .008)
def window(F, u0, u1, z0=1.25, z1=1.71, m='film'):
    d = -.165; w = (u1 - u0) / 3; F.box(D_, 'alu', u0, u1, d - .05, d + .03, z0, z0 + .022); F.box(D_, 'alu', u0, u1, d - .05, d + .03, z1 - .040, z1)
    for a, b in ((u0, u0 + .02), (u1 - .02, u1)): F.box(D_, 'alu', a, b, d - .05, d + .028, z0 + .022, z1 - .040)
    for i in range(3):   # الضلفة الوسطى للأمام
        a, b, n = u0 + i * w + (.02 if i == 0 else -.018), u0 + (i + 1) * w - (.02 if i == 2 else -.018), d + (.012 if i == 1 else -.018); lo, hi = z0 + .0225, z1 - .0405
        for p, q in ((a, a + .036), (b - .036, b)): F.box(D_, 'alu', p, q, n - .014, n + .010, lo, hi)
        F.box(D_, 'alu', a + .036, b - .036, n - .014, n + .010, lo, lo + .030); F.box(D_, 'alu', a + .036, b - .036, n - .014, n + .010, hi - .028, hi)
        for p, q, e, f in ((a + .036, a + .040, lo + .030, hi - .028), (b - .040, b - .036, lo + .030, hi - .028), (a + .040, b - .040, lo + .030, lo + .034), (a + .040, b - .040, hi - .032, hi - .028)): F.box(D_, 'rub', p, q, n - .008, n + .004, e, f)
        F.box(D_, m, a + .040, b - .040, n - .006, n, lo + .034, hi - .032)
    for u in (u0 + w, u0 + 2 * w): F.box(D_, 'white', u - .010, u + .010, d + .022, d + .032, (z0 + z1) / 2 - .035, (z0 + z1) / 2 + .025)
def sign(F, k, u, z=1.80, w=.36, h=.075): F.box(P_, 'glass' if k == 's_blank' else 'lcd', u - w / 2, u + w / 2, .012, .017, z - h / 2, z + h / 2); F.quad(P_, pmat(k), u - w / 2 + .004, u + w / 2 - .004, .019, z - h / 2 + .004, z + h / 2 - .004, True); [P_.cyl('steel', F.p(u + s * (w / 2 - .018), 0, z), F.p(u + s * (w / 2 - .018), .026, z), .011, n=12) for s in (-1, 1)]
def paper(F, u, z=1.52): F.pic('a4', u - .125, u + .125, .012, z - .175, z + .175)
def socket(F, u, z=.52): F.box(P_, 'white', u - .043, u + .043, .018, .028, z - .043, z + .043)
def callpt(F, u, z=1.27): F.box(P_, 'red', u - .05, u + .05, 0, .045, z - .05, z + .05); F.quad(P_, pmat('call'), u - .05, u + .05, .0465, z - .05, z + .05, True)
def strobe(F, u, z): F.box(P_, 'red', u - .05, u + .05, 0, .05, z - .055, z + .055); P_.cyl('blk', F.p(u, .05, z), F.p(u, .062, z), .03, n=16)
def exting(F, u, z=1.21):
    a = lambda dz, du=0, n=.10: F.p(u + du, n, z + dz); X_.cyl('blk', a(0), a(.03), .078); X_.cyl('red', a(.03), a(.40), .076, n=32); [X_.cyl('red', a(.40 + .06 * math.sin(t0)), a(.40 + .06 * math.sin(t1)), .022 + .054 * math.cos(t0), .022 + .054 * math.cos(t1), n=24, caps=False) for t0, t1 in ((i * math.pi / 10, (i + 1) * math.pi / 10) for i in range(5))]; X_.cyl('steel', a(.46), a(.50), .022); hs_ = 1 if not F.flip else -1; X_.cyl('blk', a(.485), a(.51), .014, n=12); X_.tube('red', [a(.505, 0, .07), a(.505, 0, .10), a(.500, 0, .185)], .009, 8); X_.tube('red', [a(.515, 0, .075), a(.545, 0, .11), a(.555, 0, .19)], .009, 8); X_.box('steel', *sorted((F.p(u - .03, 0, 0)[0], F.p(u + .03, .012, 0)[0])), *sorted((F.p(u - .03, 0, 0)[1], F.p(u + .03, .012, 0)[1])), Z0 + z + .42, Z0 + z + .52)
    LB = [[F.p(u + .0775 * math.sin(math.radians(-42 + 14 * i)), .10 + .0775 * math.cos(math.radians(-42 + 14 * i)), z + h_) for i in range(7)] for h_ in (.09, .35)]; sf = 1 if not F.flip else -1
    for i in range(6): q = [LB[0][i], LB[0][i + 1], LB[1][i + 1], LB[1][i]]; uv = [(i / 6, 0), ((i + 1) / 6, 0), ((i + 1) / 6, 1), (i / 6, 1)]; X_.poly(pmat('ext'), q if sf > 0 else q[::-1], uv if sf > 0 else [(1 - a, b) for a, b in uv[::-1]], True)
    X_.tube('brown', [a(.50, .01, .12), a(.545, .02, .13), a(.60, -.015, .12)], .0018, 5); h = 1 if F.s in 'E' else -1
    X_.tube('blk', [a(.485), a(.515, h * .035, .12), a(.49, h * .075, .14), a(.40, h * .088, .15), a(.25, h * .078, .165), a(.13, h * .070, .165)], .011); X_.cyl('blk', a(.13, h * .070, .165), a(.05, h * .068, .165), .012, .020, n=10)
def basket(x, y, r=.195, h=.46):   # سلة بيضاء بثقوب بيضاوية، والكيس الأسود مقلوب على الحافة
    b = r * .76; X_.cyl('white', (x, y, Z0 + .004), (x, y, Z0 + h), b, r, n=48, caps=False); X_.cyl('white', (x, y, Z0 + .004), (x, y, Z0 + .012), b); X_.cyl('white', (x, y, Z0 + .002), (x, y, Z0 + .022), b * 1.02, b * 1.03, n=48)
    rr = random.Random(5); R = lambda z: b + (r - b) * z / h; rows = 9
    for j in range(rows):
        z = .052 + j * (h - .115) / (rows - 1); n = 15
        for i in range(n):
            a = 2 * math.pi * (i + .5 * (j % 2) + .10 * (rr.random() - .5)) / n; w = .0245 + .008 * rr.random(); hh = .0125 + .005 * rr.random(); tw = (rr.random() - .5) * .7; P = []
            for k in range(12): t = 2 * math.pi * k / 12; du = w * math.cos(t) - hh * tw * math.sin(t); dz = hh * math.sin(t) + w * tw * .35 * math.cos(t); q = R(z + dz) + .0012; f = a + du / R(z); P.append((x + q * math.cos(f), y + q * math.sin(f), Z0 + z + dz))
            X_.poly('blk', P)
    N = 48; ring = lambda q, z, wv: [(x + (q + wv * math.sin(k * 2.7 + z * 40) * .5) * math.cos(2 * math.pi * k / N), y + (q + wv * math.sin(k * 2.7 + z * 40) * .5) * math.sin(2 * math.pi * k / N), Z0 + z + wv * math.sin(k * 1.9)) for k in range(N)]
    L = [ring(R(h - .065) + .006, h - .065, .008), ring(R(h - .03) + .008, h - .03, .003), ring(r + .010, h + .004, .002), ring(r + .004, h + .014, .002), ring(r - .008, h + .006, .002), ring(r - .022, h - .10, .006), ring(r * .72, h - .20, .008)]
    for A, B in zip(L, L[1:]): [X_.poly('bag', [A[k], A[(k + 1) % N], B[(k + 1) % N], B[k]], smooth=True) for k in range(N)]
    X_.poly('bag', L[-1])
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
    ox, oy = 9.11, 9.95; FL_.poly(m, [(x0, y0, Z0 + z), (x1, y0, Z0 + z), (x1, y1, Z0 + z), (x0, y1, Z0 + z)], [((x - ox) / 1.8, (y - oy) / 1.8) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))])
NW, NS = my(-2.067), my(-2.307); NE = my(-1.920); SW, SM, SE = my(-5.455), my(-5.41), my(-5.712); XE = mx(10.672)
XC = mx(-7.385); XJ = mx(-2.94); XR0, XR1 = mx(.08), mx(2.42); YR = my(-.90); XS = mx(5.45); CN = cy(21.35)
flr('floor', CW - .3, XE + .3, SE - .3, NE + .3); flr('floor', CW - .3, CE + .3, NE + .3, CN + .1); flr('floor', XR0 - .3, XR1 + .2, NE + .3, YR + .3)
for i in range(-2, 60):   # فواصل بلاط الأرضية 60 سم
    x = 9.11 + .6 * i
    if CW - .2 < x < XE: FL_.box('fjnt', x - .0009, x + .0009, SE, CN if x < CE else NE, Z0, Z0 + .0006, 'bnswe')
for j in range(-10, 60):
    y = 11.75 + .6 * j
    if SE < y < CN: FL_.box('fjnt', CW - .2, CE + .1 if y > NE else XE, y - .0009, y + .0009, Z0, Z0 + .0007, 'bnswe')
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
u = mx(-3.60)
for k in range(5): e = .030 * (1 - math.cos(math.pi / 2 * k / 4)); rrect(FN1, X_, 'blk', u - .085 + e, u + .085 - e, .055 + .060 * math.sin(math.pi / 2 * k / 4), .335 + e, .555 - e, .055 - e * .4, 8)
X_.box('blk', u - .080, u + .080, NW - .100, NW - .018, Z0 + .375, Z0 + .515); X_.box('blk', u - .050, u + .050, NW - .100, NW - .018, Z0 + .340, Z0 + .550)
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
DA, DB = (mx(-1.664), mx(-.264)), (mx(-4.39), mx(-2.96)); wall(FS2, mx(-5.0), XS, [(*DA, 0, 2.16), (*DB, 0, 2.16)]); door2(FS2, *DA, 2.16, note=19.12, hs=-1, split=18.93); door2(FS2, *DB, 2.16, note=14.72, hs=1, split=15.07)
boards(FS2, mx(1.70), mx(3.42), 'p_nasna', 'p_huna', 'p_tabda', 1.24, 2.31); sign(FS2, 's_cls', mx(0)); FS2.pic('qr', mx(.0) - .10, mx(.0) + .10, .008, 1.44, 1.67); FS2.box(P_, 'blk', mx(-.13) - .05, mx(-.13) + .05, 0, .04, 2.34, 2.41); sign(FS2, 's_cls', mx(-4.66))
wall(FS1, CW, mx(-5.0)); boards(FS1, 9.29, 11.69, 'p_offer', 'o_mid', 'o_days', 1.17, 2.29)
rollup('r_vol', mx(.43), my(-5.17), .95, 2.08, .07, -6); rollup('r_rob', mx(-2.27), my(-5.24), .85, 2.06, .08, 3); rollup('r_body', mx(2.62), my(-5.16), .82, yaw=-3); rollup('r_purp', mx(3.30), my(-5.22), .82, yaw=-3, h=1.92); rollup('r_chem', mx(-5.10), my(-5.17), .80, yaw=10)
# النهاية الغربية: دورة المياه، دولاب الحريق، وفصول الغرب
WY = my(-3.616), my(-2.872); Wd = [(-1.70, -.89), (3.784, 4.664), (9.36, 10.264), (14.94, 15.81), (20.42, 21.28)]; Ww = [(-.44, 1.83), (5.136, 7.42), (10.72, 12.98), (16.27, 18.52)]
# كل القاعات العشر من الصور. (لوحة، جدول، رقم الباب الصغير أو None إذا ما بان، ملصق الترحيب، الزجاج، الإنارة شغالة)
RW = [(102, 209, 'w_a', 'vg', 1), (104, None, 'w_a', 'vg', 1), (106, 205, 'w_b', 'vg', 1), (205, 203, 'w_b', 'vis', 1), (207, 201, 'w_a', 'vg', 1)]   # الغرب من الجنوب للشمال
RE = [(101, None, 'w_a', 'vg', 1), (103, 208, 'w_a', 'vg', 1), (105, None, 'w_a', 'vg', 1), (204, 204, 'w_b', 'vis', 1), (206, 202, None, 'vg', 1)]      # الشرق من الجنوب للشمال
wall(FCW, SW, CN, [(*WY, 0, 2.2)] + [(cy(a), cy(b), 0, 2.2) for a, b in Wd] + [(cy(a), cy(b), 1.25, 1.71) for a, b in Ww])
CB = (WY[1] + .005, cy(-1.72)); F = Fr('W', CW + .22); F.box(W, 'wall', *CB, -.22, 0, 0, HT + .1); HY = 9.635, 10.735; ZC = 1.006, 1.806; ua, ub = HY[0] - .137, HY[1] + .137
F.box(W, 'gran', *CB, 0, .018, BASE, .872); F.box(W, 'black', *CB, 0, .024, 0, BASE); F.box(W, 'gran', CB[0], ua, 0, .018, .872, CAP0); F.box(W, 'gran', ub, CB[1], 0, .018, .872, CAP0)
F.box(W, 'black', ua, ub, 0, .036, .872, ZC[0]); F.box(W, 'black', CB[0] - .02, HY[0], 0, .036, CAP0, CAP1); F.box(W, 'black', HY[1], CB[1] + .036, 0, .036, CAP0, CAP1); F.box(W, 'black', ua, HY[0], 0, .036, ZC[0], CAP0); F.box(W, 'black', HY[1], ub, 0, .036, ZC[0], CAP0)
for a, b in ((CB[0] - .02, HY[0] - .001), (HY[1] + .001, CB[1] + .036)): F.box(W, 'black', a, b, .036, .041, CAP1 - .022, CAP1 - .006)
F.box(W, 'black', HY[0], HY[1], .036, .041, ZC[0] - .020, ZC[0] - .005); F.box(W, 'plas', HY[0] + .01, HY[1] - .02, .030, .0362, ZC[0] - .0005, ZC[0] + .004)   # حافة الرخام وخط السيليكون
for u in (HY[0] + .24, HY[0] + .80): F.box(W, 'seam', u, u + .0016, .036, .0364, .874, ZC[0] - .021)
for (a, b), (c, d) in (((ua, .872), (HY[0], ZC[0])), ((ub, .872), (HY[1], ZC[0]))): t_ = .0009; W.poly('seam', [F.p(a - t_, .0365, b), F.p(a + t_, .0365, b), F.p(c + t_, .0365, d), F.p(c - t_, .0365, d)])
Fk = Fr('S', CB[1]); Fk.box(W, 'gran', CW + .019, CW + .238, 0, .018, BASE, CAP0); Fk.box(W, 'black', CW + .025, CW + .244, 0, .024, 0, BASE); Fk.box(W, 'black', CW + .037, CW + .22, 0, .036, CAP0, CAP1); Fk.box(W, 'grout', CW + .2385, CW + .2405, 0, .0185, BASE, CAP0)   # رجوع الجدار جنب باب 102
z0, z1 = ZC; F.box(D_, 'slot', HY[0] + .02, HY[1] - .02, 0, .048, z0 + .02, z1 - .02)
for a, b, c, d in ((HY[0], HY[0] + .040, z0, z1), (HY[1] - .040, HY[1], z0, z1), (HY[0] + .040, HY[1] - .040, z0, z0 + .034), (HY[0] + .040, HY[1] - .040, z1 - .034, z1), (HY[0] + .280, HY[0] + .318, z0 + .034, z1 - .034)): F.box(D_, 'fcab', a, b, 0, .060, c, d)
F.box(D_, 'fcab', HY[0] + .043, HY[0] + .275, .048, .057, z0 + .038, z1 - .038); F.box(D_, 'fcab', HY[0] + .3185, HY[1] - .0435, .048, .066, z0 + .030, z1 - .032)   # باب الطفاية وباب الخرطوم
q0, q1 = HY[0] + .3185, HY[1] - .0435; [F.box(D_, 'slot', a, b, .058, .0606, c, d) for a, b, c, d in ((q0 - .004, q0, z0 + .028, z1 - .030), (q1, q1 + .0035, z0 + .028, z1 - .030), (q0, q1, z0 + .026, z0 + .030), (q0, q1, z1 - .032, z1 - .0285))]
for (a, b), (c, d) in (((HY[0], z0), (HY[0] + .040, z0 + .034)), ((HY[1], z0), (HY[1] - .040, z0 + .034)), ((HY[0], z1), (HY[0] + .040, z1 - .034)), ((HY[1], z1), (HY[1] - .040, z1 - .034))): D_.poly('slot', [F.p(a - .0006, .0603, b), F.p(a + .0006, .0603, b), F.p(c + .0006, .0603, d), F.p(c - .0006, .0603, d)])
for u in (HY[0] + .041, HY[1] - .0415):   # مفصلات بيانو
    z = z0 + .04
    while z < z1 - .05: D_.cyl('steel', F.p(u, .058, z), F.p(u, .058, z + .036), .0035, n=8); z += .038
for u, n_, sg in ((HY[0] + .213, .057, 1), (HY[0] + .377, .066, 1)):   # مقابض دائرية غاطسة
    zc = z1 - .397; D_.cyl('latch', F.p(u, n_, zc), F.p(u, n_ + .004, zc), .038, .034, n=36); D_.cyl('slot', F.p(u, n_ + .004, zc), F.p(u, n_ + .0044, zc), .0295, n=32); D_.cyl('latch', F.p(u, n_ + .0044, zc), F.p(u, n_ + .0052, zc), .0265, n=32)
    q = [(-.030, -.004), (0, .009), (.030, .004), (.026, -.005), (0, -.007)]; f = [F.p(u + a, n_ + .013, zc + b) for a, b in q]; g = [F.p(u + a, n_ + .0055, zc + b) for a, b in q]; D_.poly('steel', f); [D_.poly('steel', [g[k], g[(k + 1) % 5], f[(k + 1) % 5], f[k]]) for k in range(5)]
F.quad(P_, dmat('fc_l'), HY[0] + .043, HY[0] + .275, .0574, z0 + .038, z1 - .038, True); F.quad(P_, dmat('fc_r'), HY[0] + .3185, HY[1] - .0435, .0664, z0 + .030, z1 - .032, True)
basket(CW + .54, my(-2.23), .212, .50)
for a, b in ((WY[0], WY[0] + .085), (WY[1] - .085, WY[1])): FCW.box(D_, 'dframe', a, b, -TH, .022, 0, 2.2)
FCW.box(D_, 'dframe', WY[0] + .085, WY[1] - .085, -TH, .022, 2.115, 2.2)
for (a, b), (rm, tg, ps, vs, on) in zip(Wd, RW): cdoor(FCW, cy(a), cy(b), 2.2, 1, tg, ps, vs, .022 if rm in (205, 106) else .014, stk=True)
for a, b in Ww: window(FCW, cy(a), cy(b), m='film' if a < 14 else 'filmg')
for a, (rm, *_) in zip((-.665, 4.93, 10.49, 16.05, 20.205), RW): plate(FCW, 's_%d' % rm, cy(a)); sched(FCW, 'a4_%d' % rm, cy(a))
for a in (2.42, 8.97, 19.40): socket(FCW, cy(a))
# شرق ممر الفصول
Ed = [(-1.86, -.985), (3.76, 4.64), (9.38, 10.28), (14.98, 15.88), (20.42, 21.28)]; Ew = [(-.544, 1.76), (5.10, 7.36), (10.73, 13.01), (16.33, 18.65)]
wall(FCE, NW, CN, [(cy(a), cy(b), 0, 2.2) for a, b in Ed] + [(cy(a), cy(b), 1.25, 1.71) for a, b in Ew], b0=TH)
for (a, b), (rm, tg, ps, vs, on) in zip(Ed, RE): cdoor(FCE, cy(a), cy(b), 2.2, 1, tg, ps, vs, .022 if rm == 204 else .018 if rm == 105 else .014, stk=True)
for a, b in Ew: window(FCE, cy(a), cy(b))
for a, (rm, *_) in zip((-.775, 4.86, 10.49, 16.09, 20.205), RE): plate(FCE, 's_%d' % rm, cy(a)); sched(FCE, 'a4_%d' % rm, cy(a))
exting(FCE, cy(14.80), 1.20); basket(CE - .29, cy(14.72), .212, .50)
for F_, dd in ((FCW, Wd), (FCE, Ed)):
    for (a, b), (c, d) in zip(dd, dd[1:]): seams(F_, cy(b), cy(c))
# نهاية ممر الفصول: مخرج الطوارئ
cx = lambda x: CE + (x + 7.385) * KC; EX = cx(-9.665), cx(-8.825); wall(FCN, CW, CE, [(*EX, 0, 2.2)], w=False); FCN.box(W, 'black', EX[1], CE, 0, .024, 0, BASE); FCN.box(W, 'black', CW, EX[0], 0, .024, 0, BASE)
for a, b in ((EX[0], EX[0] + .10), (EX[1] - .08, EX[1])): FCN.box(D_, 'gframe', a, b, -TH, .03, 0, 2.2)
FCN.box(D_, 'gframe', EX[0] + .10, EX[1] - .08, -TH, .03, 2.12, 2.2); FCN.pic('exit', cx(-9.39), cx(-9.10), .04, 2.225, 2.41, .04, 'blk', .2); strobe(FCN, cx(-8.59), 2.25); callpt(FCN, cx(-8.59), 1.28)
L = Hin(FCN, EX[0] + .10, -TH, 84, 1); L.box(D_, 'gdoor', EX[0] + .10, EX[1] - .08, -TH - .045, -TH, .012, 2.10); n_ = -TH; L.box(D_, 'alu', EX[0] + .16, EX[1] - .24, n_, n_ + .055, .985, 1.045); L.box(D_, 'rub', EX[1] - .24, EX[1] - .11, n_, n_ + .062, .980, 1.050); L.box(D_, 'white', EX[1] - .20, EX[1] - .13, n_ + .062, n_ + .063, .995, 1.035)
for z in (.30, 1.10, 1.88):   # مفصلات
    D_.cyl('steel', FCN.p(EX[0] + .100, -TH + .012, z - .055), FCN.p(EX[0] + .100, -TH + .012, z + .055), .008, n=12); FCN.box(D_, 'steel', EX[0] + .1005, EX[0] + .103, -TH + .02, -TH + .062, z - .055, z + .055); L.box(D_, 'steel', EX[0] + .108, EX[0] + .150, n_, n_ + .003, z - .055, z + .055)

# ================= السقف =================
def tray(x0, x1, y0, y1, ox0, ox1, oy0, oy1):
    for a in ((ox0, ox1, oy0, y0), (ox0, ox1, y1, oy1), (ox0, x0, y0, y1), (x1, ox1, y0, y1)):
        if a[1] > a[0] and a[3] > a[2]: C_.box('ceilp', *a, Z0 + HP, Z0 + HT + .15)
    C_.box('ceil', x0, x1, y0, y1, Z0 + HT, Z0 + HT + .15)
tray(7.88, mx(9.50), my(-4.95), my(-2.33), CW - .3, XE + .3, SM - .24, NW); C_.box('ceilp', XS - .24, XE + .3, SE - .3, SM - .24, Z0 + HP, Z0 + HT + .15); C_.box('ceilp', XJ - .24, XE + .3, NW, NE + .24, Z0 + HP, Z0 + HT + .15); C_.box('ceilp', XR0 - .24, XR1 + .24, NE + .24, YR + .24, Z0 + HP, Z0 + HT + .15)
tray(cx(-9.21), cx(-7.84), 10.86, cy(20.9), CW - .24, CE + .24, NW, CN + .1)
LI = []
def lamp(x, y):
    z = Z0 + HT; C_.box('white', x - .31, x + .31, y - .31, y + .31, z - .012, z + .01); C_.poly('lamp', [(x - .285, y + .285, z - .014), (x + .285, y + .285, z - .014), (x + .285, y - .285, z - .014), (x - .285, y - .285, z - .014)]); LI.append((x, y, z - .03))
def diff(x, y):
    z = Z0 + HT; R = lambda h, q: [(x - h, y + h, z - q), (x + h, y + h, z - q), (x + h, y - h, z - q), (x - h, y - h, z - q)]
    for a, b in ((-.29, -.25), (.25, .29)): C_.box('white', x + a, x + b, y - .29, y + .29, z - .014, z + .01); C_.box('white', x - .25, x + .25, y + a, y + b, z - .014, z + .01)
    C_.poly('slot', R(.25, .002))
    for k in range(6):   # موزع هواء مربع بأربع جهات: مخاريط متداخلة
        h = .246 - .041 * k; A, B, C2 = R(h, .024), R(h - .030, .005), R(h - .004, .0245)
        for i in range(4): j = (i + 1) % 4; C_.poly('white', [A[i], A[j], B[j], B[i]]); C_.poly('white', [C2[i], C2[j], A[j], A[i]])
def sprk(x, y): z = Z0 + HT; C_.cyl('steel', (x, y, z), (x, y, z - .012), .035, n=14); C_.cyl('steel', (x, y, z - .012), (x, y, z - .06), .010, n=8); C_.cyl('steel', (x, y, z - .06), (x, y, z - .064), .020, n=10)
def smoke(x, y): z = Z0 + HT; C_.cyl('white', (x, y, z), (x, y, z - .045), .055, .042, n=20)
def dome(x, y): z = Z0 + HT; C_.cyl('white', (x, y, z), (x, y, z - .03), .06); C_.cyl('blk', (x, y, z - .03), (x, y, z - .075), .045, .025)
YM = my(-2.96); _mx = [mx(x) for x in (-6.41, -4.52, -2.84, -1.13, .55, 2.65, 4.44, 6.15, 8.35)]   # شبكة بلاط السقف 60 سم في الممر الرئيسي
import numpy as _np
_pm = _np.angle(sum(_np.exp(2j * _np.pi * x / .6) for x in _mx)) / (2 * _np.pi) * .6; sx = lambda x: float(round((x - _pm) / .6) * .6 + _pm); sy = lambda y: YM + round((y - YM) / .6) * .6
_x = sx(7.88) - .3
while _x < mx(9.50): _x > 7.89 and C_.box('groove', _x - .0014, _x + .0014, my(-4.95), my(-2.33), Z0 + HT - .0012, Z0 + HT + .001); _x += .6
_y = YM - 2.7 - 1.8
while _y < my(-2.33): _y > my(-4.95) and C_.box('groove', 7.88, mx(9.50), _y - .0014, _y + .0014, Z0 + HT - .0011, Z0 + HT + .001); _y += .6
for x in (-6.41, -4.52, -2.84, -1.13, .55, 2.65, 4.44, 6.15, 8.35): lamp(sx(mx(x)), YM)
lamp(8.62, sy(my(-4.69)))
for x in (-6.36, -4.57, -2.84, -1.27, .43, 2.2, 4.37, 6.17, 8.35): lamp(sx(mx(x)), sy(my(-4.69)))
for x, y in ((-5.53, -2.96), (-3.25, -2.96), (-.65, -2.96), (3.14, -2.53), (5.31, -2.96), (8.78, -2.96), (-5.55, -4.6), (-3.24, -4.6), (-.87, -4.6), (1.29, -4.6), (3.07, -4.6), (5.24, -4.6), (8.78, -4.69)): diff(sx(mx(x)), sy(my(y)))
for x in (8.70, 8.10): diff(x, YM - .6)
sprk(8.74, 9.65); FCW.box(P_, 'white', 8.63, 8.71, 0, .09, 2.33, 2.40)
for x, y in ((-5.2, -3.8), (-1.3, -3.8), (.7, -3.8), (2.6, -3.8), (3.5, -3.85), (7.4, -3.4), (-2.9, -2.45), (9.1, -4.8)): (smoke if x in (-5.2, 2.6) else sprk)(mx(x), my(y))
X_.box('grn2', 18.82, 18.835, 7.44, 7.70, Z0 + HT - .165, Z0 + HT - .035); [X_.cyl('steel', (18.827, y, Z0 + HT - .035), (18.827, y, Z0 + HT), .003, n=6) for y in (7.48, 7.66)]; X_.poly(pmat('exit_h', .5), [(18.8195, 7.70, Z0 + HT - .165), (18.8195, 7.44, Z0 + HT - .165), (18.8195, 7.44, Z0 + HT - .035), (18.8195, 7.70, Z0 + HT - .035)], [(0, 0), (1, 0), (1, 1), (0, 1)]); X_.poly(pmat('exit_h', .5), [(18.8355, 7.44, Z0 + HT - .165), (18.8355, 7.70, Z0 + HT - .165), (18.8355, 7.70, Z0 + HT - .035), (18.8355, 7.44, Z0 + HT - .035)], [(0, 0), (1, 0), (1, 1), (0, 1)])
dome(mx(6.7), my(-3.86)); dome(8.07, 8.83)
LCX = cx(-8.51)
_ly = [cy(y) for y in (-.52, 3.17, 5.09, 6.49, 8.81, 11.68, 13.07, 14.96, 16.83, 18.71)]; _ph = _np.angle(sum(_np.exp(2j * _np.pi * y / .6) for y in _ly)) / (2 * _np.pi) * .6   # طور شبكة البلاط من مواقع الإضاءات
snap = lambda y: round((y - _ph) / .6) * .6 + _ph
tx0, tx1, ty0, ty1 = cx(-9.21), cx(-7.84), 10.86, cy(20.9); zc = Z0 + HT
for x in (LCX - .3, LCX + .3): C_.box('groove', x - .0014, x + .0014, ty0, ty1, zc - .0012, zc + .001)
_y = snap(ty0) - .3
while _y < ty1:
    if _y > ty0: C_.box('groove', tx0, tx1, _y - .0014, _y + .0014, zc - .0012, zc + .001)
    _y += .6
for x in (tx0, tx1): C_.box('edge', x - .004, x + .004, ty0, ty1, zc - .003, zc + .001)
for y in (-.80, 3.17, 5.09, 6.49, 8.81, 11.68, 13.07, 14.96, 16.83, 18.71): lamp(LCX, snap(cy(y)))
diff(LCX, snap(cy(-.80)) - .6)
for y in (.22, 2.55, 7.83, 12.40, 14.30, 16.20, 19.35): diff(LCX, snap(cy(y)))
for i, y in enumerate((1.8, 4.6, 7.3, 10.05, 12.0, 14.0, 17.8, 20.7)): (smoke if i in (0, 4) else sprk)(LCX, cy(y))

# ================= المكتب الزجاجي =================
gx, gy = mx(-5.77), my(-3.66); H = HP; fz = 1.07; gy1 = my(-4.66)
def gpan(x0, x1, y0, y1, f=True, top=H):
    if f: GL.box('frost', x0, x1, y0, y1, Z0 + .01, Z0 + fz); GL.box('glass', x0, x1, y0, y1, Z0 + fz, Z0 + top)
    else: GL.box('glass', x0, x1, y0, y1, Z0 + .01, Z0 + top)
xs = [CW + .02, 8.08, 8.90, 9.73, 11.08, gx - .05]
for a, b in zip(xs, xs[1:]): gpan(a + .003, b - .003, gy - .006, gy + .006); GL.box('gedge', b - .003, b + .003, gy - .006, gy + .006, Z0 + .01, Z0 + H)
gpan(gx - .006, gx + .006, gy1, gy - .05); X_.box('steel', gx - .035, gx + .035, gy - .035, gy + .035, Z0, Z0 + H); X_.box('steel', gx - .012, gx + .012, gy1 - .03, gy1, Z0, Z0 + H); X_.box('steel', CW, gx, gy - .025, gy + .025, Z0 + H - .085, Z0 + H); X_.box('steel', gx - .02, gx + .02, SM, gy, Z0 + H - .04, Z0 + H); X_.box('steel', CW, gx, gy - .015, gy + .015, Z0, Z0 + .045)
gpan(9.894, 9.906, SW + .04, gy - .20); X_.box('steel', 9.88, 9.94, gy - .19, gy - .13, Z0, Z0 + H); X_.box('steel', 9.875, 9.925, SW, gy - .19, Z0 + H - .075, Z0 + H - .005)   # القاطع الداخلي والعمود
gpan(gx - 1.55, gx - .72, my(-5.27), my(-5.262)); gpan(gx - .006, gx + .006, SM + .02, my(-5.29))
for a, b, c, d in ((8.017, 8.023, 1.075, 1.55), (8.377, 8.383, 1.075, 1.55), (8.023, 8.377, 1.544, 1.55)): GL.box('gedge', a, b, gy - .0065, gy + .0065, Z0 + c, Z0 + d)   # شباك الخدمة الصغير
for x, z, w, h in ((8.36, 1.46, .032, .055), (8.05, 1.30, .055, .040), (8.80, 1.32, .045, .035)): X_.box('blk', x - w / 2, x + w / 2, gy - .018, gy + .018, Z0 + z - h / 2, Z0 + z + h / 2)
for x in (8.86, 9.76): X_.box('steel', x - .07, x + .07, gy - .018, gy + .018, Z0 + .046, Z0 + .085)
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
r0, r1 = wd[1][0] - .3, wd[1][1] + 1.6; shell(r0, r1, NE + TH, NE + TH + 3.4, skip='s'); RL.append(((r0 + r1) / 2, NE + 2, 60, (1, .98, .93))); X_.box('woodd', r1 - 1.9, r1 - .4, NE + 2.2, NE + 2.9, Z0, Z0 + .75)

# ================= الفصول من الداخل =================
# المقاسات من 4 صور داخل الفصول (3 لفصل نوعه «يسار الممر» وواحدة لنوع «يمين الممر» المعاكس).
# d: البعد عن جدار الممر باتجاه الشباك الخارجي، b: البعد عن جدار السبورة باتجاه الخلف
RD_, RL_, RH, RS, RF = 5.87, 6.90, 2.80, 2.44, 1.80    # العمق، الطول، السقف، سقف الكمرة، عرضها
RM = Geo('F3_Rooms'); RLI = []; SPOT = []; ROOMP = {}; PLACE = []; rr3 = random.Random(9)
# ترتيب نظيف: 5 أعمدة × 5 صفوف بمسافات متساوية، بدون أغراض على الطاولات. لون الكراسي موحد لكل فصل
SEAT_D = [.56 + 1.185 * i for i in range(5)]; SEAT_B = [1.98 + .955 * j for j in range(5)]
CHAIR = {rm: 'p' for rm in (101, 102, 104, 106, 205, 207)}; CHAIR.update({rm: 'r' for rm in (103, 105, 204)}); CHAIR[206] = 'o'
# الشباك الخارجي (من، إلى، وضع الستارة): 102 وأخواتها من صور 302، و206 من صورها، و101 شباك ضيق في الركن
XWIN = {rm: (2.70, 5.40) for rm in (102, 104, 106, 205, 207)}; XWIN.update({rm: (1.91, 4.62) for rm in (103, 105, 204, 206)}); XWIN[101] = None
def room(west, y0, on, rm, cwin):
    """cwin: فتحة شباك الممر (y0, y1) أو None. rm رقم القاعة"""
    xi = CW - TH if west else CE + TH; sg = -1 if west else 1; X = lambda d: xi + sg * d; Y = lambda b: y0 + b; H = Z0 + RH; Sf = Z0 + RS; y1 = y0 + RL_; ROOMP[rm] = (xi, y0, sg)
    bx = lambda m, d0, d1, b0, b1, z0, z1, skip='': RM.box(m, X(d0), X(d1), Y(b0), Y(b1), Z0 + z0, Z0 + z1, skip)
    def hq(m, d0, d1, b0, b1, z, up=False):   # سطح أفقي
        a, b = sorted((X(d0), X(d1))); P = [(a, Y(b0), Z0 + z), (b, Y(b0), Z0 + z), (b, Y(b1), Z0 + z), (a, Y(b1), Z0 + z)]; RM.poly(m, P if up else P[::-1])
    hq('rtile', 0, RD_, 0, RL_, .002, True)
    for i in range(12):   # فواصل بلاط 60 سم بأماكنها من الصور
        d, b = 1.09 + .6 * (i - 1), .95 + .6 * (i - 1)
        if 0 < d < RD_: hq('rjnt', d - .0014, d + .0014, 0, RL_, .0026, True)
        if 0 < b < RL_: hq('rjnt', 0, RD_, b - .0014, b + .0014, .0027, True)
    # الجدران
    bx('rfront', -.0, RD_, -.05, 0, 0, RH); bx('rwall', -.0, RD_ + .05, RL_, RL_ + .05, 0, RH); bx('rwall', RD_, RD_ + .05, -.05, RL_, 0, RH)
    w = -.004, .003; d0, d1 = .055 - .01, .055 + 1.13; c0 = 0
    for a, b, o0, o1 in ([(d0, d1, 0, 2.2)] + ([(cwin[0] - y0, cwin[1] - y0, 1.25, 1.71)] if cwin else [])):
        if a > c0 + .001: bx('rwall', *w, c0, a, 0, RH)
        if o0: bx('rwall', *w, a, b, 0, o0)
        bx('rwall', *w, a, b, o1, RH); c0 = b
    bx('rwall', *w, c0, RL_, 0, RH); bx('rwall', .003, .055, 5.72, RL_, 0, RH)   # بروز العمود في الركن
    # الشريط الرمادي ووزرة الأرض
    for a in ((.003, .017, d1 + .02, 5.72, .665, .822), (.055, .069, 5.72, RL_, .665, .822), (.055, RD_, RL_ - .014, RL_, .665, .822), (RD_ - .014, RD_, 0, RL_ - .014, .665, .822)): bx('rband', *a)
    for a in ((.003, .012, d1 + .02, 5.72, 0, .075), (.055, .064, 5.72, RL_, 0, .075), (.055, RD_, RL_ - .009, RL_, 0, .075), (RD_ - .009, RD_, 0, RL_ - .009, 0, .075), (.02, RD_ - .009, 0, .009, 0, .075)): bx('rskirt', *a)
    # السقف: كمرة فوق السبورة بلونها، ثم بلاط 60 سم
    bx('rfront', 0, RD_, 0, RF, RS, RH + .05); hq('rceil', 0, RD_, RF, RL_, RH)
    LMP = [(d, b) for d in (1.08, 2.88, 4.68) for b in (3.49, 5.89)]   # الست كلها منورة. في الصور الوسطيتان مطفيتان في بعض الفصول
    for i in range(12):
        d, b = .18 + .6 * i, 1.99 + .6 * i
        if d < RD_: hq('rgrv', d - .0022, d + .0022, RF, RL_, RH - .0008)
        if b < RL_: hq('rgrv', 0, RD_, b - .0022, b + .0022, RH - .0009)
    for d, b in LMP: hq('lamp' if on else 'panel', d - .295, d + .295, b - .295, b + .295, RH - .002); on and RLI.append((X(d), Y(b), H - .03, 21, .56))
    def sp(d, b, z): RM.cyl('steel', (X(d), Y(b), Z0 + z), (X(d), Y(b), Z0 + z - .008), .032, n=16); RM.cyl('steel', (X(d), Y(b), Z0 + z - .008), (X(d), Y(b), Z0 + z - .05), .010, n=8); RM.cyl('steel', (X(d), Y(b), Z0 + z - .05), (X(d), Y(b), Z0 + z - .054), .017, n=10)
    for q in ((1.08, 5.32, RH), (4.76, 5.38, RH), (1.13, 1.52, RS), (4.76, 1.66, RS)): sp(*q)
    RM.cyl('white', (X(2.88), Y(2.88), H), (X(2.88), Y(2.88), H - .02), .055, n=24); RM.cyl('white' if rm % 2 == 0 else 'cap_y', (X(2.88), Y(2.88), H - .02), (X(2.88), Y(2.88), H - .055), .048, .036, n=24)
    RM.cyl('white', (X(5.36), Y(6.65), H), (X(5.36), Y(6.65), H - .03), .05, n=20); RM.cyl('blk', (X(5.36), Y(6.65), H - .03), (X(5.36), Y(6.65), H - .07), .038, .02, n=20)
    # مكيف: شبك خطي في وجه الكمرة
    g0, g1, h0, h1 = 1.35, 4.38, 2.533, 2.722
    for a in ((g0, g1, h0, h0 + .024), (g0, g1, h1 - .024, h1), (g0, g0 + .024, h0 + .024, h1 - .024), (g1 - .024, g1, h0 + .024, h1 - .024)): bx('acg', a[0], a[1], RF, RF + .012, a[2], a[3])
    bx('slot', g0 + .024, g1 - .024, RF, RF + .001, h0 + .024, h1 - .024)
    for i in range(10): z = h0 + .031 + i * .0137; bx('acg', g0 + .024, g1 - .024, RF + .001, RF + .009, z, z + .0052)
    for i in range(1, 12): d = g0 + (g1 - g0) * i / 12; bx('acg', d - .0025, d + .0025, RF + .0005, RF + .006, h0 + .024, h1 - .024)
    # سبوت لايت وفتحة شاشة العرض
    for d in (1.10, 4.77):
        RM.cyl('white', (X(d), Y(.85), Sf), (X(d), Y(.85), Sf - .006), .062, .058, n=28); RM.cyl('dl' if on else 'panel', (X(d), Y(.85), Sf - .006), (X(d), Y(.85), Sf - .0068), .046, n=24); on and SPOT.append((X(d), Y(.85), Sf - .012))
    bx('acg', 1.34, 4.35, .235, .262, RS - .003, RS + .001); bx('slot', 1.35, 4.34, .242, .256, RS - .0036, RS - .001)
    # السبورة الذكية وأسلاكها
    s0, s1, t0, t1 = 2.11, 3.81, 1.0, 2.045; bx('sbz', 2.6, 3.3, 0, .05, 1.25, 1.75); bx('sbz', s0, s1, .05, .125, t0 + .06, t1); bx('sbz', s0 + .01, s1 - .01, .05, .145, t0, t0 + .058)
    a, b = sorted((X(s0 + .02), X(s1 - .02))); y = Y(.1262); scr = 'sbs' if rm in (101, 103) else 'sbk'; RM.poly(scr, [(b, y, Z0 + t0 + .078), (a, y, Z0 + t0 + .078), (a, y, Z0 + t1 - .02), (b, y, Z0 + t1 - .02)])
    for k in (0, .03): bx('white', s1 - .10 - k, s1 - .088 - k, .145, .1462, t0 + .022, t0 + .034)
    for d in (2.88, 2.985, 4.62, 4.725): bx('white', d - .043, d + .043, 0, .010, .68, .766); bx('rjnt', d - .012, d + .012, .010, .0104, .712, .735)
    bx('blk', 2.86, 2.90, .010, .055, .70, .745)
    for P in (((2.62, .06, 1.0), (2.66, .03, .86), (2.61, .02, .62), (2.63, .02, .42)), ((2.88, .05, .72), (2.90, .04, .58), (2.74, .03, .50), (2.63, .02, .42)), ((3.52, .06, 1.0), (3.44, .03, .84), (3.36, .02, .60), (3.20, .02, .52), (2.99, .03, .70))): RM.tube('rub', [(X(d), Y(b), Z0 + z) for d, b, z in P], .0035, 6)
    # مفاتيح ومنظم الحرارة عند الباب
    for b in (1.375, 1.468): bx('white', .003, .012, b - .043, b + .043, 1.115, 1.20); bx('groove', .012, .0124, b - .030, b + .030, 1.128, 1.187)
    bx('white', .003, .022, 1.575, 1.665, 2.17, 2.29); bx('blk', .022, .0224, 1.585, 1.655, 2.235, 2.28); bx('white', 2.945, 3.035, RL_ - .009, RL_, .30, .385)
    # الشباك الخارجي خلف ستارة رول
    e = RD_; pq = lambda m, x, b0, b1, z0, z1, uv: RM.poly(m, [(x, Y(b0), Z0 + z0), (x, Y(b1), Z0 + z0), (x, Y(b1), Z0 + z1), (x, Y(b0), Z0 + z1)][::-1 if west else 1], uv[::-1 if west else 1])
    if XWIN[rm]:
        w0, w1 = XWIN[rm]; bx('blind', e - .045, e - .038, w0, w1, 1.03, RH); bx('white', e - .055, e - .030, w0 - .01, w1 + .01, 1.0, 1.03); f = lambda b: (b - w0) / 2.7
        for b0, b1 in ((w0 + .226, w0 + .85), (w0 + 1.0, w0 + 1.588), (w0 + 1.766, w0 + 2.39)):
            for z0, z1 in ((1.16, 1.418), (1.548, 2.55)): pq(pmat('view', .30), X(e - .0455), b0, b1, z0, z1, [(f(b0), (z0 - 1) / 1.8), (f(b1), (z0 - 1) / 1.8), (f(b1), (z1 - 1) / 1.8), (f(b0), (z1 - 1) / 1.8)])
    else:   # شباك 101 الضيق: ستارة لنصفه، وتحتها إطار غامق وحماية حديد
        w0, w1 = 5.56, 6.84; bx('blind', e - .060, e - .053, w0 - .08, w1, 1.66, RH); bx('white', e - .070, e - .045, w0 - .09, w1 + .01, 1.63, 1.66)
        for a in ((w0, w1, .87, .97), (w0, w0 + .10, .97, 1.75), (w1 - .10, w1, .97, 1.75)): bx('dframe', e - .040, e, *a)
        pq(pmat('view', .55), X(e - .004), w0 + .10, w1 - .10, .97, 1.75, [(.1, .1), (.5, .1), (.5, .45), (.1, .45)])
        for k in range(8): b = w0 + .16 + k * .138; bx('dframe', e - .012, e - .006, b, b + .010, .97, 1.75)
    # سلة سوداء
    c, q = (X(1.83), Y(.24)), []; P = [(-.12, -.10), (.12, -.10), (.12, .10), (-.12, .10)]
    for i in range(4): a, b = P[i], P[(i + 1) % 4]; RM.poly('blk', [(c[0] + a[0], c[1] + a[1], Z0 + .004), (c[0] + b[0], c[1] + b[1], Z0 + .004), (c[0] + b[0] * 1.2, c[1] + b[1] * 1.2, Z0 + .34), (c[0] + a[0] * 1.2, c[1] + a[1] * 1.2, Z0 + .34)])
    RM.poly('bag', [(c[0] + a * 1.15, c[1] + b * 1.15, Z0 + .26) for a, b in P])
    for d in SEAT_D:
        for b in SEAT_B: PLACE.append(('desk', X(d), Y(b), 0)); PLACE.append((CHAIR[rm], X(d), Y(b) - .01, 0))
for dd, ww, rr_, we in ((Wd, Ww, RW, True), (Ed, Ew, RE, False)):
    for i, q in enumerate(rr_): room(we, max(cy(dd[i][0]) - .055, NW + TH + .012), q[4], q[0], (cy(ww[i][0]), cy(ww[i][1])) if i < 4 else None)
# الأثاث: طاولة برجلين T وسلة أسلاك، وكرسي بلاستيك بفتحة في الظهر. المبدأ عند مركز سطح الطاولة، -y جهة السبورة
FUR = {k: Geo('F3_' + n) for k, n in (('desk', 'Desk'), ('p', 'Chair_purple'), ('r', 'Chair_red'), ('o', 'Chair_orange'), ('lab', 'LabTable'), ('stool', 'LabStool'))}
# شكل السطح مفرود من صورتين. +x يمين من ينظر من فوق والسبورة فوق (غرب المبنى)
TOP = [(-.316, -.180), (-.255, -.228), (-.165, -.246), (-.05, -.250), (.09, -.252), (.215, -.248), (.300, -.226), (.340, -.175), (.334, -.110), (.314, -.045), (.309, .020), (.320, .078), (.342, .130), (.334, .186), (.288, .226), (.215, .240), (.120, .226), (.020, .219), (-.085, .226), (-.185, .238), (-.262, .212), (-.320, .148), (-.355, .062), (-.362, -.030), (-.348, -.112)]
def smooth(P, n=3):   # Catmull-Rom
    o = []
    for i in range(len(P)):
        a, b, c, d = (P[(i + k) % len(P)] for k in (-1, 0, 1, 2))
        for j in range(n): t = j / n; o.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
    return o
def desk(G, lm):
    P = [(-x, y) for x, y in smooth(TOP)]; n = len(P)   # +x العمق = غرب، فيُعكس x ليصير بإحداثيات المبنى
    if sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n)) < 0: P = P[::-1]
    ins = lambda e: [(x * (1 - e / .36), y * (1 - e / .25)) for x, y in P]; Q = ins(.004)
    G.poly('dskt', [(*p, .7605) for p in Q]); G.poly('dske', [(*p, .746) for p in Q[::-1]])
    for A, za, B, zb in ((P, .749, P, .757), (P, .757, Q, .7605), (Q, .746, P, .749)): [G.poly('dske', [(*A[i], za), (*A[(i + 1) % n], za), (*B[(i + 1) % n], zb), (*B[i], zb)], smooth=True) for i in range(n)]
    S_ = [(-.012 + .150 * c + .0105 * math.cos(a), -.186 + .0105 * math.sin(a)) for c, a0 in ((1, -90), (-1, 90)) for a in (math.radians(a0 + 22.5 * k) for k in range(9))]; G.poly('dske', [(*p, .7609) for p in S_])
    for sx in (-1, 1):
        x = sx * .235
        L = [(x + .020 * math.cos(2 * math.pi * k / 16), .010 + .036 * math.sin(2 * math.pi * k / 16)) for k in range(16)]; [G.poly(lm, [(*L[k], .04), (*L[(k + 1) % 16], .04), (*L[(k + 1) % 16], .70), (*L[k], .70)], smooth=True) for k in range(16)]
        G.box('dskk', x - .026, x + .026, -.036, .056, .665, .746); G.box('dskk', x - .018, x + .018, -.19, .20, .722, .746)
        for m, h0, h1, w, e in ((lm, .012, .034, .024, .215), ('dskk', .034, .044, .019, .215)): G.box(m, x - w, x + w, .010 - e, .010 + e, h0, h1)
        for y in (-.215, .205): G.box('dskk', x - .025, x + .025, y - .005 if y < 0 else y, y + .02 if y < 0 else y + .025, .002, .046)
    for k in range(13): x = -.20 + k * .0333; G.tube('wire', [(x, -.16, .735), (x, -.155, .655), (x, .10, .645), (x, .13, .69)], .0018, 4)
    for y, z in ((-.16, .70), (-.155, .655), (-.03, .650), (.10, .645), (.13, .69)): G.tube('wire', [(-.205, y, z), (.205, y, z)], .0022, 4)
desk(FUR['desk'], 'dskl')
def chair(G, m, sq=False):   # sq: النوع البرتقالي بفتحة مستطيلة وخطوط محفورة على المقعد
    prof = [(-.060, .418, .165), (-.045, .438, .185), (0, .447, .198), (.08, .444, .205), (.16, .437, .200), (.225, .436, .186), (.275, .448, .166), (.305, .478, .148), (.320, .525, .140), (.330, .575, .150), (.342, .625, .176), (.356, .675, .196), (.370, .720, .200), (.382, .765, .194), (.390, .797, .176), (.393, .812, .140)]
    pt = []   # تنعيم المقطع
    for i in range(len(prof) - 1):
        a, b, c, d = (prof[min(max(i + k, 0), len(prof) - 1)] for k in (-1, 0, 1, 2))
        for j in range(3): t = j / 3; pt.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in range(3)))
    pt.append(prof[-1]); N = 20; R_, NR = len(pt), []
    def gp(i, j):
        y, z, w = pt[i]; f = 2 * j / N - 1; u = f * w; back = min(max((z - .47) / .12, 0), 1) if y > .2 else 0; return V((u, y - back * .034 * abs(f) ** 2.4, z + (1 - back) * (.016 * abs(f) ** 3 - .010 * (1 - f * f))))
    A = [[gp(i, j) for j in range(N + 1)] for i in range(R_)]
    hole = (lambda p: max(abs(p.x) / .030, abs(p.z - .700) / .017) ** 2 if p.y > .3 else 9) if sq else lambda p: ((p.x / .052) ** 2 + ((p.z - .735) / (.026 - .010 * abs(p.x) / .052)) ** 2) if p.y > .3 else 9
    for i in range(R_):   # نقرّب نقاط الحافة لشكل الفتحة
        for j in range(N + 1):
            h = hole(A[i][j])
            if .45 < h < 2.1: k = 1 / math.sqrt(h); hz = .700 if sq else .735; A[i][j].x *= k; A[i][j].z = hz + (A[i][j].z - hz) * k
    nrm = lambda i, j: (A[min(i + 1, R_ - 1)][j] - A[max(i - 1, 0)][j]).cross(A[i][min(j + 1, N)] - A[i][max(j - 1, 0)]).normalized() * .0065
    B = [[A[i][j] + nrm(i, j) for j in range(N + 1)] for i in range(R_)]; keep = lambda i, j: 0 <= i < R_ - 1 and 0 <= j < N and hole((A[i][j] + A[i + 1][j] + A[i][j + 1] + A[i + 1][j + 1]) / 4) >= .93
    for i in range(R_ - 1):
        for j in range(N):
            if not keep(i, j): continue
            G.poly(m, [A[i][j], A[i][j + 1], A[i + 1][j + 1], A[i + 1][j]], smooth=True); G.poly(m, [B[i][j], B[i + 1][j], B[i + 1][j + 1], B[i][j + 1]], smooth=True)
            for di, dj, a, b in ((-1, 0, (i, j), (i, j + 1)), (1, 0, (i + 1, j + 1), (i + 1, j)), (0, -1, (i + 1, j), (i, j)), (0, 1, (i, j + 1), (i + 1, j + 1))):
                if not keep(i + di, j + dj): p, q = a, b; G.poly(m, [A[p[0]][p[1]], B[p[0]][p[1]], B[q[0]][q[1]], A[q[0]][q[1]]])
    for sx in (-1, 1):
        L = [(sx * .205, -.085, .012), (sx * .172, .030, .375), (sx * .166, .052, .408), (sx * .160, .085, .420), (sx * .160, .175, .420), (sx * .166, .210, .408), (sx * .172, .235, .375), (sx * .205, .395, .012)]
        G.tube('dskl', L, .0125, 10); [G.cyl('dskk', (p[0], p[1], 0), (p[0], p[1], .028), .0165, .0150, n=12) for p in (L[0], L[-1])]
    for y in (.085, .175): G.tube('dskl', [(-.160, y, .420), (.160, y, .420)], .009, 8)
chair(FUR['p'], 'chp'); chair(FUR['r'], 'chr'); chair(FUR['o'], 'cho', True)

# ================= مختبر العلوم =================
# خلف الباب المزدوج عند X=18.1–20.0. استنتاج المكان: طول الغرفة من الصورة ينتهي بالضبط عند الجدار الشرقي XS. نصفها الغربي ما ظهر في الصورة
LZ = 2.49; lx0, lx1, ly0, ly1 = 17.75, XS - .15, .13, SM - TH; LB = Geo('F3_Lab')
LBx = lambda m, x0, x1, y0, y1, z0, z1: LB.box(m, x0, x1, y0, y1, Z0 + z0, Z0 + z1)
def lq(m, x0, x1, y0, y1, z, up=False): P = [(x0, y0, Z0 + z), (x1, y0, Z0 + z), (x1, y1, Z0 + z), (x0, y1, Z0 + z)]; LB.poly(m, P if up else P[::-1])
lq('rtile', lx0, lx1, ly0, ly1, .002, True); lq('rceil', lx0, lx1, ly0, ly1, LZ)
for i in range(18):   # البلاط بنفس الفواصل المقيسة
    x = 20.47 - 2.408 + .602 * i; y = 5.68 - .55 - .602 * (i - 1)
    if lx0 < x < lx1: lq('rjnt', x - .0014, x + .0014, ly0, ly1, .0026, True)
    if ly0 < y < ly1: lq('rjnt', lx0, lx1, y - .0014, y + .0014, .0027, True)
    x = 20.47 - 2.2 + .6 * i; y = 5.68 - .58 - .6 * (i - 1) + .0
    if lx0 < x < lx1: lq('rgrv', x - .003, x + .003, ly0, ly1, LZ - .0008)
    if ly0 < y < ly1: lq('rgrv', lx0, lx1, y - .003, y + .003, LZ - .0009)
LBx('labw', lx0, DA[0] + .02, ly1 - .004, ly1 + .002, 0, LZ); LBx('labw', DA[1] - .02, lx1, ly1 - .004, ly1 + .002, 0, LZ); LBx('labw', DA[0] + .02, DA[1] - .02, ly1 - .004, ly1 + .002, 2.13, LZ)
LBx('labw', lx0 - .05, lx0, ly0, ly1, 0, LZ); LBx('labw', lx1, lx1 + .05, ly0, ly1, 0, LZ); LBx('labw', lx0, lx1, ly0 - .05, ly0, 0, LZ)
for a in ((DA[1] + .01, lx1, ly1 - .014, ly1 - .004), (lx0, lx1, ly0, ly0 + .010), (lx0, lx0 + .010, ly0 + .01, ly1), (lx1 - .010, lx1, ly0 + .01, ly1 - .014)): LBx('rskirt', *a, 0, .085)
for a, b in ((DA[0], DA[0] + .07), (DA[1] - .07, DA[1])): LBx('gframe', a, b, ly1 - .02, ly1 + .001, 0, 2.16)
LBx('gframe', DA[0] + .07, DA[1] - .07, ly1 - .02, ly1 + .001, 2.09, 2.16)
def ldiff(x, y):
    z = Z0 + LZ; R = lambda h, q: [(x - h, y + h, z - q), (x + h, y + h, z - q), (x + h, y - h, z - q), (x - h, y - h, z - q)]
    for a, b in ((-.29, -.25), (.25, .29)): LB.box('white', x + a, x + b, y - .29, y + .29, z - .012, z + .005); LB.box('white', x - .25, x + .25, y + a, y + b, z - .012, z + .005)
    LB.poly('slot', R(.25, .002))
    for k in range(6):
        h = .246 - .041 * k; A, B, C2 = R(h, .024), R(h - .030, .005), R(h - .004, .0245)
        for i in range(4): j = (i + 1) % 4; LB.poly('white', [A[i], A[j], B[j], B[i]]); LB.poly('white', [C2[i], C2[j], A[j], A[i]])
for x in (20.47 - 1.3, 20.47 + 1.1, 20.47 + 3.5, 20.47 + 5.9):
    for v, k in ((.30, 'l'), (.90, 'd'), (2.10, 'l'), (3.30, 'd'), (3.90, 'l')):   # صف ثالث من الإضاءة للتنوير
        y = 5.68 - .58 - v
        if k == 'd': ldiff(x, y)
        else: lq('lamp', x - .295, x + .295, y - .295, y + .295, LZ - .002); RLI.append((x, y, Z0 + LZ - .03, 7.5, .56))
for x in (18.0 + 2.3, 22.7, 25.1):
    for y in (4.17, 1.30): LB.cyl('steel', (x, y, Z0 + LZ), (x, y, Z0 + LZ - .008), .032, n=16); LB.cyl('steel', (x, y, Z0 + LZ), (x, y, Z0 + LZ - .055), .010, n=8)
# شباكان على الجدار الجنوبي بستائر بيج نازلة للنص
for x0, zb in ((19.80, 2.12), (24.44, 1.60)):
    x1 = x0 + 2.70; y = ly0; LBx('labb', x0 - .10, x1 + .10, y + .050, y + .057, zb + .02, LZ); LBx('white', x0 - .11, x1 + .11, y + .040, y + .065, zb, zb + .022); LBx('sky', x0 + .06, x1 - .06, y + .002, y + .006, 1.09, LZ - .02)
    for a, b, c, d in ((x0, x1, 1.03, 1.12), (x0, x1, 1.40, 1.48), (x0, x0 + .08, 1.12, LZ), (x1 - .08, x1, 1.12, LZ), (x0 + .87, x0 + .99, 1.12, LZ), (x0 + 1.71, x0 + 1.83, 1.12, LZ)): LBx('dframe', a, b, y + .006, y + .035, c, d)
# دواليب بيضاء، فوقها فاضي
LBx('labp', lx1 - .48, lx1 - .012, ly1 - .57, ly1 - .02, .03, 1.95)
for k in (0, 1):
    y0_ = ly0 + .03 + k * .56; LBx('labp', lx1 - .47, lx1 - .012, y0_, y0_ + .55, .03, 1.93); LBx('white', lx1 - .485, lx1 - .47, y0_ + .005, y0_ + .272, .05, 1.91); LBx('white', lx1 - .485, lx1 - .47, y0_ + .278, y0_ + .545, .05, 1.91)
    for a in (.075, .345): LBx('slot', lx1 - .4862, lx1 - .485, y0_ + a, y0_ + a + .125, .95, 1.80); [LBx('white', lx1 - .4866, lx1 - .4862, y0_ + a, y0_ + a + .125, z, z + .012) for z in (1.22, 1.50)]
    LBx('blk', lx1 - .497, lx1 - .485, y0_ + .262, y0_ + .288, .95, 1.03)
Fl = Fr('S', ly1); LBx('white', 20.12, 20.21, ly1 - .013, ly1 - .004, 1.15, 1.24); LBx('white', 20.23, 20.32, ly1 - .013, ly1 - .004, 1.15, 1.24); LBx('white', 20.60, 20.74, ly1 - .026, ly1 - .004, 2.16, 2.30)
def lab_ext(x, y, z0):   # طفاية
    P = lambda dz, dx=0, dy=0: (x + dx, y - .10 + dy, Z0 + z0 + dz); LB.cyl('blk', P(0), P(.035), .080, n=28); LB.cyl('red', P(.035), P(.40), .077, n=32); [LB.cyl('red', P(.40 + .06 * math.sin(a)), P(.40 + .06 * math.sin(b)), .022 + .055 * math.cos(a), .022 + .055 * math.cos(b), n=24, caps=False) for a, b in ((i * math.pi / 10, (i + 1) * math.pi / 10) for i in range(5))]
    LB.cyl('steel', P(.46), P(.51), .020, n=14); LB.tube('red', [P(.51), P(.53, .06), P(.55, .14)], .009, 8); LB.tube('blk', [P(.49), P(.50, -.05), P(.42, -.095), P(.20, -.098), P(.09, -.085)], .011, 8); LB.box('white', x - .05, x + .05, y - .1785, y - .1775, Z0 + z0 + .12, Z0 + z0 + .34)
lab_ext(20.95, ly1 - .004, .82)
# طاولات مثمنة بمغسلة وكراسي دوارة حمراء، ست حول كل طاولة بالتساوي
def lab_table(G):
    r_ = .775 / math.cos(math.pi / 8); O = lambda k, z, q=1: (r_ * q * math.cos(math.pi / 8 + k * math.pi / 4), r_ * q * math.sin(math.pi / 8 + k * math.pi / 4), z); R8 = range(8)
    G.poly('dskt', [O(k, .782) for k in R8]); G.poly('dske', [O(k, .764) for k in R8][::-1]); [G.poly('dske', [O(k, .764), O(k + 1, .764), O(k + 1, .782), O(k, .782)]) for k in R8]
    [G.poly('labp', [O(k, .690, .93), O(k + 1, .690, .93), O(k + 1, .764, .93), O(k, .764, .93)]) for k in R8]
    for k in (0, 1, 3, 4, 5, 7): x, y, _ = O(k, 0, .88); G.cyl('labp', (x, y, .015), (x, y, .764), .025, n=18); G.cyl('white', (x, y, 0), (x, y, .03), .029, n=18)
    G.box('labp', -.24, .24, -.24, .24, .05, .74); G.box('rskirt', -.22, .22, -.22, .22, 0, .05); G.box('white', -.246, -.24, -.225, .225, .08, .72)
    G.poly('dske', [(x, y, .7826) for x, y in ((-.04, -.20), (.24, -.20), (.24, .20), (-.04, .20))]); G.poly('tapm', [(x, y, .7830) for x, y in ((-.025, -.185), (.225, -.185), (.225, .185), (-.025, .185))]); G.cyl('slot', (.10, 0, .7830), (.10, 0, .7834), .022, n=18)
    G.cyl('tapm', (-.10, 0, .782), (-.10, 0, .80), .024, n=18); G.tube('tapm', [(-.10, 0, .79), (-.10, 0, 1.00), (-.085, 0, 1.035), (-.045, 0, 1.052), (0, 0, 1.045), (.025, 0, 1.015), (.028, 0, .985)], .0095, 12)
    for y in (-.13, .13): G.cyl('tapm', (-.10, y, .782), (-.10, y, .845), .012, n=14); G.box('tapm', -.125, -.075, y - .007, y + .007, .845, .860)
def lab_stool(G):
    prof = [(.165, .455), (.172, .470), (.172, .485), (.160, .495), (.02, .492)]; [G.cyl('stl', (0, 0, a[1]), (0, 0, b[1]), a[0], b[0], n=36, caps=False) for a, b in zip(prof, prof[1:])]; G.cyl('stl', (0, 0, .4915), (0, 0, .492), .021, n=20); G.cyl('dske', (0, 0, .450), (0, 0, .4555), .10, .164, n=30)
    G.cyl('dske', (0, 0, .28), (0, 0, .45), .014, n=16); G.cyl('chrome', (0, 0, .10), (0, 0, .30), .024, n=20); G.tube('blk', [(0, 0, .435), (.09, .05, .425), (.13, .07, .420)], .006, 8)
    for k in range(5):
        a = 2 * math.pi * k / 5 + .3; c, t = math.cos(a), math.sin(a); G.tube('chrome', [(.018 * c, .018 * t, .135), (.13 * c, .13 * t, .115), (.215 * c, .215 * t, .075)], .0125, 10); G.cyl('chrome', (.215 * c, .215 * t, .078), (.215 * c, .215 * t, .050), .008, n=10); G.cyl('blk', (.215 * c - .018 * t, .215 * t + .018 * c, .025), (.215 * c + .018 * t, .215 * t - .018 * c, .025), .025, n=18)
lab_table(FUR['lab']); lab_stool(FUR['stool'])
for x in (22.13, 24.92):
    for y in (4.20, 1.78):
        PLACE.append(('lab', x, y, 0))
        for k in range(6): a = math.radians(90 + 60 * k + (0 if k % 3 == 0 else 0)); PLACE.append(('stool', x + .80 * math.cos(a), y + .80 * math.sin(a), 60 * k))
LBx('dskt', 18.55, 19.35, 1.55, 3.15, .755, .782); LBx('dske', 18.55, 19.35, 1.55, 3.15, .742, .755); LBx('labp', 18.62, 19.28, 1.62, 3.08, .68, .742); [LB.cyl('labp', (x, y, Z0 + .01), (x, y, Z0 + .70), .028, n=16) for x in (18.66, 19.24) for y in (1.66, 3.04)]   # طاولة المعلم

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
col = bpy.data.collections.new('F3_Rooms'); S.collection.children.link(col)
def into(o): S.collection.objects.unlink(o); col.objects.link(o); return o
into(RM.done()); into(LB.done()); proto = {k: into(g.done()) for k, g in FUR.items()}; used = set()
for k, x, y, a in PLACE:   # نسخ مرتبطة: تعديل طاولة واحدة يعدل الكل
    o = proto[k] if k not in used else bpy.data.objects.new(proto[k].name, proto[k].data)
    if k in used: col.objects.link(o)
    used.add(k); o.location = (x, y, Z0 + .003); o.rotation_euler[2] = math.radians(a)
# ================= الإضاءة والكاميرات =================
def area(n, x, y, z, e, sz, col=(1, .985, .97)): l = bpy.data.lights.new(n, 'AREA'); l.energy = e; l.size = sz; l.color = col; o = bpy.data.objects.new(n, l); o.location = (x, y, z); S.collection.objects.link(o); o.visible_glossy = False; o.visible_camera = False
for i, (x, y, z) in enumerate(LI): area('F3_L%02d' % i, x, y, z, 20 if y < NW else 26, .57)
for i, (x, y, e, c) in enumerate(RL): area('F3_R%02d' % i, x, y, Z0 + 2.45, e, .8, c)
area('F3_end', 8.8, cy(19.9), Z0 + HP - .05, 17, 1.2); area('F3_esc', *area_low, 14, .5, (1, .95, .98)); S.world = bpy.data.worlds.new('F3'); S.world.color = (.05, .05, .05); bg = S.world.node_tree.nodes.get('Background') if S.world.node_tree else None
if bg: bg.inputs[0].default_value = (.95, .97, 1, 1); bg.inputs[1].default_value = .35
def cam(n, loc, tgt, lens=17.9): c = bpy.data.cameras.new(n); o = bpy.data.objects.new(n, c); S.collection.objects.link(o); o.location = V(loc) + V((0, 0, Z0)); c.lens = lens; c.clip_start = .03; o.rotation_euler = (V(tgt) - V(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
S.camera = cam('F3_main', (24.2, 9.0, 1.55), (12, 8.4, 1.15)); cam('F3_east', (22.5, 8.4, 1.55), (34, 8.2, 1.2)); cam('F3_class', (8.8, 11.6, 1.55), (8.8, 30, 1.2)); cam('F3_class_south', (8.85, 36.6, 1.6), (8.75, 20, 1.15), 20)
for i, (x, y, z, e, sz) in enumerate(RLI): area('F3_C%03d' % i, x, y, z, e, sz)
for i, (x, y, z) in enumerate(SPOT):
    l = bpy.data.lights.new('F3_S%03d' % i, 'SPOT'); l.energy = 34; l.spot_size = math.radians(128); l.spot_blend = .35; l.shadow_soft_size = .04; l.color = (1, .985, .96); o = bpy.data.objects.new(l.name, l); o.location = (x, y, z); S.collection.objects.link(o); o.visible_glossy = False
cam('F3_lab', (18.35, 4.95, 1.62), (25.5, 2.2, .75), 15)
for n, rm in (('F3_room102', 102), ('F3_room103', 103), ('F3_room206', 206)):
    xi, y0, sg = ROOMP[rm]; cam(n, (xi + sg * .75, y0 + 6.35, 1.55), (xi + sg * 3.6, y0 + .4, 1.05), 15)
S.render.engine = 'CYCLES'; S.cycles.device = 'CPU'; S.cycles.samples = 64; S.cycles.use_denoising = True; S.cycles.max_bounces = 7; S.cycles.diffuse_bounces = 4; S.cycles.glossy_bounces = 4; S.cycles.transparent_max_bounces = 12; S.cycles.sample_clamp_indirect = 5
S.view_settings.view_transform = 'Standard'; S.view_settings.exposure = .30; S.render.resolution_x, S.render.resolution_y = 1280, 720
if __name__ == '__main__':
    for i in bpy.data.images:
        if i.source == 'FILE': i.filepath = '//tex/' + os.path.basename(i.filepath)
    bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=HERE + '/floor3.blend', compress=True); bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=HERE + '/floor3.blend', compress=True); print('F3 polys', sum(len(m.polygons) for m in bpy.data.meshes), 'lights', len(LI))
