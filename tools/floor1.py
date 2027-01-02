# يحوّل صفحة سيب الدور الأول (مجلد فيه index.html و floor1.js وصورها) إلى ملفات الموقع: floor1.js و assets/f1/
#   python3 tools/floor1.py مجلد_الصفحة
# بعدها غيّر VER في index.html
import io, json, os, re, sys
from PIL import Image, ImageFilter
src, root = sys.argv[1], os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
out = os.path.join(root, 'assets', 'f1'); os.makedirs(out, exist_ok=True)
page = open(os.path.join(src, 'index.html'), encoding='utf8').read()
uv = json.loads(re.search(r'const UV=(\{.*?\}), PHOTO=', page, re.S)[1])
json.dump(uv, open(os.path.join(out, 'uv.json'), 'w'), separators=(',', ':'))
# لوحة «المعلم المتميز»: صورة المعلم واسمه مموهين لين يجي الإذن بنشرهم. احذف الاسمين من القائمة بعد الإذن
HIDE = ['b1_m', 'b4_m']
BOX = [(.10, .335, .46, .63), (.07, .63, .49, .765)]
ims = {n: Image.open(os.path.join(src, n + '.webp')) for n in ['photos1', 'photos2', 'photos3', 'photos4', 'ext_sheet', 'gr', 'wood']}
ims = {n: i.convert('RGBA' if i.mode in ('RGBA', 'LA', 'PA') else 'RGB') for n, i in ims.items()}
for k in HIDE:
    u = uv[k]; im = ims['photos%d' % ((u[4] if len(u) > 4 else 0) + 1)]; W, H = im.size
    x, y, w, h = u[0] * W, u[1] * H, (u[2] - u[0]) * W, (u[3] - u[1]) * H
    for b in BOX:
        q = tuple(int(round(v)) for v in (x + b[0] * w, y + b[1] * h, x + b[2] * w, y + b[3] * h))
        c = im.crop(q); s = c.resize((5, 6), Image.BOX).resize(c.size, Image.BICUBIC); im.paste(s, q)
total = 0
for n, im in ims.items():
    full = os.path.join(out, n + '.webp')
    im.save(full, 'WEBP', quality=86, method=6)
    im.resize((im.width // 2, im.height // 2), Image.LANCZOS).save(os.path.join(out, n + '-m.webp'), 'WEBP', quality=84, method=6)
    total += os.path.getsize(full)
js = open(os.path.join(src, 'floor1.js'), encoding='utf8').read()
# أسماء الخامات العامة لحالها، عشان ما تتعارض مع الدور الثاني لو كان محمّل
for a, b in [('window.EXTEX', 'window.F1X.ext'), ('window.GRTEX', 'window.F1X.gr'), ('window.WDTEX', 'window.F1X.wd'), ('window.XT', 'window.F1X.xt')]:
    assert a in js, a
    js = js.replace(a, b)
env = re.search(r'window\.ENVC=`.*?`;', page, re.S)[0]
js = js.replace('window.ENVC', 'window.F1ENV')
js = '// سيب الدور الأول. الملف يطلع من tools/floor1.py، لا تعدله بيدك\nwindow.F1SITE=true;\n' + env.replace('window.ENVC', 'window.F1ENV') + '\n' + js.strip() + '\n'
open(os.path.join(root, 'floor1.js'), 'w', encoding='utf8').write(js)
print('assets/f1: %.1f MB, floor1.js: %d KB' % (total / 1e6, len(js.encode()) / 1024))
