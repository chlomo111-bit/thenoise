"""The Noise 01.12 « מאסטרו קול » (chaîne de valeur) : למה שיר נתקע בראש ? Usage : python3 specs.py <dossier_images_15fps> > spec.json
Temps = (t_scribe - 0.08)/1.38 (voix atempo 1,38)."""
import json, sys
R = sys.argv[1]; D = 14.9
T = lambda r: round((r - .08) / 1.38, 3)
Y = lambda x: f'<span class=y>{x}</span>'
def big(x, n):
    sz = int(min(84, 430 / (n * .64))); return f'<div class=box style="font:900 {sz}px/1.1 H;padding:6px 24px">{x}</div>'
sub = lambda x: f'<div class=box style="font:900 30px/1.2 H">{x}</div>'
O = lambda t0, t1, pos, h, np=0: {'t0': t0, 't1': t1, 'pos': pos, 'html': h, 'np': np}
title = '<div class=pill style="background:#FFC24B;color:#140c04;font:900 27px/1.15 H">למה? 🎵 שיר נתקע בראש</div>'
ov = [O(0, D, 'T', title, 1)]
W = [(.22, f'{Y("למה")}', 3), (.6, f'{Y("שיר")}', 3), (.82, f'{Y("נתקע")}', 4), (1.16, f'לנו {Y("בראש")}? 🎵', 9),
     (2.16, f'{Y("אחת")} הסיבות', 10), (2.76, f'הכי {Y("נפוצות")}', 9), (3.92, f'{Y("שמעתם")} אותו', 10), (4.48, f'לא {Y("מזמן")} 🎧', 8),
     (5.34, f'ועכשיו {Y("ההפתעה")} 😮', 13), (6.56, f'זה {Y("קורה")}', 7), (7.02, f'{Y("דווקא")}', 5), (7.52, f'כשה{Y("ראש")}', 6), (8.14, f'לא {Y("עסוק")}', 7),
     (8.98, f'{Y("משעמם")}', 5), (9.94, f'{Y("הולכים")} 🚶', 8), (10.76, f'לא {Y("חושבים")}', 9), (11.34, f'על {Y("כלום")}', 7),
     (11.98, f'והשיר {Y("חוזר")} 🔁', 11), (13.22, f'איזה {Y("שיר")}', 7), (13.64, f'{Y("תקוע")} לכם', 8), (14.14, f'{Y("עכשיו")}? 🎶', 8),
     (14.82, f'{Y("כתבו")} לי 👇', 8), (15.52, f'{Y("שלחו")} 📩', 6), (15.82, f'למי {Y("שיש לו")}', 9), (16.42, f'שיר {Y("תקוע")}', 8), (17.06, f'כל {Y("היום")}', 7),
     (17.94, f'{Y("מחר")}:', 4), (18.8, f'למה {Y("הקול")}', 8), (19.52, f'שלנו {Y("נסדק")}? 🎤', 11)]
for i, (s0, h, n) in enumerate(W):
    t0 = max(0, T(s0)); t1 = T(W[i + 1][0]) if i + 1 < len(W) else D
    ov.append(O(0 if i == 0 else t0, t1, 'M', big(h, n), 1 if i == 0 else 0))
B = [(.22, 1.9, f'{Y("למה")} שיר נתקע לנו בראש?'),
     (2.16, 5.1, f'אחת הסיבות הכי נפוצות: {Y("שמעתם אותו לא מזמן")}'),
     (5.34, 8.8, f'ההפתעה: זה קורה דווקא כשהראש {Y("לא עסוק")}'),
     (8.98, 12.9, f'משעמם, הולכים, לא חושבים על כלום – {Y("והשיר חוזר")}'),
     (13.22, 14.7, f'איזה שיר {Y("תקוע")} לכם עכשיו? 👇')]
for a_, b_, h in B: ov.append(O(max(0, T(a_)), T(b_), 'B', sub(h), 1 if a_ < .3 else 0))
ov.append(O(T(15.52), T(17.8), 'B', '<div class=pill style="background:#C792EA;color:#1a0f2a;font:900 25px/1.25 H">📩 שלחו למי שיש לו שיר תקוע כל היום</div>', 1))
ov.append(O(T(17.94), D, 'B', '<div class=pill style="background:#FFC24B;color:#140c04;font:900 25px/1.25 H">🎤 מחר: למה הקול שלנו נסדק?</div>', 1))
hits = [0.02, T(5.34), T(11.98)]
spec = {'dur': D, 'fps': 30, 'clips': {'all': {'dir': R, 'fps': 15}}, 'flash': .25, 'novg': 0, 'vgmax': .3, 'hits': hits,
        'seg': [{'t0': 0, 't1': D, 'clip': 'all', 'off': 0, 'zoom': 0, 'speed': 1.0}], 'ov': ov}
print(json.dumps(spec, ensure_ascii=False))
