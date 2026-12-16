"""トップページの絵：イオンが表面から入り、反跳原子の枝を広げるカスケード（TRIM の飛跡図ふう）。
乱数の種を固定しているので、何度回しても同じ SVG になる。色は currentColor と CSS 変数で、明暗の表示に合わせる。"""
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "src" / "assets" / "cascade.svg"
W, H = 640, 400
SURF = 70  # 表面の x
rng = random.Random(7)

paths, vac, inter = [], [], []


def walk(x, y, ang, energy, depth, ion=False):
    pts = [(x, y)]
    while energy > 4 and x < W - 10 and 10 < y < H - 10 and (ion or x > SURF):
        step = (10 + energy * 0.04) * (1.0 if ion else 1.1)
        ang += rng.gauss(0, 0.05 if ion else 0.30)
        x, y = x + step * math.cos(ang), y + step * math.sin(ang)
        pts.append((x, y))
        energy -= 4.5 if ion else 2.6
        chance = (0.22 if ion else 0.20) * (1 if depth < 4 else 0)
        if rng.random() < chance and energy > 10:
            vac.append((x, y))
            give = energy * rng.uniform(0.3, 0.6) * (0.7 if ion else 1)
            sub = ang + rng.choice([-1, 1]) * rng.uniform(0.5, 1.4)
            walk(x, y, sub, give, depth + 1)
            energy -= give * 0.4
    if x > SURF + 4:
        inter.append((x, y))
    paths.append((pts, ion, depth))


walk(SURF - 60, H * 0.42, 0.06, 260, 0, ion=True)


def d(pts):
    return "M" + " L".join(f"{px:.1f},{py:.1f}" for px, py in pts)


svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" class="rd-cascade" role="img" '
       'aria-label="イオンが標的の表面から入り、はじき出した原子が枝分かれして連鎖する様子（カスケード）の模式図">']
svg.append(f'<rect x="{SURF}" y="0" width="{W - SURF}" height="{H}" class="rd-target"/>')
svg.append(f'<line x1="{SURF}" y1="0" x2="{SURF}" y2="{H}" class="rd-surface"/>')
for pts, ion, depth in sorted(paths, key=lambda p: -p[2]):
    cls = "rd-ion" if ion else f"rd-recoil rd-g{min(depth, 3)}"
    svg.append(f'<path d="{d(pts)}" class="{cls}" pathLength="1"/>')
for x, y in vac:
    svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.2" class="rd-vac"/>')
for x, y in inter:
    svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.4" class="rd-int"/>')
svg.append("</svg>")
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text("\n".join(svg), encoding="utf-8")
print(f"{OUT.name}: 枝 {len(paths)} 本・空孔 {len(vac)}・格子間 {len(inter)}")
