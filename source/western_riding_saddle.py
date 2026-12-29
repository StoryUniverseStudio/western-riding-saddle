"""Where every part of the western riding saddle goes. Imported by build.py.

A place on it is (x, a, h): x towards the horse's head, a measured outwards along the horse's back from the spine, and h above it. `western-saddle/source/western_saddle.py` turns those into positions. Everything is in metres.
"""
import math
from mathutils import Matrix, Vector

NAME = 'Western riding saddle, on a horse'
SADDLE = dict(Seed=1, Creases=.5, Dirt=.4, Edge_wear=.65)
BIG, SMALL, REAR = dict(Diameter=.048), dict(Diameter=.025, Petals=8, Beads=30, Scallops=12), dict(Diameter=.032, Petals=10, Beads=36)
DISCS = [('disc', BIG, -.100, .204), ('small disc 1', SMALL, -.152, .196), ('small disc 2', SMALL, -.184, .192), ('small disc 3', SMALL, -.226, .186), ('rear disc', REAR, -.352, .140)]   # x and a
TASSEL = dict(Bend=.95, Dirt=.5, Untidy=.55); TIES = dict(Strips=2, Length=.150, Strip_width=.010, Gathered=.004, Spread=.017, Knot=False, Bend=.95, Untidy=.7, Dirt=.5)
STIRRUP = dict(); TIP, DROP = (.0155, .691, .0205), .031   # the end of the fender, and how far below it the stirrup's top bar is
HANGER = dict(Width=.020, Thickness=.0034, End_1='Square', End_2='Square', Stitched=False, Edge_radius=.0009, Dirt=.5)
BAND = dict(Width=.027, Thickness=.0030, End_1='Square', End_2='Square', Stitched=False, Edge_radius=.0009, Dirt=.5)
COAT = dict(Seed=3, Lift=.020, Length=.70, Radius=.066, Folds=1., Tie_squeeze=.30, Off_centre=-.035); COAT_X = .352
COAT_STRAP = dict(Width=.020, Thickness=.0028, End_1='Square', Stitched=False, Dirt=.4, Edge_radius=.0009)
LOOP = dict(Width=.012, Thickness=.0022, End_1='Square', End_2='Square', Stitched=False, Edge_radius=.0007)
LATIGO = dict(Width=.042, Thickness=.0042, Holes=7, Hole_size=.006, First_hole=.06, Hole_spacing=.028, Stitched=False, Dirt=.5); GIRTH = dict(Width=.041, Thickness=.0055, End_1='Square', End_2='Square', Stitched=True, Stitch_inset=.006, Dirt=.7); GIRTH_BUCKLE = dict(Strap_width=.042, Length=.046, Bar_width=.0055, Tongue_width=.0045); GIRTH_X, GIRTH_A = .165, .72


def ease(v, a, b): t = min(max((v - a) / (b - a), 0), 1); return t * t * (3 - 2 * t)


def smooth(points, n=6):   # a rounded path through the points, which never overshoots
    p = [Vector(v) for v in points]; out = []
    for i in range(len(p) - 1):
        a, b, c, d = p[max(i - 1, 0)], p[i], p[i + 1], p[min(i + 2, len(p) - 1)]; steps = max(n, int((c - b).length / .004)); far = (c - b).length; m0, m1 = (m.normalized() * min(m.length, far) if m.length else m for m in ((c - a) * .5, (d - b) * .5))
        for k in range(steps): t = k / steps; out.append(b * (2 * t ** 3 - 3 * t * t + 1) + m0 * (t ** 3 - 2 * t * t + t) + c * (3 * t * t - 2 * t ** 3) + m1 * (t ** 3 - t * t))
    return out + [p[-1]]


def frame(x, y, z, at): m = Matrix((x, y, z)).transposed().to_4x4(); m.translation = at; return m


