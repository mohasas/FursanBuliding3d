# يحوّل النسخة القديمة (كل شيء مدموج داخل index.html و inside.js) إلى ملفات صغيرة في assets/
# التشغيل:  python tools/split.py index_old.html inside_old.js     (يحتاج: pip install pillow numpy)
# بعدها غيّر رقم VER في index.html عشان المتصفح ما يعرض نسخة قديمة.
import re, sys, os, io, json, base64, zlib
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image, ImageFile
ImageFile.MAXBLOCK = 2 ** 25
Image.MAX_IMAGE_PIXELS = None
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
os.makedirs(os.path.join(OUT, 'th'), exist_ok=True)


def save(n, b):
    open(os.path.join(OUT, n), 'wb').write(b)
    print('%-22s %8d' % (n, len(b)))


def pic(b): return Image.open(io.BytesIO(b)).convert('RGB')


def light(n, b, full, half):
    """خريطة إضاءة أو أطلس: نسخة كاملة، ونسخة -m بنصف المقاس للأجهزة الخفيفة"""
    im = pic(b)
    for suf, q, m in (('', full, im), ('-m', half, im.resize((im.width // 2, im.height // 2), Image.LANCZOS))):
        o = io.BytesIO(); m.save(o, 'WEBP', quality=q, method=6); save(n + suf + '.webp', o.getvalue())


def detail(n, b):
    """خامات التفاصيل فيها بيانات سطح في الأحمر والأخضر، فتبقى مثل ما هي، ونسخة -m للكبيرة منها"""
    save(n + '.jpg', b); im = pic(b)
    if im.width > 512:
        o = io.BytesIO(); im.resize((512, 512), Image.LANCZOS).save(o, 'JPEG', quality=80, subsampling=0, optimize=True); save(n + '-m.jpg', o.getvalue())


# ---------- المجسم: نفس الأرقام بالضبط، بترتيب ينضغط أحسن
def planes16(q):
    d = np.diff(q, axis=0, prepend=np.zeros((1, q.shape[1]), np.uint16)).T.astype(np.uint16).tobytes()
    d = np.frombuffer(d, np.uint8); return d[::2].tobytes() + d[1::2].tobytes()


def planes8(q):
    return np.diff(q, axis=0, prepend=np.zeros((1, q.shape[1]), np.uint8)).T.astype(np.uint8).tobytes()


def geo(n, b):
    z = zlib.decompress(b, -15); k = int.from_bytes(z[:4], 'little'); h = json.loads(z[4:4 + k]); off = h.pop('off')
    out = []; h['sec'] = []
    for s in [x for x in h if x in off or 'leaf_' + x in off]:
        a = off[s]; b = z[a[0]:a[0] + a[1]]; h['sec'].append(s); es = []
        for e in h[s]:
            v, i = e['v'], e['i']; r = {'n': e['n'], 'v': v, 'i': i}
            out.append(planes16(np.frombuffer(b, np.uint16, v * 3, e['p']).reshape(-1, 3)))
            out.append(np.frombuffer(b, np.uint8, v * 3, e['m']).reshape(-1, 3).T.tobytes())
            if 'u' in e: r['u'] = 1; out.append(planes16(np.frombuffer(b, np.uint16, v * 2, e['u']).reshape(-1, 2)))
            if 'c' in e: r['c'] = 1; out.append(planes8(np.frombuffer(b, np.uint8, v * 4, e['c']).reshape(-1, 4)))
            d = np.diff(np.frombuffer(b, np.uint32, i, e['x']), prepend=np.uint32(0)).astype(np.int32)
            out.append(((d << 1) ^ (d >> 31)).astype(np.uint32).view(np.uint8).reshape(-1, 4).T.tobytes()); es.append(r)
        h[s] = es
    j = json.dumps(h, ensure_ascii=False, separators=(',', ':')).encode()
    c = zlib.compressobj(9, zlib.DEFLATED, -15); save(n, c.compress(len(j).to_bytes(4, 'little') + j + b''.join(out)) + c.flush())


page = open(sys.argv[1], encoding='utf8').read(); ins = open(sys.argv[2], encoding='utf8').read()
b64 = base64.b64decode
D = {m[1]: b64(m[2]) for m in re.finditer(r'<script type="text/plain" id="d-(\w+)">([^<]*)', page)}
I = {k: b64(v) for k, v in json.loads(ins[ins.index('{'):ins.rindex('}') + 1]).items()}
obj = lambda n: {k: b64(v) for k, v in json.loads(re.search(r'window\.%s=(\{.*?\});' % n, page)[1]).items()}
TH, FL, TEX = obj('TH'), obj('FL'), obj('TEX')
with ThreadPoolExecutor(4) as ex:
    F = [ex.submit(geo, 'out.bin', D['geo']), ex.submit(geo, 'in.bin', I['geo'])]
    for k in ('dayA', 'dayB'): F.append(ex.submit(light, k, D[k], 80, 86))
    for k in ('nlA', 'nlB'): F.append(ex.submit(light, k, D[k], 84, 86))
    for k in ('dayC', 'nlC', 'dayD'): F.append(ex.submit(light, k, I[k], 84, 86))
    F.append(ex.submit(light, 't_atlas', I['t_atlas'], 84, 86))
    for k in I:
        if k.startswith('t_') and k not in ('t_atlas', 't_mask'): F.append(ex.submit(light, k, I[k], 85, 86))
    for k in TEX: F.append(ex.submit(detail, k, TEX[k]))
    [f.result() for f in F]
save('t_mask.png', I['t_mask'])
for k in FL: save(k + '.png', FL[k])
for k in TH: save('th/' + k + '.jpg', TH[k])
