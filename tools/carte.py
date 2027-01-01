"""Carte de France en alvéoles, dessinée à la compilation."""
from math import cos, radians, sqrt, pi, sin

FR = [(2.4,51.05),(3.2,50.7),(4.2,50.0),(4.9,50.1),(5.8,49.5),(6.4,49.45),(7.4,49.15),(8.2,48.97),(7.6,48.0),(7.55,47.55),(6.9,47.3),(6.1,46.4),(6.8,46.4),(7.0,45.9),(6.8,45.2),(7.0,44.7),(6.95,44.3),(7.65,44.15),(7.5,43.78),(6.7,43.3),(6.1,43.05),(5.0,43.35),(4.1,43.5),(3.2,43.1),(3.15,42.45),(1.8,42.4),(0.7,42.75),(-0.5,42.8),(-1.75,43.35),(-1.25,44.6),(-1.1,45.6),(-1.2,46.2),(-2.1,46.9),(-2.5,47.3),(-4.3,47.8),(-4.75,48.35),(-3.3,48.85),(-1.5,48.65),(-1.6,49.2),(-1.85,49.7),(-1.25,49.65),(-1.1,49.35),(0.1,49.3),(0.2,49.7),(1.4,50.1),(1.6,50.85)]
CORSE = [(8.5,42.4),(9.35,43.05),(9.65,42.1),(9.25,41.35),(8.6,41.7)]
# nom, longitude, latitude, ancre de /zones-dintervention, décalage et alignement de l'étiquette
VILLES = [("Paris", 2.35, 48.86, "idf", 0, -21, "middle"), ("Strasbourg", 7.75, 48.58, "d67", -18, 5, "end"), ("Metz", 6.17, 49.12, "d57", 0, -21, "middle"), ("Nantes", -1.55, 47.22, "d44", 18, 5, "start"),
          ("Lyon", 4.84, 45.76, "d69", 18, 5, "start"), ("Bordeaux", -.58, 44.84, "d33", 18, 5, "start"), ("Toulouse", 1.44, 43.6, "d31", 0, -21, "middle"),
          ("Marseille", 5.37, 43.3, "d13", 0, -21, "middle"), ("Toulon", 5.93, 43.12, "d83", 4, 32, "middle"), ("Nice", 7.26, 43.7, "d06", 17, 18, "start")]
S, R = 58, 15.5
def xy(lo, la): return (lo + 5.3) * cos(radians(46.5)) * S + 12, (51.4 - la) * S + 12
def inside(p, poly):
    x, y = p; r = False
    for (a, b), (c, d) in zip(poly, poly[1:] + poly[:1]):
        if (b > y) != (d > y) and x < (c - a) * (y - b) / (d - b) + a: r = not r
    return r
def hexa(x, y, r): return "M" + "L".join(f"{x + r * sin(k * pi / 3):.1f} {y - r * cos(k * pi / 3):.1f}" for k in range(6)) + "z"

def carte(cls=""):
    polys = [[xy(*p) for p in q] for q in (FR, CORSE)]
    w, cells = R * sqrt(3), []
    for j in range(30):
        for i in range(24):
            c = (i * w + (j % 2) * w / 2, j * R * 1.5)
            if any(inside(c, q) for q in polys): cells.append(c)
    out, free = "", list(cells)
    for n, lo, la, a, dx, dy, an in VILLES:
        px, py = xy(lo, la)
        c = min(free, key=lambda q: (q[0] - px) ** 2 + (q[1] - py) ** 2); free.remove(c)
        out += f'<a href="/zones-dintervention#{a}" data-z="{a}" tabindex="-1"><path d="{hexa(*c, R - 1.5)}"/><text x="{c[0] + dx:.0f}" y="{c[1] + dy:.0f}" text-anchor="{an}">{n}</text></a>'
    fond = "".join(hexa(*c, R - 1.5) for c in free)
    W = max(c[0] for c in cells) + 48; H = max(c[1] for c in cells) + 20
    return f'<svg class="zmap {cls}" viewBox="0 0 {W:.0f} {H:.0f}" aria-hidden="true"><path class="zf" d="{fond}"/>{out}</svg>'