def fittings(place, touch):
    """Discs, tassels, ties, stirrups and the girth. touch(x, a, side, radius) gives the place where a disc sits on the leather, and the way out. Each result is (name, part, settings, path or None, position or None)."""
    out = []
    for side, tag in ((1, 'left'), (-1, 'right')):
        P = lambda x, a, h: place(x, side * a, h)[0]
        for n, k, x, a in DISCS:
            at, up = touch(x, a, side, k['Diameter'] * .5); seat = at; at = at + up * {'rear disc': .0052, 'small disc 3': .0034}.get(n, 0.); out.append((f'{n}, {tag}', 'Concho', k, None, frame(*(lambda X: (X, up.cross(X), up))((Vector((1, 0, 0)) - up * up.x).normalized()), at)))
            if n in ('small disc 3', 'rear disc'):   # what hangs from it, tucked under the disc
                tied = n != 'rear disc'; down = (P(x, a + .10, .034) - P(x, a, .034)).normalized(); down = (down - up * down.dot(up)).normalized(); X = up.cross(-down); out.append((f'{"ties" if tied else "tassel"}, {tag}', 'Leather tassel', dict(TIES if tied else TASSEL, Seed=3 if side > 0 else 4), None, frame(X, up, -down, seat - down * .004 + up * .0002)))
        # the stirrup hangs in a narrow black strap that goes under its top bar. A band holds the ends of that strap against the end of the fender
        tip = P(TIP[0], TIP[1], TIP[2]); lean = P(TIP[0], TIP[1] - .02, TIP[2]) - tip; lean = lean / lean.z; top = tip - Vector((0, 0, DROP)); out.append((f'stirrup, {tag}', 'Western stirrup', dict(STIRRUP, Seed=1 if side > 0 else 2), None, Matrix.Translation(top)))
        half = [(.015, .030), (.0175, .023), (.0255, .0135), (.0296, .006), (.0299, 0), (.0290, -.0058), (.0245, -.0102), (.015, -.0112), (0, -.0113)]; path = [(-x, z) for x, z in half] + half[-2::-1]
        out.append((f'stirrup strap, {tag}', 'Leather strap', dict(HANGER, Across=(0, 1, 0)), smooth([top + Vector((x, lean.y * max(z - .016, 0), z)) for x, z in path], 4), None))
        w, h, up = .0268, .0130, Vector((0, lean.y, 1)).normalized(); mid = tip + lean * .006; y = up.cross(Vector((1, 0, 0))); ring = [(w * math.copysign(abs(math.cos(t)) ** .6, math.cos(t)), h * math.copysign(abs(math.sin(t)) ** .7, math.sin(t))) for t in ((math.tau - .012) * i / 64 + .006 - side * math.pi / 2 for i in range(65))]
        out.append((f'stirrup band, {tag}', 'Leather strap', dict(BAND, Across=tuple(up)), [mid + Vector((u, 0, 0)) + y * v for u, v in ring], None))
        # the girth: a strap from the saddle, through a buckle, and a wide band round the belly
        over = lambda a: .0205 - .0165 * ease(a, .635, .69); g = lambda a, h: P(GIRTH_X, a, h + over(a)); k = GIRTH_BUCKLE; T = LATIGO['Thickness']; hx = k['Length'] / 2; c = k['Bar_width'] / 2 + T / 2 + .0002; sb = .0088; low, high = sb - c, sb + c + T + .0003
        path = smooth([(.25, -.004), (.30, -.0035), (.345, .0015), (.42, .002), (.52, .002), (.62, .002), (GIRTH_A - hx - .022, low), (GIRTH_A - hx, low), (GIRTH_A + hx, high), (GIRTH_A + hx + .03, high + .0002), (GIRTH_A + hx + .12, high)]); out.append((f'girth strap, {tag}', 'Leather strap', LATIGO, [g(p.x, p.y) for p in path], None))
        at = g(GIRTH_A, sb); x = (g(GIRTH_A - .006, sb) - g(GIRTH_A + .006, sb)).normalized(); z = g(GIRTH_A, sb + .01) - at; z = (z - x * z.dot(x)).normalized(); out.append((f'girth buckle, {tag}', 'Metal buckle', k, None, frame(x, z.cross(x), z, at)))
        t = GIRTH['Thickness']; heel = GIRTH_A + hx; r = k['Bar_width'] / 2 + t / 2 + .0002; turn = [(heel + r * -math.sin(math.pi * i / 8), sb + r * math.cos(math.pi * i / 8)) for i in range(9)]; ends = smooth([(heel + .07, sb - r + t + .0006), (heel + .03, sb + r)] + turn + [(heel + .03, sb - r), (heel + .09, sb - r)]); L = [g(p.x, p.y) for p in ends]
        if side == 1: left = L
    a, d = left[-1], L[-1]; ta, td = (left[-1] - left[-2]).normalized() * .24, (L[-1] - L[-2]).normalized() * .24; b, c = a + ta, d + td; belly = [a * (1 - s) ** 3 + b * 3 * s * (1 - s) ** 2 + c * 3 * s * s * (1 - s) + d * s ** 3 for s in (i / 80 for i in range(81))]; out.append(('girth', 'Leather strap', GIRTH, left[:-1] + belly + L[-2::-1], None)); return out


def coat_ties(settings, place, tree):
    """The straps round the coat, measured from its shape so that they lie on it."""
    out = []
    for i, k in enumerate((-1, 1)):
        a = k * settings['Tie place'] + settings['Off centre']; side = math.copysign(1, a); x0 = COAT_X - settings['Swept back'] * ease(abs(a), .1, .36); p, up = place(x0, a, .020 + .026); ax = Vector((1, 0, 0)); raw = []
        for j in range(72):   # from the front, over the top
            t = math.tau * j / 72; way = ax * math.cos(t) + up * math.sin(t); ds = [d for s in (-.008, 0, .008) for d in [tree.ray_cast(p + up.cross(ax) * s + way * .2, -way, .2)[3]] if d is not None]; raw.append(.2 - min(ds) if ds else .03)
        wide = [max(raw[(j + s) % 72] for s in range(-2, 3)) for j in range(72)]; even = [sum(wide[(j + s) % 72] for s in range(-2, 3)) / 5 + .0016 for j in range(72)]; T = COAT_STRAP['Thickness']
        def at(j, h): t = math.tau * j / 72; f = int(j) % 72; r = even[f] * (1 - j % 1) + even[(f + 1) % 72] * (j % 1) + h; return p + ax * (r * math.cos(t)) + up * (r * math.sin(t))
        start = 14; n = 72 + 15; path = [at(start + j, (T + .0005) * ease(j, 62, 71)) for j in range(n + 1)]; tag = 'right' if side < 0 else 'left'; out.append((f'coat strap, {tag}', 'Leather strap', dict(COAT_STRAP, Seed=i + 1), path, None))
        j0 = start + 8; c = at(j0, T); along = (at(j0 + 1, T) - at(j0 - 1, T)).normalized(); across = up.cross(ax).normalized(); high = across.cross(along); high = high if high.dot(c - p) > 0 else -high; w, h = COAT_STRAP['Width'] / 2 + .0022, T + .0020; ring = [(w * math.copysign(abs(math.cos(t)) ** .45, math.cos(t)), h * math.copysign(abs(math.sin(t)) ** .6, math.sin(t))) for t in (math.tau * q / 40 - 1.4 for q in range(41))]; out.append((f'coat strap loop, {tag}', 'Leather strap', dict(LOOP, Across=tuple(along)), [c + across * u + high * v for u, v in ring[:-1]], None))
    return out
