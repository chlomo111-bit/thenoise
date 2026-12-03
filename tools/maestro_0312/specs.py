"""The Noise 03.12 « מאסטרו קול » (chaîne de valeur) : למה שרים יותר טוב במקלחת ? Usage : python3 specs.py <dossier_images_15fps> > spec.json
Temps = (t_voix_brute - 0,08)/1,35 (voix atempo 1,35)."""
import json, sys
R = sys.argv[1]; D = 15.2
T = lambda r: round((r - .08) / 1.35, 3)
Y = lambda x: f'<span class=y>{x}</span>'
def big(x, n):
    sz = int(min(84, 430 / (n * .64))); return f'<div class=box style="font:900 {sz}px/1.1 H;padding:6px 24px">{x}</div>'
sub = lambda x: f'<div class=box style="font:900 30px/1.2 H">{x}</div>'
O = lambda t0, t1, pos, h, np=0: {'t0': t0, 't1': t1, 'pos': pos, 'html': h, 'np': np}
title = '<div class=pill style="background:#FFC24B;color:#140c04;font:900 27px/1.15 H">למה? 🚿 שרים במקלחת</div>'
ov = [O(0, D, 'T', title, 1)]
W = [(.16, f'{Y("למה")}', 3), (.48, f'{Y("שרים")} יותר', 8), (1.04, f'{Y("טוב")}', 3), (1.16, f'{Y("במקלחת")}? 🚿', 9),
     (2.16, f'{Y("הקירות")}', 6), (2.64, f'{Y("מרוצפים")} 🧱', 9), (3.44, f'לא {Y("סופגים")}', 8), (4.32, f'את {Y("הקול")}', 6),
     (4.88, f'הם {Y("מחזירים")}', 9), (5.6, f'אותו {Y("אליכם")} 🔊', 11),
     (6.56, f'{Y("ההפתעה")} 😮', 9), (7.6, f'זה לא {Y("הקול")}', 9), (8.16, f'שלכם {Y("שהשתפר")}', 12),
     (9.52, f'זה {Y("החדר")}! 🏠', 8), (10.52, f'{Y("נותן")} לקול', 8), (11.32, f'{Y("עומק")}', 4), (11.76, f'ו{Y("חוזק")} 🔊', 7),
     (12.84, f'איזה {Y("שיר")}', 8), (13.6, f'{Y("במקלחת")}? 🎤', 9),
     (14.8, f'{Y("שלחו")} 📩', 6), (15.28, f'למי {Y("שמזייף")}', 9), (16.16, f'{Y("במקלחת")} 🚿', 9),
     (17.28, f'ביום {Y("ראשון")}:', 9), (18.48, f'למה {Y("שומעים")}', 10), (19.2, f'{Y("ים")} 🌊', 3), (19.52, f'{Y("בצדפה")}? 🐚', 8)]
for i, (s0, h, n) in enumerate(W):
    t0 = max(0, T(s0)); t1 = T(W[i + 1][0]) if i + 1 < len(W) else D
    ov.append(O(0 if i == 0 else t0, t1, 'M', big(h, n), 1 if i == 0 else 0))
B = [(.0, 2.1, f'{Y("למה")} שרים יותר טוב במקלחת?'),
     (2.16, 6.5, f'הקירות {Y("לא סופגים")} את הקול, הם {Y("מחזירים")} אותו אליכם'),
     (6.56, 9.5, f'ההפתעה: זה לא {Y("הקול")} שהשתפר'),
     (9.52, 12.8, f'זה {Y("החדר")}: הוא נותן לקול {Y("עומק וחוזק")}'),
     (12.84, 14.75, f'איזה {Y("שיר")} אתם שרים במקלחת? 👇')]
for a_, b_, h in B: ov.append(O(max(0, T(a_)), T(b_), 'B', sub(h), 1 if a_ < .3 else 0))
ov.append(O(T(14.8), T(17.2), 'B', '<div class=pill style="background:#C792EA;color:#1a0f2a;font:900 25px/1.25 H">📩 שלחו למי שמזייף במקלחת</div>', 1))
ov.append(O(T(17.28), D, 'B', '<div class=pill style="background:#FFC24B;color:#140c04;font:900 25px/1.25 H">🎤 ביום ראשון: למה שומעים ים בצדפה?</div>', 1))
hits = [0.02, T(6.56), T(9.52)]
spec = {'dur': D, 'fps': 30, 'clips': {'all': {'dir': R, 'fps': 15}}, 'flash': .25, 'novg': 0, 'vgmax': .3, 'hits': hits,
        'seg': [{'t0': 0, 't1': D, 'clip': 'all', 'off': 0, 'zoom': 0, 'speed': 1.0}], 'ov': ov}
print(json.dumps(spec, ensure_ascii=False))
