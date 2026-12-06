"""The Noise 06.12 « מאסטרו קול » (chaîne de valeur) : למה שומעים ים בצדפה ? Usage : python3 specs.py <dossier_images_15fps> > spec.json
Temps = t_voix_brute / 1,38 (voix atempo 1,38, sans coupe)."""
import json, sys, re
R = sys.argv[1]; D = 15.45
T = lambda r: round(r / 1.38, 3)
Y = lambda x: f'<span class=y>{x}</span>'
def big(x, n):
    sz = int(min(84, 430 / (n * .64))); return f'<div class=box style="font:900 {sz}px/1.1 H;padding:6px 24px">{x}</div>'
sub = lambda x: f'<div class=box style="font:900 30px/1.2 H">{x}</div>'
O = lambda t0, t1, pos, h, np=0: {'t0': t0, 't1': t1, 'pos': pos, 'html': h, 'np': np}
vis = lambda h: len(re.sub(r'<[^>]+>', '', h).replace(' ', '')) + 1
title = '<div class=pill style="background:#FFC24B;color:#140c04;font:900 27px/1.15 H">למה? 🐚 ים בצדפה</div>'
ov = [O(0, D, 'T', title, 1)]
W = [(0, f'{Y("למה")}'), (.24, f'{Y("שומעים")}'), (.64, f'{Y("ים")} 🌊'), (.96, f'{Y("בצדפה")}? 🐚'),
     (1.92, f'{Y("אין")} שם'), (2.48, f'{Y("ים")}! ❌'), (3.04, f'{Y("הצדפה")} רק'), (3.76, f'{Y("מחזקת")}'), (4.36, f'את {Y("הרעש")}'),
     (4.75, f'{Y("שסביבכם")} 🔊'), (5.76, f'{Y("ההפתעה")} 😮'), (6.92, f'גם {Y("כוס")}'), (7.44, f'{Y("ריקה")} 🥤'), (7.92, f'עושה את {Y("זה")}!'),
     (8.8, f'{Y("שימו")} אותה'), (9.36, f'על {Y("האוזן")} 👂'), (10.12, f'ותשמעו {Y("ים")}'),
     (11.28, f'ובחדר {Y("שקט")}'), (12.32, f'{Y("לגמרי")}'), (13.12, f'לא {Y("תשמעו")}'), (13.68, f'{Y("כלום")} 🔇'),
     (14.4, f'מה {Y("שמעתם")}? 🎤'), (15.28, f'{Y("כתבו")} לי 👇'),
     (16.04, f'{Y("שלחו")} 📩'), (16.28, f'למי {Y("שמאמין")}'), (17.04, f'שזה {Y("הים")} 🌊'),
     (18.08, f'{Y("מחר")}:'), (18.96, f'{Y("למה")}'), (19.24, f'{Y("האוזניים")}'), (19.96, f'{Y("נסתמות")}'), (20.4, f'{Y("במטוס")}? ✈️')]
for i, (s0, h) in enumerate(W):
    t0 = T(s0); t1 = T(W[i + 1][0]) if i + 1 < len(W) else D
    ov.append(O(0 if i == 0 else t0, t1, 'M', big(h, vis(h)), 1 if i == 0 else 0))
B = [(.0, 3.0, f'{Y("למה")} שומעים {Y("ים")} בצדפה?'),
     (3.04, 5.7, f'אין שם ים: היא רק {Y("מחזקת")} את {Y("הרעש")} שסביבכם'),
     (5.76, 8.7, f'גם {Y("כוס ריקה")} עושה את זה!'),
     (8.8, 11.2, f'כוס על האוזן, ו{Y("תשמעו ים")}'),
     (11.28, 14.2, f'בחדר {Y("שקט לגמרי")}: כלום'),
     (14.4, 15.95, f'מה {Y("שמעתם")}? כתבו לי 👇')]
for a_, b_, h in B: ov.append(O(T(a_), T(b_), 'B', sub(h), 1 if a_ < .3 else 0))
ov.append(O(T(16.04), T(18.05), 'B', '<div class=pill style="background:#C792EA;color:#1a0f2a;font:900 25px/1.25 H">📩 שלחו למי שמאמין שזה הים</div>', 1))
ov.append(O(T(18.08), D, 'B', '<div class=pill style="background:#FFC24B;color:#140c04;font:900 25px/1.25 H">🎤 מחר: למה האוזניים נסתמות במטוס?</div>', 1))
hits = [0.02, T(2.48), T(5.76)]
spec = {'dur': D, 'fps': 30, 'clips': {'all': {'dir': R, 'fps': 15}}, 'flash': .25, 'novg': 0, 'vgmax': .3, 'hits': hits,
        'seg': [{'t0': 0, 't1': D, 'clip': 'all', 'off': 0, 'zoom': 0, 'speed': 1.0}], 'ov': ov}
print(json.dumps(spec, ensure_ascii=False))
