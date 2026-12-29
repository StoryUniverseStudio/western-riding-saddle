"""Rebuilds every .blend file in this repository.

Run from the repository folder:
    blender -b --factory-startup --python-exit-code 1 -P source/build.py

It needs these repositories in folders beside this one: concho, leather-strap, leather-tassel, leather-tooled, metal-buckle, oilskin-roll, suede, western-saddle, western-stirrup and wool.
Change where things go in western_riding_saddle.py. Don't edit the .blend files by hand.
"""
import bmesh, bpy, importlib.util, math, os, sys
from mathutils import Vector
from mathutils.bvhtree import BVHTree
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get('OUT', os.path.dirname(HERE)); sys.path.insert(0, HERE)
import western_riding_saddle as model
NAME = 'Western riding saddle'; BESIDE = os.path.dirname(os.path.dirname(HERE)); PARTS = {'western-saddle': 'Western saddle', 'western-stirrup': 'Western stirrup', 'concho': 'Concho', 'leather-tassel': 'Leather tassel', 'oilskin-roll': 'Oilskin roll', 'leather-strap': 'Leather strap', 'metal-buckle': 'Metal buckle'}
SEAT = ('Seat', 'Thigh rolls', 'Frill', 'Horn', 'Flaps', 'Skirts', 'Fenders', 'Fleece')


def load(path, kind, names, link):
    path = os.path.join(BESIDE, path + '.blend')
    if not os.path.exists(path): sys.exit(f'Missing {os.path.basename(path)}. Get it with asset_tool.py fetch, from the asset-format repository.')
    with bpy.data.libraries.load(path, link=link) as (src, dst):
        lost = set(names) - set(getattr(src, kind))
        if lost: sys.exit(f'{os.path.basename(path)} has no {sorted(lost)}')
        setattr(dst, kind, list(names))
    return dict(zip(names, getattr(dst, kind)))


def fresh(): bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; s.unit_settings.system = 'METRIC'; return s


def materials(level):   # linked, so the pictures are only stored once
    end = {'Hero': '', 'Standard': ' - 4K', 'Background': ' - 1K'}[level]
    return load('leather-tooled/Tooled leather' + end, 'materials', ['Tooled leather', 'Smooth tan leather', 'Black leather', 'White thread', 'Cream thread', 'Brown thread'], True) | load('suede/Suede', 'materials', ['Suede'], True) | load('wool/Wool' + end, 'materials', ['Wool'], True) | load('concho/Concho', 'materials', ['Silver'], True) | load('oilskin-roll/Oilskin roll', 'materials', ['Oilskin'], True)


def modifier(o, group, **k):
    md = o.modifiers.new(group.name, 'NODES'); md.node_group = group; ids = {s.name: s.identifier for s in group.interface.items_tree if s.item_type == 'SOCKET' and s.in_out == 'INPUT'}
    for n, v in k.items(): getattr(md.properties.inputs, ids[n.replace('_', ' ')]).value = v


