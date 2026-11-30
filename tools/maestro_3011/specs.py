"""The Noise 30.11 « מאסטרו קול » (chaîne de valeur) : מה אם אפשר לצעוק חזק כמו מטוס ממריא ? Usage : python3 specs.py <dossier_images_15fps> > spec.json
Temps = (t_scribe - 0.08)/1.38 (voix atempo 1,38)."""
import json, sys
R = sys.argv[1]; D = 19.6
T = lambda r: round((r - .08) / 1.38, 3)
Y = lambda x: f'<span class=y>{x}</span>'
L = lambda x: f'<bdi dir=ltr>{x}</bdi>'
def big(x, n):
    sz = int(min(84, 430 / (n * .64))); return f'<div class=box style="font:900 {sz}px/1.1 H;padding:6px 24px">{x}</div>'
sub = lambda x: f'<div class=box style="font:900 30px/1.2 H">{x}</div>'
O = lambda t0, t1, pos, h, np=0: {'t0': t0, 't1': t1, 'pos': pos, 'html': h, 'np': np}
title = '<div class=pill style="background:#FFC24B;color:#140c04;font:900 27px/1.15 H">מה אם? 📢 צועקים כמו מטוס</div>'
ov = [O(0, D, 'T', title, 1)]
W = [(.14, f'{Y("מה אם")}', 5), (.4, f'אפשר {Y("לצעוק")}', 10), (1.2, f'{Y("חזק")} כמו', 8), (1.92, f'{Y("מטוס")} ממריא? ✈️', 12),
     (3.28, f'בשנת {Y(L("2026"))}', 9), (4.98, f'{Y("גינס")} רשמו', 9), (5.7, f'שיא {Y("צעקה")}', 8), (6.8, f'{Y(L("122.4"))}', 5),
     (8.5, f'{Y("דציבלים")}! 🔊', 10), (9.48, f'ועכשיו {Y("ההפתעה")} 😮', 13), (10.92, f'זו לא {Y("צרחה")}', 9), (11.58, f'{Y("ארוכה")}', 5),
     (12.42, f'זו {Y("מילה אחת")}', 11), (14.18, f'{Y("שנצעקה")}', 6), (14.7, f'באולפן {Y("רדיו")} 🎙️', 12), (15.54, f'{Y("ונמדדה")}', 6),
     (16.38, f'מהנדס {Y("אקוסטיקה")}', 15), (17.7, f'ודרך {Y("אגב")}', 8), (18.62, f'קול של {Y("שיחה")}', 10), (19.58, f'{Y(L("50"))} דציבלים', 11),
     (21.34, f'איזו {Y("מילה")}', 8), (21.8, f'הייתם {Y("צועקים")}?', 12), (22.86, f'{Y("שלחו")} 📩', 6), (23.2, f'למי {Y("שצועק")}', 9),
     (24.0, f'על {Y("כולם")}', 7), (24.66, f'{Y("מחר")}:', 4), (25.44, f'למה {Y("שיר")}', 7), (26.06, f'נתקע {Y("בראש")}? 🎵', 10)]
for i, (s0, h, n) in enumerate(W):
    t0 = max(0, T(s0)); t1 = T(W[i + 1][0]) if i + 1 < len(W) else D
    ov.append(O(0 if i == 0 else t0, t1, 'M', big(h, n), 1 if i == 0 else 0))
B = [(.14, 2.8, f'מה אם אפשר לצעוק {Y("חזק")} כמו {Y("מטוס")} ממריא?'),
     (3.28, 9.2, f'בשנת {L("2026")} גינס רשמו שיא צעקה: {Y(L("122.4"))} דציבלים'),
     (10.92, 14.1, f'זו לא צרחה ארוכה: {Y("מילה אחת")} קצרה'),
     (14.18, 17.3, f'שנצעקה באולפן רדיו ונמדדה על ידי {Y("מהנדס אקוסטיקה")}'),
     (17.7, 21.0, f'קול של שיחה? {Y("בערך 50")} דציבלים'),
     (21.34, 22.6, f'איזו {Y("מילה")} הייתם צועקים? 👇')]
for a_, b_, h in B: ov.append(O(max(0, T(a_)), T(b_), 'B', sub(h), 1 if a_ < .2 else 0))
ov.append(O(T(22.86), T(24.5), 'B', '<div class=pill style="background:#C792EA;color:#1a0f2a;font:900 25px/1.25 H">📩 שלחו למי שצועק על כולם</div>', 1))
ov.append(O(T(24.66), D, 'B', '<div class=pill style="background:#FFC24B;color:#140c04;font:900 25px/1.25 H">🎤 מחר: למה שיר נתקע בראש?</div>', 1))
hits = [0.02, T(8.5), T(12.42)]
spec = {'dur': D, 'fps': 30, 'clips': {'all': {'dir': R, 'fps': 15}}, 'flash': .25, 'novg': 0, 'vgmax': .3, 'hits': hits,
        'seg': [{'t0': 0, 't1': D, 'clip': 'all', 'off': 0, 'zoom': 0, 'speed': 1.0}], 'ov': ov}
print(json.dumps(spec, ensure_ascii=False))
