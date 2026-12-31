# يجمع: مكتبة الجناح + الحمامين + العيادة + التدريب + الممر
import os
H0=globals().get('HERE') or os.path.dirname(os.path.abspath(__file__));HERE=H0
for f_ in('office.py','v10_a.py','v10_b.py','v10_c.py'):
    p_=H0+'/'+f_
    if os.path.exists(p_): exec(compile(open(p_,encoding='utf8').read(),f_,'exec'),globals())
