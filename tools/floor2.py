# يحوّل صفحة الطابق الثاني (ملف واحد فيه كل شيء) إلى ملفات خفيفة للموقع: floor2.js و assets/f2/
# الاستخدام: python3 tools/floor2.py مسار/second-floor.html
# بعدها غيّر رقم VER في index.html. النسخ اللي آخرها -m للأجهزة الضعيفة.
import base64, io, json, os, re, sys
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
src = open(sys.argv[1], encoding='utf8').read()
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
dst = os.path.join(out, 'assets', 'f2')
os.makedirs(dst, exist_ok=True)
for f in os.listdir(dst): os.remove(os.path.join(dst, f))
total = 0

def put(name, data):
    global total
    total += len(data)
    open(os.path.join(dst, name), 'wb').write(data)

def img(name, raw, ext, half, cap=0):
    """يحفظ الصورة ونسختها الخفيفة. half: نص المقاس في الخفيفة"""
    im = Image.open(io.BytesIO(raw)).convert('RGB')
    if cap and max(im.size) > cap:
        k = cap / max(im.size)
        im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
        b = io.BytesIO(); im.save(b, 'WEBP', quality=90, method=6); raw = b.getvalue()
    put(f'{name}.{ext}', raw)
    if half:
        b = io.BytesIO()
        im.resize((max(1, im.width // 2), max(1, im.height // 2)), Image.LANCZOS).save(b, 'JPEG' if ext == 'jpg' else 'WEBP', quality=88)
        put(f'{name}-m.{ext}', b.getvalue())
    return 1 if half else 0

un = lambda s: base64.b64decode(s.split(',', 1)[1])
names = dict(OD='head', OE='sec', OC='kit', OA='act', OD5='dep', OLB='lab', OKL='cls', OWC='wc', OWS='ws', OPC='pc')
meta = {}
for m in re.finditer(r'^const (O[A-Z0-9]+)=([\[{]+"meta.*);$', src, re.M):
    o = json.loads(m[2])
    rooms = o if isinstance(o, list) else [o]
    res = []
    for i, r in enumerate(rooms):
        n = names[m[1]] + (str(i) if len(rooms) > 1 else '')
        put(n + '.bin', base64.b64decode(r.pop('geo')))
        t = {}
        for k, v in r['tex'].items():
            # خرائط الإضاءة وخامات الأرضية تنزل نص المقاس في النسخة الخفيفة، والصور اللي فيها كلام تبقى كاملة
            half = k.startswith('lm') or k == 'pair' or k in ('tile', 'quiltK', 'quiltB', 'quiltN', 'walnut') and Image.open(io.BytesIO(un(v))).width >= 1024 or n == 'head' and k == 'atlas'
            t[k] = [n + '_' + k + '.webp', img(n + '_' + k, un(v), 'webp', half, 2048 if k.startswith('lm') else 0)]
        r['tex'] = t
        res.append(r)
    meta[m[1]] = res if isinstance(o, list) else res[0]
assert set(meta) == set(names), set(names) ^ set(meta)
meta['UV'] = json.loads(re.search(r"^const UV=(\{.*?\}), PHOTO=", src, re.M)[1])
meta['ORDER'] = json.loads(re.search(r'^const DEF=(\[.*?\]);', src, re.M)[1].replace("'", '"'))
photo = un(re.search(r"PHOTO='(data:image/jpeg[^']+)'", src)[1])
ext_ = un(re.search(r"load\('(data:image/webp[^']+)'", src)[1])
meta['PHOTO'] = ['photos.jpg', img('photos', photo, 'jpg', True)]
meta['EXT'] = ['ext.webp', img('ext', ext_, 'webp', True)]
# أماكن الغرف: من سطور تركيبها في الصفحة نفسها
at = {}
for var, x, y in re.findall(r'(\w+)\.load\(\1\.eyeU,([\d.]+),([\d.]+)\)', src): at.setdefault(var, []).append([float(x), float(y)])
seq = [at['o'][0], at['o2'][0]] + at['q']
meta['AT'] = dict(zip(['OD', 'OE', 'OC', 'OA', 'OD5', 'OLB', 'OWC', 'OWS', 'OPC'], seq))
assert len(seq) == 9
put('meta.json', json.dumps(meta, separators=(',', ':')).encode())

js = src[src.index('window.makeFloor2') - 0:]
js = js[:js.index('</script>')]
def sub(a, b, n=1):
    global js
    assert js.count(a) == n, (a, js.count(a))
    js = js.replace(a, b)
# الملفات تنفك برا، والصور تتحمل من F2IO (في index.html)
sub('inflate(b64(D.geo),D.meta.raw).buffer', 'D.buf')
sub('K.inflate(K.b64(D.geo),M.raw).buffer', 'D.buf')
a = js.index('const tex=(src,o)=>new Promise('); b = js.index('\n', a)
js = js[:a] + 'const tex=(src,o)=>window.F2IO.tex(src,o);' + js[b:]
open(os.path.join(out, 'floor2.js'), 'w', encoding='utf8').write('// الطابق الثاني. الملف يطلع من tools/floor2.py، لا تعدله بيدك\n' + js.strip() + '\n')
print('assets/f2: %.1f MB, floor2.js: %d KB, %s' % (total / 1e6, len(js.encode()) / 1024, meta['AT']))
