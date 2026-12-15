import os

TEXT = """ONE FORMULA, SAME FACE — paste both locks verbatim; change only slots.
FACE (Mira Vale, 32): oval face, wide-set hazel almond eyes, straight thick brows, small straight nose, fuller lower lip, mole left cheek, freckles, centre-parted dark jaw-length bob.
STYLE+LIGHT: 35mm editorial photo, muted teal-amber palette, fine grain, soft contrast; warm key upper-left 45°, faint amber rim right, no flash/filter.
TEMPLATE: [FACE]+[STYLE+LIGHT], {scene=cafe window} {pose=seated, eyes to camera} {wardrobe=cream knit} {camera=85mm eye-level}. Negative: new person, moved mole, plastic skin, harsh shadow.
SCENES (same locks): 1 cafe window, cream knit, cup in hand. 2 rainy bookshop door, olive coat, umbrella. 3 rooftop dusk, black blazer, city behind.
CHECK — reroll on any fail: mole left cheek; eye spacing/brows/hairline unchanged; key upper-left; no neon/cold palette creep; eyes/hands clean, skin real.
Reuse: swap FACE only; keep the rest."""

assert 1 <= len(TEXT) <= 1000, len(TEXT)

try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
except OSError:
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)
print(len(TEXT))