def place():   # the sums that put flat leather on a horse, from the saddle's own script
    path = os.path.join(BESIDE, 'western-saddle', 'source', 'western_saddle.py')
    if not os.path.exists(path): sys.exit('Missing western-saddle/source/western_saddle.py. Get it with asset_tool.py fetch western-riding-saddle --build')
    spec = importlib.util.spec_from_file_location('western_saddle', path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m.place


def inputs(o): md = o.modifiers[0]; return {k.name: (md.properties.inputs, k.identifier) for k in md.node_group.interface.items_tree if k.item_type == 'SOCKET' and k.in_out == 'INPUT'}


def assemble(s, level, m, g):
    name = model.NAME; put = place(); col = bpy.data.collections.new(name); s.collection.children.link(col); mid = bpy.data.objects.new(name, None); mid.empty_display_type = 'PLAIN_AXES'; mid.empty_display_size = .2; col.objects.link(mid); skin = dict(Tooled_leather=m['Tooled leather'], Smooth_leather=m['Smooth tan leather'], Black_leather=m['Black leather'], Suede=m['Suede'], Fleece=m['Wool'], Stitching=m['White thread'], Embroidery_thread=m['Cream thread'], Vine_thread=m['Brown thread'])
    def add(part, data): o = bpy.data.objects.new(f'{name}, {part}', data); col.objects.link(o); o.parent = mid; return o
    seat = {}
    for part in SEAT: o = seat[part] = add(part.lower(), bpy.data.meshes.new(f'{name} {part.lower()}')); modifier(o, g['Western saddle'], Detail='Hero', Part=part, **skin, **model.SADDLE)
    coat = add('coat', bpy.data.meshes.new(f'{name} coat')); modifier(coat, g['Oilskin roll'], Detail='Hero', Oilskin=m['Oilskin'], **model.COAT); coat.location.x = model.COAT_X; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()   # everything is measured on the Hero shapes, so it goes in the same place at every level
    trees = [BVHTree.FromObject(seat[k], dg) for k in ('Seat', 'Flaps', 'Skirts')]; me = coat.evaluated_get(dg).data; roll = BVHTree.FromPolygons([v.co + coat.location for v in me.vertices], [p.vertices for p in me.polygons]); got = {k: getattr(*v).value for k, v in inputs(coat).items() if k in ('Tie place', 'Off centre', 'Swept back')}
    def touch(x, a, side, r):   # where a flat disc rests: on the highest points under it
        p, up = put(x, side * a, 0.); X = Vector((1, 0, 0)); Y = up.cross(X); hits = []
        for i in range(17):
            t = math.tau * i / 8; w = 0. if i == 16 else r * (.5 if i > 7 else .95); o = p + X * (w * math.cos(t)) + Y * (w * math.sin(t)); d = [d for tr in trees for d in [tr.ray_cast(o + up * .3, -up, .3)[3]] if d is not None]
            if d: hits.append(o + up * (.3 - min(d)))
        c = sum(hits, Vector()) / len(hits); u = lambda h: Vector(((h - c).dot(X), (h - c).dot(Y), (h - c).dot(up))); xx = sum(u(h).x ** 2 for h in hits); yy = sum(u(h).y ** 2 for h in hits); xy = sum(u(h).x * u(h).y for h in hits); xz = sum(u(h).x * u(h).z for h in hits); yz = sum(u(h).y * u(h).z for h in hits); D = xx * yy - xy * xy; n = (up - X * ((xz * yy - yz * xy) / D) - Y * ((yz * xx - xz * xy) / D)).normalized(); return c + n * max((h - c).dot(n) for h in hits), n
    shared = {}
    for part, group, k, path, where in model.fittings(put, touch) + model.coat_ties(got, put, roll):
        if path:
            c = bpy.data.curves.new(f'{name} {part}', 'CURVE'); c.dimensions = '3D'; sp = c.splines.new('POLY'); sp.points.add(len(path) - 1); sp.points.foreach_set('co', [v for p in path for v in (*p, 1)]); o = add(part, c); k = dict(dict(Across=(1, 0, 0), Leather=m['Black leather'], Thread=m['White thread']), **k)
            if group == 'Leather strap' and 'coat strap,' in part: a = math.copysign(.12, -1 if 'right' in part else 1); k['Across'] = tuple(put(0, a, 0)[1].cross(Vector((1, 0, 0))))
        else:
            o = add(part, bpy.data.meshes.new(f'{name} {part}')); o.matrix_local = where; k = dict(k, **{'Concho': dict(Metal=m['Silver']), 'Metal buckle': dict(Metal=m['Silver']), 'Western stirrup': dict(Leather=m['Smooth tan leather'], Thread=m['White thread']), 'Leather tassel': dict(Leather=m['Black leather' if 'ties' in part else 'Smooth tan leather'], Knot_leather=m['Black leather'])}[group]); shared[o.name] = (group, str(sorted((a, str(b)) for a, b in k.items())))
        modifier(o, g[group], Detail=level, **k)
    for o in [*seat.values(), coat]: v = inputs(o)['Detail']; setattr(getattr(v[0], v[1]), 'value', level); o.update_tag()
    return [col], shared


def bake(o):   # swaps an object for the mesh its modifiers make
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); me.name = o.data.name.replace(', left', '').replace(', right', '') + ' mesh'
    bm = bmesh.new(); bm.from_mesh(me); gaps = sum(len(e.link_faces) != 2 for e in bm.edges); vol = bm.calc_volume(signed=True); bm.free()
    if gaps or vol <= 0 or not len(me.polygons): sys.exit(f'{o.name} is not a closed surface: {gaps} gaps')
    keep = [m for m in me.materials if m]; to = [keep.index(m) if m else 0 for m in me.materials]; idx = [to[f.material_index] for f in me.polygons]   # drops the empty slot
    if any(not me.materials[f.material_index] for f in me.polygons): sys.exit(f'{o.name} has faces with no material')
    me.materials.clear(); [me.materials.append(m) for m in keep]; me.polygons.foreach_set('material_index', idx)
    n = bpy.data.objects.new(o.name, me); o.users_collection[0].objects.link(n); n.parent = o.parent; n.matrix_local = o.matrix_local; name = o.name; bpy.data.objects.remove(o); n.name = name; return n


def save(name): bpy.context.preferences.filepaths.save_version = 0; bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, name + '.blend'), compress=True, relative_remap=True)


def groups_for(): g = {t: load(f'{r}/{t}', 'node_groups', [t], False)[t] for r, t in PARTS.items()}; [x.asset_clear() for x in g.values()]; return g


def tidy():
    for x in [x for x in bpy.data.materials if not x.library]: bpy.data.materials.remove(x)


s = fresh(); cols, _ = assemble(s, 'Standard', materials('Standard'), groups_for()); [c.asset_mark() for c in cols]; tidy(); save(NAME)   # every piece keeps its own modifiers
for level in ('Hero', 'Standard', 'Background'):   # the light ones: fixed shapes
    s = fresh(); m = materials(level); cols, shared = assemble(s, level, m, groups_for()); bpy.context.view_layer.update(); made = {}
    for c in cols:
        for o in list(c.objects):
            if not o.modifiers: continue
            key = shared.get(o.name); n = bake(o)   # identical pieces, such as the discs, share one mesh
            if key and key in made: old = n.data; n.data = made[key]; bpy.data.meshes.remove(old)
            elif key: made[key] = n.data
    for x in list(bpy.data.node_groups):
        if not x.library: bpy.data.node_groups.remove(x)
    tidy(); bpy.data.orphans_purge(do_recursive=True); empty = [o.name for c in cols for o in c.objects for q in o.material_slots if not q.material]
    if empty: sys.exit(f'No material on {empty}')
    for c in cols: c.asset_mark(); print('SADDLE', level, c.name, '|', len(c.objects) - 1, 'pieces', sum(len(o.data.polygons) for o in c.objects if o.type == 'MESH'), 'faces')
    save(f'{NAME} - {level}')
