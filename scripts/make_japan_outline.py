"""日本の輪郭（SVG の path）を Natural Earth の国境データから作る。地図の部品 JapanFacilityMap.astro が使う。
使い方: python scripts/make_japan_outline.py <ne_50m_admin_0_countries.geojson>
出力: src/components/japan-outline.json（viewBox・path・投影の定数）
Natural Earth はパブリックドメイン（https://www.naturalearthdata.com/）。
"""
import json
import math
import sys
from pathlib import Path

LON0, LON1, LAT0, LAT1 = 128.6, 146.2, 30.8, 45.7  # 九州〜北海道（沖縄・離島は入れない）
LAT_C = 37.5
KX = math.cos(math.radians(LAT_C))
SCALE = 40  # 1 度あたりの px
PAD = 8
MIN_AREA = 2.0  # これより小さい島（px²）は省く
TOL = 0.6  # 線を間引く許容（px）


def proj(lon, lat):
    return ((lon - LON0) * KX * SCALE + PAD, (LAT1 - lat) * SCALE + PAD)


def dp(pts, tol):
    if len(pts) < 3:
        return pts
    (x0, y0), (x1, y1) = pts[0], pts[-1]
    dx, dy = x1 - x0, y1 - y0
    n = math.hypot(dx, dy) or 1e-9
    i, dmax = 0, -1.0
    for k in range(1, len(pts) - 1):
        d = abs(dy * (pts[k][0] - x0) - dx * (pts[k][1] - y0)) / n
        if d > dmax:
            i, dmax = k, d
    if dmax <= tol:
        return [pts[0], pts[-1]]
    return dp(pts[: i + 1], tol)[:-1] + dp(pts[i:], tol)


def area(pts):
    return abs(sum(pts[k][0] * pts[k - 1][1] - pts[k - 1][0] * pts[k][1] for k in range(len(pts)))) / 2


src = json.load(open(sys.argv[1], encoding='utf-8'))
jp = next(f for f in src['features'] if f['properties'].get('ADM0_A3') == 'JPN')
geom = jp['geometry']
polys = geom['coordinates'] if geom['type'] == 'MultiPolygon' else [geom['coordinates']]
parts = []
for poly in polys:
    ring = poly[0]
    lons = [p[0] for p in ring]
    lats = [p[1] for p in ring]
    if max(lons) < LON0 or min(lons) > LON1 or max(lats) < LAT0 or min(lats) > LAT1:
        continue
    pts = [proj(lon, lat) for lon, lat in ring]
    if area(pts) < MIN_AREA:
        continue
    # 閉じた輪郭は始点から最も遠い点で 2 つに分けて間引く
    far = max(range(len(pts)), key=lambda k: math.hypot(pts[k][0] - pts[0][0], pts[k][1] - pts[0][1]))
    pts = dp(pts[: far + 1], TOL)[:-1] + dp(pts[far:], TOL)
    if len(pts) < 4:
        continue
    parts.append('M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + 'Z')

w = (LON1 - LON0) * KX * SCALE + 2 * PAD
h = (LAT1 - LAT0) * SCALE + 2 * PAD
out = {
    'note': 'make_japan_outline.py で生成。Natural Earth 1:50m（パブリックドメイン）',
    'viewBox': [0, 0, round(w, 1), round(h, 1)],
    'proj': {'lon0': LON0, 'lat1': LAT1, 'kx': KX, 'scale': SCALE, 'pad': PAD},
    'path': ''.join(parts),
}
dst = Path(__file__).resolve().parent.parent / 'src' / 'components' / 'japan-outline.json'
dst.write_text(json.dumps(out, ensure_ascii=False), encoding='utf-8')
print(dst, len(parts), 'islands', len(out['path']), 'chars')
