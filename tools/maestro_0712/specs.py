"""The Noise 07.12 « מאסטרו קול » (chaîne de valeur) : למה האוזניים נסתמות במטוס ? Usage : python3 specs.py <dossier_images_15fps> > spec.json
Temps = t_voix_brute / 1,55 (voix atempo 1,55, sans coupe)."""
import json, sys, re
R = sys.argv[1]; D = 17.65
T = lambda r: round(r / 1.55, 3)
Y = lambda x: f'<span class=y>{x}</span>'
def big(x, n):
    sz = int(min(84, 430 / (n * .64))); return f'<div class=box style="font:900 {sz}px/1.1 H;padding:6px 24px">{x}</div>'
sub = lambda x: f'<div class=box style="font:900 30px/1.2 H">{x}</div>'
O = lambda t0, t1, pos, h, np=0: {'t0': t0, 't1': t1, 'pos': pos, 'html': h, 'np': np}
vis = lambda h: len(re.sub(r'<[^>]+>', '', h).replace(' ', '')) + 1
title = '<div class=pill style="background:#FFC24B;color:#140c04;font:900 27px/1.15 H">למה? ✈️ אוזניים במטוס</div>'
ov = [O(0, D, 'T', title, 1)]
W = [(0, f'{Y("למה")}'), (.32, f'{Y("האוזניים")}'), (1.0, f'{Y("נסתמות")}'), (1.48, f'{Y("במטוס")}? ✈️'),
     (2.56, f'בתוך {Y("האוזן")} 👂'), (3.68, f'{Y("צינור")} צר'), (4.8, f'{Y("משווה")}'), (5.32, f'את {Y("הלחץ")}'),
     (6.16, f'משני {Y("צדי")}'), (6.64, f'{Y("עור התוף")}'),
     (7.68, f'{Y("כשהמטוס")}'), (8.28, f'{Y("עולה")} או {Y("יורד")}'), (9.48, f'{Y("הלחץ")} משתנה'), (10.36, f'{Y("מהר")} מדי 💨'),
     (11.24, f'{Y("והצינור")}'), (11.76, f'לא {Y("מספיק")}'), (12.28, f'{Y("להגיב")} ⏱️'),
     (13.16, f'{Y("ההפתעה")} 😮'), (14.24, f'זו {Y("לא")} באמת'), (14.88, f'{Y("סתימה")} ❌'), (15.6, f'זה {Y("הפרש")}'), (16.44, f'{Y("לחץ")}! ⚖️'),
     (17.04, f'{Y("בליעה")} או'), (17.76, f'{Y("פיהוק")} 🥱'), (18.24, f'{Y("פותחים")}'), (18.8, f'את {Y("הצינור")}'), (19.44, f'{Y("והלחץ")}'), (20.0, f'{Y("מתאזן")} ✅'),
     (20.8, f'{Y("מתי")} הרגשתם'), (21.68, f'את {Y("זה")}? 🎤'), (22.08, f'{Y("כתבו")} לי 👇'),
     (22.88, f'{Y("שלחו")} 📩'), (23.24, f'למי {Y("שטס")}'), (23.8, f'{Y("בקרוב")} ✈️'),
     (24.8, f'{Y("מחר")}:'), (25.76, f'{Y("למה")} יש'), (26.44, f'{Y("הד")} בהרים? 🏔️')]
for i, (s0, h) in enumerate(W):
    t0 = T(s0); t1 = T(W[i + 1][0]) if i + 1 < len(W) else D
    ov.append(O(0 if i == 0 else t0, t1, 'M', big(h, vis(h)), 1 if i == 0 else 0))
B = [(.0, 2.5, f'{Y("למה")} האוזניים נסתמות במטוס?'),
     (2.56, 7.6, f'צינור צר {Y("משווה את הלחץ")} משני צדי עור התוף'),
     (7.68, 13.1, f'המטוס עולה או יורד: הלחץ משתנה {Y("מהר מדי")}'),
     (13.16, 16.95, f'{Y("ההפתעה")}: לא סתימה, אלא {Y("הפרש לחץ")}'),
     (17.04, 20.7, f'{Y("בליעה או פיהוק")} פותחים את הצינור'),
     (20.8, 22.85, f'מתי {Y("הרגשתם")} את זה? כתבו לי 👇')]
for a_, b_, h in B: ov.append(O(T(a_), T(b_), 'B', sub(h), 1 if a_ < .3 else 0))
ov.append(O(T(22.88), T(24.7), 'B', '<div class=pill style="background:#C792EA;color:#1a0f2a;font:900 25px/1.25 H">📩 שלחו למי שטס בקרוב</div>', 1))
ov.append(O(T(24.8), D, 'B', '<div class=pill style="background:#FFC24B;color:#140c04;font:900 25px/1.25 H">🎤 מחר: למה יש הד בהרים?</div>', 1))
hits = [0.02, T(13.16), T(17.04)]
spec = {'dur': D, 'fps': 30, 'clips': {'all': {'dir': R, 'fps': 15}}, 'flash': .25, 'novg': 0, 'vgmax': .3, 'hits': hits,
        'seg': [{'t0': 0, 't1': D, 'clip': 'all', 'off': 0, 'zoom': 0, 'speed': 1.0}], 'ov': ov}
print(json.dumps(spec, ensure_ascii=False))
