"""
Atelier ville — décors d'hiver de l'appli (catégorie « hiver »).

  blender -b -P atelier-ville/hiver.py -- atelier-ville/out/batiments [id ...] [--sens g|d|g2|d2]
  (nuit : ATELIER_NUIT=1 et atelier-ville/out-nuit/batiments)

Même caméra, même soleil et mêmes outils que vegetation.py. Le sol enneigé vient de l'appli (sol « neige ») :
les scènes n'ajoutent que ses reliefs (congères, colline, rebords), qui se fondent dans le sol et s'écartent des chemins.
"""
import os
ICI_H = os.path.dirname(os.path.abspath(__file__))
_fv = os.path.join(ICI_H, 'vegetation.py')
__file__ = _fv
exec(compile(open(_fv, encoding='utf8').read().split('\nCATALOGUE = {')[0], _fv, 'exec'))
from mathutils import noise as bruit

NEIGE = ['#9db9d6', '#bcd2e6', '#d2e2f0', '#dfeaf4']
SAPIN = ['#173f33', '#1f5340', '#2a674c', '#387b58']
GIVRE = ['#6f9ac6', '#97bbdd', '#b9d3e9', '#d3e3f1', '#e2edf6']
EP = 0.0  # niveau du sol enneigé (celui de l'appli)


# ---------- Matières ----------
def mat_neige():
    m = bpy.data.materials.get('Neige')
    if m:
        return m
    m = bpy.data.materials.new('Neige')
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    b = N.get('Principled BSDF')
    # teinte bleutée : compense le soleil orangé, la neige ressort blanche au soleil et bleue à l'ombre
    b.inputs['Base Color'].default_value = (0.73, 0.86, 1.0, 1)
    b.inputs['Roughness'].default_value = 0.7
    b.inputs['Specular IOR Level'].default_value = 0.25
    geo = N.new('ShaderNodeNewGeometry')
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 9; nz.inputs['Detail'].default_value = 5
    L.new(geo.outputs['Position'], nz.inputs['Vector'])
    bump = N.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = 0.35; bump.inputs['Distance'].default_value = 0.03
    L.new(nz.outputs['Fac'], bump.inputs['Height']); L.new(bump.outputs['Normal'], b.inputs['Normal'])
    return m


def mat_neige_fondue():
    """Même neige, dont le bord (attribut « fondu ») s'efface dans le sol de l'appli."""
    m = bpy.data.materials.get('NeigeFondue')
    if not m:
        m = mat_neige().copy(); m.name = 'NeigeFondue'
        N, L = m.node_tree.nodes, m.node_tree.links
        at = N.new('ShaderNodeAttribute'); at.attribute_name = 'fondu'
        L.new(at.outputs['Fac'], N.get('Principled BSDF').inputs['Alpha'])
    return m


def mat_glace(nom='Glace', fonce=(0.16, 0.46, 0.74), clair=(0.66, 0.86, 1.0), lueur=0.22):
    """Glace : bleue de face, claire sur les arêtes, veinée ; luit un peu la nuit."""
    m = bpy.data.materials.get(nom)
    if m:
        return m
    m = bpy.data.materials.new(nom)
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    b = N.get('Principled BSDF')
    b.inputs['Roughness'].default_value = 0.12
    lw = N.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.35
    geo = N.new('ShaderNodeNewGeometry')
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 5; nz.inputs['Detail'].default_value = 6
    L.new(geo.outputs['Position'], nz.inputs['Vector'])
    s = N.new('ShaderNodeMath'); s.operation = 'MULTIPLY_ADD'; s.inputs[1].default_value = 0.6; s.inputs[2].default_value = -0.08
    L.new(nz.outputs['Fac'], s.inputs[0])
    t = N.new('ShaderNodeMath'); t.operation = 'ADD'; t.use_clamp = True
    L.new(lw.outputs['Facing'], t.inputs[0]); L.new(s.outputs[0], t.inputs[1])
    mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'
    L.new(t.outputs[0], mix.inputs['Factor'])
    mix.inputs[6].default_value = (*fonce, 1); mix.inputs[7].default_value = (*clair, 1)
    L.new(mix.outputs[2], b.inputs['Base Color'])
    if NUIT and lueur:
        L.new(mix.outputs[2], b.inputs['Emission Color'])
        b.inputs['Emission Strength'].default_value = lueur
    return m


def mat_patinoire():
    """Glace lisse au sol, rayée par les patins."""
    m = bpy.data.materials.get('Patinoire')
    if m:
        return m
    m = bpy.data.materials.new('Patinoire')
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    b = N.get('Principled BSDF')
    b.inputs['Roughness'].default_value = 0.15
    geo = N.new('ShaderNodeNewGeometry')
    w = N.new('ShaderNodeTexNoise'); w.inputs['Scale'].default_value = 2.2; w.inputs['Detail'].default_value = 5; w.inputs['Distortion'].default_value = 0.8
    L.new(geo.outputs['Position'], w.inputs['Vector'])
    r = N.new('ShaderNodeValToRGB')
    r.color_ramp.elements[0].position = 0.35; r.color_ramp.elements[0].color = (0.24, 0.52, 0.78, 1)
    r.color_ramp.elements[1].position = 0.72; r.color_ramp.elements[1].color = (0.50, 0.76, 0.96, 1)
    L.new(w.outputs['Fac'], r.inputs['Fac']); L.new(r.outputs['Color'], b.inputs['Base Color'])
    return m


# ---------- Formes ----------
def maille(v, f, m, nom, lisse=False):
    me = bpy.data.meshes.new(nom)
    me.from_pydata([tuple(p) for p in v], [], f)
    me.materials.append(m)
    if lisse:
        for p in me.polygons:
            p.use_smooth = True
    o = bpy.data.objects.new(nom, me)
    bpy.context.scene.collection.objects.link(o)
    return o


def groupe(objs, x, y, z=0.0, rz=0.0, s=1.0):
    """Déplace d'un bloc des objets construits à l'origine."""
    bpy.context.view_layer.update()
    T = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(rz), 4, 'Z') @ Matrix.Scale(s, 4)
    for o in objs:
        if o.parent is None:
            o.matrix_world = T @ o.matrix_world
    return objs


def doux(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def neige(relief=None, vide=None, ep=EP, seed=1, bord=0.07):
    """Reliefs de neige de la case, fondus dans le sol enneigé. À appeler après chemin() : ils s'écartent des tracés.
    relief(x, y) = hauteur en plus (congères, colline) ; vide(x, y) = distance à une zone sans neige (< 0 dedans)."""
    demi = PARCELLE['cote'] / 2
    N = 130 if demi < 2 else 230
    lignes = [(p.x, p.y, l / 2) for pts, l in TRACES for p in pts[::3]]
    P = np.array(lignes) if lignes else None
    v, z_ = [], []
    for j in range(N + 1):
        for i in range(N + 1):
            x, y = (i / N * 2 - 1) * demi, (j / N * 2 - 1) * demi
            b1 = bruit.noise(Vector((x * 1.7 + seed * 7.3, y * 1.7, seed)))
            b2 = bruit.noise(Vector((x * 5.5, y * 5.5 + seed * 3.1, seed)))
            d = (demi - max(abs(x), abs(y))) - bord - 0.17 * (b1 + 0.5) - 0.05 * b2
            k = doux(d / 0.15)
            if P is not None and k > 0:
                dc = (np.hypot(P[:, 0] - x, P[:, 1] - y) - P[:, 2]).min()
                k = min(k, doux((dc - 0.01 - 0.03 * b2) / 0.1))
            if vide and k > 0:
                k = min(k, doux((vide(x, y) - 0.02 * b2) / 0.08))
            z = k * (relief(x, y) + 0.012 * b1) if relief and k > 0 else 0.0
            v.append((x, y, z)); z_.append(z)
    f = []
    for j in range(N):
        for i in range(N):
            q = (j * (N + 1) + i, j * (N + 1) + i + 1, (j + 1) * (N + 1) + i + 1, (j + 1) * (N + 1) + i)
            if max(z_[a] for a in q) > 0.004:
                f.append(q)
    if not f:
        return None
    o = maille(v, f, mat_neige_fondue(), 'sol-neige', True)
    o.data.attributes.new('fondu', 'FLOAT', 'POINT').data.foreach_set('value', [doux((z - 0.004) / 0.022) for z in z_])
    return o


def tas(x, y, r, h, seed=1, z=0.0):
    """Petit tas ou coussin de neige bombé."""
    rnd = random.Random(seed)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12, radius=1, location=(x, y, z))
    o = bpy.context.active_object
    for p in o.data.vertices:
        p.co *= 1 + 0.12 * bruit.noise(p.co * 1.6 + Vector((seed * 3.7, 0, 0)))
        if p.co.z < 0:
            p.co.z *= 0.15
    o.scale = (r * rnd.uniform(0.95, 1.1), r * rnd.uniform(0.88, 1.0), h)
    o.rotation_euler = (0, 0, rnd.uniform(0, 6))
    o.name = 'tas-neige'
    return _fini(o, mat_neige(), True)


def mat_roche(coul='#85838a'):
    """Roche dont les faces tournées vers le ciel sont enneigées."""
    nom = 'RocheNeige' + coul
    m = bpy.data.materials.get(nom)
    if m:
        return m
    m = bpy.data.materials.new(nom)
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    b = N.get('Principled BSDF'); b.inputs['Roughness'].default_value = 0.9
    geo = N.new('ShaderNodeNewGeometry')
    sep = N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Normal'], sep.inputs[0])
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 7; nz.inputs['Detail'].default_value = 4
    L.new(geo.outputs['Position'], nz.inputs['Vector'])
    a = N.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; a.inputs[1].default_value = 0.5; a.inputs[2].default_value = -0.25
    L.new(nz.outputs['Fac'], a.inputs[0])
    t = N.new('ShaderNodeMath'); t.operation = 'ADD'; L.new(sep.outputs['Z'], t.inputs[0]); L.new(a.outputs[0], t.inputs[1])
    r = N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value = 0.5; r.inputs['From Max'].default_value = 0.56; L.new(t.outputs[0], r.inputs['Value'])
    roc = N.new('ShaderNodeValToRGB')
    c = lin(coul)
    roc.color_ramp.elements[0].position = 0.3; roc.color_ramp.elements[0].color = (*(c * 0.72), 1)
    roc.color_ramp.elements[1].position = 0.7; roc.color_ramp.elements[1].color = (*(c * 1.15), 1)
    L.new(nz.outputs['Fac'], roc.inputs['Fac'])
    mix = N.new('ShaderNodeMix'); mix.data_type = 'RGBA'
    L.new(r.outputs['Result'], mix.inputs['Factor']); L.new(roc.outputs['Color'], mix.inputs[6]); mix.inputs[7].default_value = (0.73, 0.86, 1.0, 1)
    L.new(mix.outputs[2], b.inputs['Base Color'])
    return m


def rocher_neige(x, y, s, seed=1, coul='#85838a'):
    o = rocher((x, y, 0.02), (s, s * 0.85, s * 0.8), seed=seed, sub=3, rugo=0.07)
    for v in o.data.vertices:
        v.co *= 1 + 0.28 * bruit.noise(v.co * 1.4 + Vector((seed * 2.3, 0, 0)))
    o.data.materials.clear(); o.data.materials.append(mat_roche(coul))
    return [o]


def rayures(n, dedans, seed=1, z=0.02):
    """Traces de patins : fins arcs clairs dans la glace."""
    rnd = random.Random(seed)
    c = Charpente()
    while n:
        x, y, r, a = rnd.uniform(-1.1, 1.1), rnd.uniform(-0.9, 1.1), rnd.uniform(0.2, 0.75), rnd.uniform(0, 6.3)
        L = [Vector((x + math.cos(a + k * 0.09) * r, y + math.sin(a + k * 0.09) * r, z)) for k in range(rnd.randint(7, 20))]
        if all(dedans(p.x, p.y) for p in L):
            c.polyligne(L, 0.0075, 0.002)
            n -= 1
    return c.objet('sol-rayures', mat('#dcecf8', 0.6))


def sapin(x, y, h, r, blanc=0.55, seed=1, z=0.0, etages=7, dens=620, taille=0.05):
    """Sapin à étages, fait d'aiguilles ; `blanc` = part de neige sur le dessus des branches.
    Renvoie (rayon(t), z(t)) pour accrocher des décorations."""
    m = Masse(seed)
    rnd = m.rnd
    z0 = z + h * 0.13
    H = h * 0.87
    ph = [rnd.uniform(0, 6.3) for _ in range(etages)]

    def ray(t):
        s = (t * etages) % 1
        return r * (1 - t) ** 0.85 * (1 - 0.42 * s) + 0.012

    m.branche([(x, y, z - 0.02), (x, y, z0 + h * 0.1)], h * 0.045, h * 0.035, lin('#5b4034'))
    for k in range(etages):
        ra = r * (1 - k / etages) ** 0.85
        a, b = z0 + H * k / etages, z0 + H * min(1, (k + 1.25) / etages)
        m.branche([(x, y, a), (x, y, a + 0.012), (x, y, b)], ra * 0.88, ra * 0.3 if k < etages - 1 else 0.004, lin(SAPIN[0]) * 0.8, 14)
        for _ in range(int(dens * ra / 0.8 * (0.05 / taille) ** 1.3 * 1.9)):
            s = rnd.random() ** 1.3 * 0.99
            t = (k + s) / etages
            an = rnd.uniform(0, math.tau)
            # bord de chaque étage en pointes de branches
            pointe = 0.84 + 0.18 * abs(math.sin(an * 4.5 + ph[k])) * (1 - s)
            rr = ray(t) * pointe * rnd.uniform(0.93, 1.04)
            c, si = math.cos(an), math.sin(an)
            p = Vector((x + c * rr, y + si * rr, z0 + H * t - (1 - s) * 0.03 * rnd.random()))
            nrm = Vector((c * 0.65, si * 0.65, 0.62)) + m.alea() * 0.1
            # la neige tient par paquets sur le dessus des branches, le vert reste visible au bord et dessous
            paq = bruit.noise(Vector((c * 2.6 + seed * 3.3, si * 2.6, t * etages * 1.1 + seed)))
            seuil = (blanc - 0.5) * 1.5 + 0.55 * math.sin(min(1, s * 1.25) * math.pi) - 0.32
            est_blanc = paq + rnd.uniform(-0.13, 0.13) < seuil
            d = (Vector((c, si, -0.62)) + m.alea() * 0.38).normalized()  # la branche descend vers l'extérieur
            w = d.cross(nrm).normalized()
            L, l = taille * rnd.uniform(0.9, 1.5), taille * rnd.uniform(0.32, 0.5)
            if est_blanc:
                L, l, p = L * 0.95, l * 1.7, p + Vector((c * 0.008, si * 0.008, 0.014))
            m.poly([p - d * L * 0.5, p + w * l * 0.5, p + d * L * 0.6, p - w * l * 0.5], m.teinte(NEIGE if est_blanc else SAPIN, 0.3 + 0.5 * rnd.random() + (0.2 if est_blanc else 0.2 * (1 - s))), nrm)
    if blanc > 0.3:
        m.branche([(x, y, z0 + H - 0.12), (x, y, z0 + H + 0.03)], 0.03, 0.003, lin(NEIGE[2]), 8)
    m.objet('sapin')
    return ray, (lambda t: z0 + H * t)


def etoile(x, y, z, r):
    """Étoile dorée lumineuse (deux étoiles croisées : visible de partout)."""
    m = mat('#f5b82e', 0.35, 0.2, 0.45)
    for rz in (0, 90):
        a = math.radians(rz + 45)
        c, s = math.cos(a), math.sin(a)
        pts = [(math.sin(k / 10 * math.tau) * (r if k % 2 == 0 else r * 0.45), math.cos(k / 10 * math.tau) * (r if k % 2 == 0 else r * 0.45)) for k in range(10)]
        n = Vector((-s, c, 0)) * r * 0.32
        P = Vector((x, y, z))
        v = [P + Vector((u * c, u * s, w)) for u, w in pts] + [P + n, P - n]
        f = [(k, (k + 1) % 10, 10) for k in range(10)] + [((k + 1) % 10, k, 11) for k in range(10)]
        maille(v, f, m, 'etoile')


def cadeau(x, y, s, c1, c2, rz=0.0, h=0.8, z=0.05):
    pave((s, s, s * h), (x, y, z + s * h / 2), mat(c1, 0.6), rz)
    for a in (0, 90):
        pave((s * 1.02, s * 0.17, s * h * 1.02), (x, y, z + s * h / 2), mat(c2, 0.5), rz + a)
    for k in (-1, 1):
        a = math.radians(rz + 45)
        sphere(s * 0.17, (x + math.cos(a) * k * s * 0.15, y + math.sin(a) * k * s * 0.15, z + s * h * 1.08), mat(c2, 0.5), (1, 1, 0.65), 8)


def lampadaire(x, y, h=0.62):
    """Lampadaire en fonte coiffé de neige (s'allume la nuit)."""
    fer = mat('#31363d', 0.5, 0.4)
    cyl(0.045, 0.06, (x, y, 0), fer, n=8)
    cyl(0.016, h, (x, y, 0.03), fer, n=8)
    nomme(cyl(0.038, 0.1, (x, y, h), mat('#ffdf9a', 0.6, 0, 1.2), n=8, r2=0.052, lisse=False), 'lantern-neige')
    cyl(0.07, 0.05, (x, y, h + 0.1), fer, n=8, r2=0.02, lisse=False)
    tas(x, y, 0.062, 0.05, int(x * 90) + 7, h + 0.125)


def coussin(w, d, h, pos, rz=0.0):
    """Couche de neige aux bords arrondis (sur un banc, un appui de fenêtre…)."""
    o = boite('tas-neige', (w, d, h), pos, '#ffffff')
    o.data.materials.clear(); o.data.materials.append(mat_neige())
    b = o.modifiers.new('bord', 'BEVEL'); b.width = min(d, h) * 0.42; b.segments = 4
    for p in o.data.polygons:
        p.use_smooth = True
    o.rotation_euler = (0, 0, math.radians(rz))
    return o


def banc_neige(x, y, rz=0):
    banc(x, y, rz)
    a = math.radians(rz)
    coussin(0.47, 0.15, 0.04, (x, y, 0.178), rz)
    coussin(0.49, 0.035, 0.03, (x - math.sin(a) * 0.1, y + math.cos(a) * 0.1, 0.325), rz)


def canne(x, y, h=0.42, rz=0.0):
    """Sucre d'orge rayé rouge et blanc."""
    m = Masse(1)
    a = math.radians(rz)
    pts = [Vector((x, y, h * 0.75 * k / 10)) for k in range(11)]
    r = h * 0.15
    for k in range(1, 9):
        t = k / 8 * math.pi * 1.05
        u = r - math.cos(t) * r
        pts.append(Vector((x + math.cos(a) * u, y + math.sin(a) * u, h * 0.75 + math.sin(t) * r)))
    for k in range(len(pts) - 1):
        m.branche([pts[k], pts[k + 1]], h * 0.05, h * 0.05, lin('#d42c36' if k % 2 else '#eef3f8'), 8)
    m.objet('canne')


def cerf(x, y, rz=0.0, s=1.0, z=EP, renne=False, seed=1):
    """Cerf (ou renne attelé : nez rouge et collier) tourné vers +x avant rotation."""
    m = Masse(seed)
    pel, clair = lin('#8a5a3a' if not renne else '#7d5a44'), lin('#d9c2a4')
    m.coeur((0, 0, 0.30), (0.17, 0.075, 0.085), pel, 14, 8)
    m.coeur((0.09, 0, 0.315), (0.09, 0.072, 0.09), pel * 1.05, 12, 8)
    m.coeur((-0.165, 0, 0.335), (0.03, 0.03, 0.035), clair, 8, 6)
    for px, py in ((0.11, 0.045), (0.11, -0.045), (-0.12, 0.045), (-0.12, -0.045)):
        d = 0.02 if px > 0 else -0.015
        m.branche([(px, py, 0.29), (px + d, py, 0.15), (px, py, 0.02), (px + 0.005, py, 0)], 0.026, 0.012, pel * 0.85, 7)
    m.branche([(0.13, 0, 0.32), (0.2, 0, 0.43), (0.225, 0, 0.5)], 0.055, 0.035, clair if renne else pel, 9)
    m.coeur((0.26, 0, 0.515), (0.068, 0.036, 0.038), pel, 10, 7)
    m.coeur((0.325, 0, 0.5), (0.018, 0.018, 0.016), lin('#e03131' if renne else '#2a2020'), 8, 6)
    for c in (-1, 1):
        m.feuille(Vector((0.215, c * 0.055, 0.545)), Vector((0.6, c * 0.3, 0.4)), 0.03, pel * 0.9, None, 6)
        m.coeur((0.275, c * 0.032, 0.528), (0.007, 0.007, 0.007), lin('#1b1512'), 6, 4)
        bois = lin('#cdb79a' if not renne else '#c0a583')
        A = [Vector((0.225, c * 0.02, 0.545)), Vector((0.19, c * 0.08, 0.63)), Vector((0.2, c * 0.13, 0.72)), Vector((0.235, c * 0.135, 0.79))]
        m.branche(A, 0.012, 0.006, bois, 6)
        m.branche([A[1], A[1] + Vector((0.07, c * 0.01, 0.06))], 0.009, 0.004, bois, 5)
        m.branche([A[2], A[2] + Vector((-0.05, c * 0.04, 0.07))], 0.008, 0.004, bois, 5)
        m.branche([A[2], A[2] + Vector((0.07, c * 0.0, 0.03))], 0.008, 0.004, bois, 5)
    o = [m.objet('cerf')]
    if renne:
        o.append(cyl(0.062, 0.035, (0.165, 0, 0.375), mat('#c1272d', 0.6), n=12, rot=(0, math.radians(35), 0)))
        o.append(pave((0.1, 0.152, 0.02), (0, 0, 0.375), mat('#c1272d', 0.6)))
    return groupe(o, x, y, z, rz, s)


def pingouin(x, y, rz=0.0, s=1.0, echarpe=None, z=EP):
    """Manchot tourné vers -y avant rotation."""
    n, b = mat('#23303f', 0.6), mat('#e4ecf4', 0.7)
    o = [sphere(0.1, (0, 0, 0.13), n, (0.9, 0.85, 1.3), 16), sphere(0.088, (0, -0.022, 0.12), b, (0.8, 0.85, 1.25), 14),
         sphere(0.068, (0, -0.005, 0.285), n, (1, 1, 0.95), 14), sphere(0.05, (0, -0.03, 0.275), b, (0.95, 0.75, 0.8), 12),
         cyl(0.018, 0.045, (0, -0.085, 0.28), mat('#f0962e', 0.6), n=8, r2=0.003, rot=(math.radians(90), 0, 0))]
    for c in (-1, 1):
        o.append(sphere(0.055, (c * 0.095, 0.0, 0.15), n, (0.28, 0.6, 1.35), 10))
        o[-1].rotation_euler = (0, math.radians(c * -16), 0)
        o.append(sphere(0.035, (c * 0.045, -0.045, 0.012), mat('#f0962e', 0.6), (0.9, 1.3, 0.4), 10))
        o.append(sphere(0.009, (c * 0.026, -0.067, 0.302), mat('#10151b', 0.3), n=8))
    if echarpe:
        o.append(cyl(0.062, 0.035, (0, 0, 0.212), mat(echarpe, 0.8), n=14))
        o.append(pave((0.03, 0.018, 0.09), (0.045, -0.072, 0.175), mat(echarpe, 0.8)))
    return groupe(o, x, y, z, rz, s)


def luge(x, y, rz=0.0, s=1.0, z=EP, coul='#c1272d'):
    """Luge en bois, avant vers -y."""
    b = mat('#b9793f', 0.75)
    o = [pave((0.05, 0.4, 0.018), (dx, 0, 0.085), mat(coul, 0.6) if dx == 0 else b) for dx in (-0.06, 0, 0.06)]
    c = Charpente()
    for dx in (-0.075, 0.075):
        c.polyligne([Vector((dx, 0.2, 0.012)), Vector((dx, -0.16, 0.012)), Vector((dx, -0.23, 0.04)), Vector((dx, -0.24, 0.09)), Vector((dx, -0.2, 0.1))], 0.018)
        for dy in (-0.12, 0.13):
            c.poutre((dx, dy, 0.01), (dx, dy, 0.08), 0.018)
    o.append(c.objet('patins', mat('#7a4a2c', 0.8)))
    return groupe(o, x, y, z, rz, s)


def toit_neige(W, D, h, zt, coul, ep=0.075, seed=1, deborde=0.0):
    """Toit à deux pans (faîtage le long de x) sous un épais manteau de neige ; construit à l'origine."""
    w, d = W / 2, D / 2
    e = 0.035
    v = [(-w, -d, zt), (w, -d, zt), (w, d, zt), (-w, d, zt), (-w, 0, zt + h), (w, 0, zt + h)]
    v += [(a, b, c - e) for a, b, c in v]
    f = [(0, 1, 5, 4), (2, 3, 4, 5), (6, 10, 11, 7), (8, 11, 10, 9), (0, 6, 7, 1), (2, 8, 9, 3), (0, 4, 10, 6), (4, 3, 9, 10), (1, 7, 11, 5), (5, 11, 8, 2)]
    o = [maille(v, f, mat(coul, 0.8), 'toit')]
    nx, ny = 30, 30
    V, F = [], []
    for j in range(ny + 1):
        for i in range(nx + 1):
            a, b = (i / nx * 2 - 1), (j / ny * 2 - 1)
            x, y = a * (w + 0.012), b * (d + 0.02)
            q = min(w * (1 - abs(a)), d * (1 - abs(b)))
            k = min(1.0, q / 0.06) ** 0.5
            n = bruit.noise(Vector((x * 4 + seed * 5, y * 4, seed)))
            arrondi = math.sqrt((abs(b) * d) ** 2 + 0.05 ** 2) - 0.03  # faîtage arrondi
            V.append((x, y, zt + h * (1 - arrondi / d) - 0.012 + k * (ep + 0.022 * n)))
    for j in range(ny):
        for i in range(nx):
            F.append((j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i))
    o.append(maille(V, F, mat_neige(), 'manteau', True))
    # glaçons au bord du toit
    g = Masse(seed + 50)
    for c in (-1, 1):
        for k in range(int(W / 0.055)):
            if g.rnd.random() < 0.3:
                continue
            L = g.rnd.uniform(0.03, 0.095)
            p = Vector((-w + (k + g.rnd.random()) * 0.055, c * d, zt - 0.015))
            if abs(p.x) < w - 0.01:
                g.branche([p, p - Vector((0, 0, L))], 0.0085, 0.001, lin('#b5d6ee'), 6)
    o.append(g.objet('glacons'))
    return o


def cabane(x, y, W, D, H, h, coul_toit, rz=0.0, seed=1, rondins='#8a5a38', cheminee=True):
    """Cabane en rondins, façade vers -y, toit enneigé, fenêtres qui s'allument."""
    r = 0.04
    n = max(3, round(H / (2 * r * 0.92)))
    pas = H / n
    o = []
    for k in range(n):
        z = pas * (k + 0.5)
        c = mat([rondins, '#7d5032', '#946342'][k % 3], 0.85)
        for s in (-1, 1):
            o.append(cyl(r, W + 0.12, (0, s * D / 2, z), c, n=10, rot=(0, math.radians(90), 0)))
            o.append(cyl(r, D + 0.12, (s * W / 2, 0, z + pas * 0.5 if k < n - 1 else z), c, n=10, rot=(math.radians(90), 0, 0)))
    o.append(pave((W - 0.02, D - 0.02, H), (0, 0, H / 2), mat('#5e3c26', 0.9)))
    zb = H + h * (1 - D / (D + 0.28)) - 0.035
    for s in (-1, 1):  # pignons
        o.append(maille([(s * W / 2, -D / 2, H - 0.05), (s * W / 2, D / 2, H - 0.05), (s * W / 2, D / 2, zb), (s * W / 2, 0, H + h - 0.035), (s * W / 2, -D / 2, zb)], [(0, 1, 2, 3, 4)], mat('#946342', 0.85), 'pignon'))
    fy = -D / 2 - r
    o.append(pave((0.2, 0.03, H * 0.72), (-W * 0.16, fy - 0.005, H * 0.37), mat('#3f6f7d', 0.7)))
    o.append(sphere(0.012, (-W * 0.16 + 0.065, fy - 0.027, H * 0.36), mat('#e9c46a', 0.4, 0.6), n=8))
    for wx, wy, a in ((W * 0.24, fy, 0), (-W / 2 - r, 0, 90), (W / 2 + r, 0, 90), (-W * 0.2, D / 2 + r, 0), (W * 0.22, D / 2 + r, 0)):
        o.append(pave((0.2, 0.025, 0.19), (wx, wy, H * 0.58), mat('#efe3cd', 0.8), a))
        o.append(nomme(pave((0.15, 0.034, 0.14), (wx, wy, H * 0.58), mat('#ffd98a', 0.4, 0, 0.7), a), 'vitre-refuge'))
        o.append(pave((0.016, 0.04, 0.15), (wx, wy, H * 0.58), mat('#efe3cd', 0.8), a))
        o.append(coussin(0.21, 0.05, 0.03, (wx * 1.01, wy * 1.02, H * 0.58 - 0.095), a))
    if cheminee:
        o.append(pave((0.15, 0.15, h + 0.24), (W * 0.27, D * 0.2, H + (h + 0.2) / 2), mat_pierre('CheminHiver', '#a9a196', '#7f776c', (0.09, 0.045))))
        o.append(tas(W * 0.27, D * 0.2, 0.09, 0.05, 4, H + h + 0.22))
    o += toit_neige(W + 0.3, D + 0.28, h, H, coul_toit, seed=seed)
    return groupe(o, x, y, 0.03, rz)


def houx(x, y, r, seed=1):
    """Buisson persistant à baies rouges, poudré de neige."""
    m = Masse(seed)
    for k in range(4):
        a = k / 4 * math.tau + seed
        d = 0 if k == 0 else r * 0.45
        br = r * (0.75 if k == 0 else 0.58)
        c = Vector((x + math.cos(a) * d, y + math.sin(a) * d, br * 0.55))
        m.boule(c, (br, br, br * 0.85), SAPIN, int(620 * (br / 0.3) ** 2), 0.034, (x, y, 0), fleurs=['#a01822', '#c8202c', '#e23a40'], part=0.16)
        for _ in range(int(420 * (br / 0.3) ** 2)):
            q = m.alea()
            if q.z < 0.45:
                continue
            m.feuille(c + Vector((q.x * br, q.y * br, q.z * br * 0.85)) * 1.06, q + m.alea() * 0.4, 0.036, m.teinte(NEIGE, 0.4 + 0.6 * m.rnd.random()), (q + Vector((0, 0, 0.6))).normalized(), 5)
    return m.objet('houx')


def bonhomme(x, y, s=1.0, rz=0.0, chapeau='#23262e', echarpe='#c1272d', z=EP * 0.5):
    """Bonhomme de neige, tourné vers -y."""
    n, noir = mat_neige(), mat('#23262e', 0.7)
    o = [sphere(0.4, (0, 0, 0.34), n, (1, 1, 0.92), 28), sphere(0.29, (0, 0, 0.83), n, (1, 1, 0.94), 26), sphere(0.205, (0, 0, 1.215), n, n=24)]
    for zb, yb in ((0.72, -0.268), (0.83, -0.285), (0.94, -0.265)):
        o.append(sphere(0.024, (0, yb, zb), noir, n=8))
    for c in (-1, 1):
        o.append(sphere(0.022, (c * 0.075, -0.186, 1.265), noir, n=8))
    for k in range(5):
        a = (k - 2) * 0.3
        o.append(sphere(0.0125, (math.sin(a) * 0.12, -0.182 + abs(a) * 0.022, 1.135 + abs(a) ** 2 * 0.05), noir, n=6))
    o.append(cyl(0.034, 0.2, (0, -0.28, 1.205), mat('#ee7a22', 0.7), n=10, r2=0.003, rot=(math.radians(92), 0, 0)))
    # écharpe : tour de cou et deux pans
    bpy.ops.mesh.primitive_torus_add(major_radius=0.175, minor_radius=0.045, major_segments=26, minor_segments=10, location=(0, 0, 1.045))
    o.append(_fini(bpy.context.active_object, mat(echarpe, 0.85), True)); o[-1].scale = (1, 1, 0.95)
    for dx, L, t in ((0.1, 0.34, 8), (0.16, 0.26, 20)):
        p = pave((0.08, 0.03, L), (dx + 0.02, -0.232 - L * 0.12, 1.0 - L / 2), mat(echarpe, 0.85)); p.rotation_euler = (math.radians(-17), math.radians(-t), 0)
        o.append(p)
        q = pave((0.082, 0.032, 0.035), (dx + 0.02 + math.sin(math.radians(t)) * L * 0.28, -0.232 - L * 0.2, 1.0 - L * 0.78), mat('#f3ede0', 0.85)); q.rotation_euler = p.rotation_euler
        o.append(q)
    o += [cyl(0.24, 0.025, (0, 0, 1.365), mat(chapeau, 0.7), n=24), cyl(0.15, 0.25, (0, 0, 1.385), mat(chapeau, 0.7), n=22, r2=0.165), cyl(0.156, 0.05, (0, 0, 1.392), mat(echarpe, 0.8), n=22)]
    m = Masse(9)
    ec = lin('#5b4034')
    for c in (-1, 1):
        A = [Vector((c * 0.24, -0.02, 0.9)), Vector((c * 0.45, -0.07, 1.02)), Vector((c * 0.62, -0.1, 1.2))]
        m.branche(A, 0.022, 0.012, ec, 6)
        for d in (Vector((c * 0.09, 0, 0.05)), Vector((c * 0.01, -0.02, 0.11)), Vector((c * -0.06, 0.0, 0.07))):
            m.branche([A[2] - Vector((c * 0.02, 0, 0.03)), A[2] + d], 0.01, 0.005, ec, 5)
    o.append(m.objet('bras'))
    return groupe(o, x, y, z, rz, s)


def cristal(x, y, h, r, penche=0.0, az=0.0, seed=1, m=None):
    """Aiguille de glace à six faces."""
    rnd = random.Random(seed)
    v = [(math.cos(k / 6 * math.tau) * r * q, math.sin(k / 6 * math.tau) * r * q, z) for q, z in ((0.8, -0.05), (1.0, h * 0.7)) for k in range(6)]
    v.append((r * rnd.uniform(-0.3, 0.3), r * rnd.uniform(-0.3, 0.3), h))
    f = [(k, (k + 1) % 6, 6 + (k + 1) % 6, 6 + k) for k in range(6)] + [(6 + k, 6 + (k + 1) % 6, 12) for k in range(6)]
    o = maille(v, f, m or mat_glace(), 'cristal')
    o.rotation_euler = (0, math.radians(penche), math.radians(az))
    o.location = (x, y, 0)
    return o


def gerbe(x, y, h, n=6, seed=1):
    rnd = random.Random(seed)
    cristal(x, y, h, h * 0.14, 3, rnd.uniform(0, 360), seed)
    for k in range(n):
        a = k / n * 360 + rnd.uniform(-20, 20)
        d = h * 0.17
        cristal(x + math.cos(math.radians(a)) * d, y + math.sin(math.radians(a)) * d, h * rnd.uniform(0.4, 0.75), h * rnd.uniform(0.07, 0.11), rnd.uniform(14, 32), a, seed * 10 + k)


def bonnet(p, s, coul):
    """Bonnet à pompon sur un personnage d'échelle s posé en p."""
    x, y, z = p
    return [cyl(0.1 * s, 0.1 * s, (x, y, z + 0.94 * s), mat(coul, 0.8), n=10, r2=0.05 * s), sphere(0.04 * s, (x, y, z + 1.06 * s), mat('#f3f6fa', 0.9), n=8)]


def passant(x, y, coul, bon, s=0.24, z=EP, pose='debout', rz=0):
    return personnage((x, y, z), coul, rz, pose, s) + bonnet((x, y, z), s, bon)


# ---------- Propositions, une case ----------
def h_sapin_noel():
    chemin([(0.0, -0.8), (0.12, -1.15), (0.0, -1.5)], larg=0.3, seed=1)
    neige(lambda x, y: 0.09 * math.exp(-((x / 0.75) ** 2 + ((y - 0.25) / 0.7) ** 2)), seed=1)
    ray, zz = sapin(0, 0.25, 2.25, 0.9, 0.3, seed=2, dens=950, taille=0.046, etages=8)
    # guirlande lumineuse en spirale
    pts = []
    for k in range(260):
        t = 0.02 + 0.93 * k / 259
        a = k / 259 * math.tau * 6.5
        r = ray(t) + 0.03
        pts.append((math.cos(a) * r, 0.25 + math.sin(a) * r, zz(t)))
    guirlande(pts, 150)
    rnd = random.Random(3)
    coul = ['#d42c36', '#e9b23a', '#3f8fd6', '#d42c36', '#e9e4da']
    n = 0
    for k in range(8):
        nb = max(3, 11 - k)
        for i in range(nb):
            t = (k + 0.1) / 8 + 0.01
            a = i / nb * math.tau + k * 0.7
            r = ray(t) * 1.0 + 0.015
            sphere(0.047 - 0.0022 * k, (math.cos(a) * r, 0.25 + math.sin(a) * r, zz(t) - 0.04), mat(coul[n % 5], 0.25, 0.35), n=12)
            n += 1
    etoile(0, 0.25, 2.33, 0.15)
    for x, y, s, c1, c2, rz, h in ((-0.62, -0.5, 0.26, '#c1272d', '#f0d27a', 12, 0.8), (-0.32, -0.66, 0.18, '#2f7d5b', '#e9e4da', -18, 1.0), (0.45, -0.6, 0.22, '#3b6fb5', '#e9e4da', 25, 0.7),
                                  (0.72, -0.4, 0.28, '#e9b23a', '#c1272d', -8, 0.75), (-0.88, -0.25, 0.17, '#7a57b5', '#f0d27a', 30, 0.9), (0.92, -0.08, 0.17, '#c1272d', '#e9e4da', 15, 1.1)):
        cadeau(x, y, s, c1, c2, rz, h)
    lampadaire(-0.5, -1.12); lampadaire(0.55, -1.12)
    houx(-1.1, 0.9, 0.2, 4); houx(1.12, 0.85, 0.2, 5)
    canne(-1.12, -0.75, 0.4, 0); canne(1.15, -0.72, 0.4, 180)


def h_bonhomme():
    chemin([(0.1, -0.75), (0.2, -1.1), (0.0, -1.5)], larg=0.26, seed=11)
    neige(lambda x, y: 0.07 * math.exp(-((x + 0.05) ** 2 + (y - 0.1) ** 2) / 0.35), seed=3)
    bonhomme(-0.1, 0.1, 1.08, 0)
    bonhomme(0.78, -0.38, 0.52, 8, '#2f6fb5', '#2f7d5b')
    sapin(-1.0, 1.0, 1.35, 0.42, 0.75, seed=12)
    sapin(0.95, 0.98, 1.6, 0.48, 0.75, seed=13)
    sapin(0.35, 1.18, 1.05, 0.33, 0.75, seed=14)
    luge(-0.95, -0.5, 35, 1.15)
    passant(-0.6, -0.72, '#e0662b', '#2f7d5b', 0.36)
    passant(1.12, -0.75, '#3b6fb5', '#e0b52b', 0.32)
    rnd = random.Random(15)
    for x, y, r in ((-1.18, 0.12, 0.085), (-1.05, 0.2, 0.07), (-1.13, 0.17, 0.0), (0.4, -0.85, 0.06), (0.52, -0.92, 0.045)):
        if r:
            sphere(r, (x, y, EP + r * 0.8), mat_neige(), n=14)
    houx(-1.18, -1.02, 0.17, 16)


def h_patinoire():
    chemin([(0.0, -1.0), (0.05, -1.25), (0.0, -1.5)], larg=0.3, seed=21)
    def d(x, y):  # distance signée à la glace (rectangle arrondi)
        qx, qy = abs(x) - 0.62, abs(y - 0.12) - 0.42
        return math.hypot(max(qx, 0), max(qy, 0)) + min(max(qx, qy), 0) - 0.45
    neige(lambda x, y: 0.10 * math.exp(-((d(x, y) - 0.13) / 0.09) ** 2) * (0 if abs(x) < 0.26 and y < -0.5 else 1), lambda x, y: d(x, y), seed=5)
    c = []
    for sx, sy, a0 in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)):
        for k in range(9):
            a = math.radians(a0 + k / 8 * 90)
            c.append((sx * 0.62 + math.cos(a) * 0.49, 0.12 + sy * 0.42 + math.sin(a) * 0.49))
    forme_plane(c, 0.018, mat_patinoire(), 'sol-glace')
    rayures(30, lambda x, y: d(x, y) < -0.05, 25)
    for x, y, c1, c2, rz in ((-0.45, 0.3, '#d6335c', '#e9e4da', 20), (0.1, -0.1, '#3b6fb5', '#e0b52b', 60), (0.28, -0.02, '#e0b52b', '#c1272d', 60), (0.68, 0.45, '#2f7d5b', '#c1272d', -30), (-0.72, -0.28, '#7a57b5', '#e9e4da', 0)):
        passant(x, y, c1, c2, 0.32, 0.02, 'debout', rz)
        for s in (-1, 1):
            pave((0.012, 0.1, 0.012), (x + s * 0.02, y, 0.026), mat('#c9d3dc', 0.3, 0.7), rz)
    # mâts et guirlandes
    M = [(-1.17, -0.68), (1.17, -0.68), (1.17, 0.95), (-1.17, 0.95)]
    fer = mat('#5d3b27', 0.8)
    for x, y in M:
        cyl(0.022, 1.0, (x, y, 0), fer, n=8)
        nomme(cyl(0.04, 0.085, (x, y, 1.0), mat('#ffdf9a', 0.6, 0, 1.2), n=8, lisse=False), 'lantern-mat')
        cyl(0.058, 0.045, (x, y, 1.085), fer, n=8, r2=0.012, lisse=False)
        tas(x, y, 0.05, 0.035, 3, 1.1)
    for k in range(4):
        a, b = Vector((*M[k], 0.97)), Vector((*M[(k + 1) % 4], 0.97))
        L = [a.lerp(b, i / 16) - Vector((0, 0, 0.22 * math.sin(i / 16 * math.pi))) for i in range(17)]
        f = Charpente(); f.polyligne(L, 0.006); f.objet('fil', mat('#2b2f36'))
        guirlande(L, 18)
    banc_neige(-0.72, -1.16, 0)
    sapin(0.95, 1.28, 0.9, 0.24, 0.8, seed=22); sapin(-0.95, 1.27, 1.05, 0.26, 0.8, seed=23)
    houx(0.78, -1.17, 0.15, 24)


def h_igloo():
    chemin([(0.0, -0.95), (-0.1, -1.2), (0.0, -1.5)], larg=0.26, seed=31)
    cx, cy, R = -0.12, 0.4, 0.78
    trou = lambda x, y: math.hypot(x - 0.95, y + 0.72) - 0.2
    neige(lambda x, y: 0.09 * math.exp(-((math.hypot(x - cx, y - cy) - 0.82) / 0.13) ** 2), trou, seed=7)
    joint, blanc = mat('#a3c3de', 0.8), mat_neige()
    sphere(R * 0.965, (cx, cy, 0.0), joint, n=40)
    v, f = [], []
    def bloc(pts, dehors):  # bloc de neige : face bombée et chants
        i = len(v)
        v.extend(p + dehors * 0.0 for p in pts); v.extend(p - dehors * 0.05 for p in pts)
        f.append((i, i + 1, i + 2, i + 3))
        for k in range(4):
            f.append((i + k, i + 4 + k, i + 4 + (k + 1) % 4, i + (k + 1) % 4))
    rangs = 7
    for r in range(rangs):
        a0, a1 = r / rangs * 88, (r + 1) / rangs * 88
        e0, e1 = math.radians(a0 + 0.55), math.radians(a1 - 0.55)
        nb = max(5, round(17 * math.cos(math.radians((a0 + a1) / 2))))
        for k in range(nb):
            b0, b1 = (k + r * 0.5) / nb * math.tau, (k + 1 + r * 0.5) / nb * math.tau
            g = 0.007 / max(0.15, math.cos((e0 + e1) / 2))
            for u in range(3):  # subdivisé pour suivre la rondeur
                c0, c1 = b0 + g + (b1 - b0 - 2 * g) * u / 3, b0 + g + (b1 - b0 - 2 * g) * (u + 1) / 3
                P = lambda e, a: Vector((cx + R * math.cos(e) * math.cos(a), cy + R * math.cos(e) * math.sin(a), R * math.sin(e)))
                q = [P(e0, c0), P(e0, c1), P(e1, c1), P(e1, c0)]
                bloc(q, (sum(q, Vector()) / 4 - Vector((cx, cy, 0))).normalized())
    # tunnel d'entrée, en arceaux
    for j in range(3):
        y1, y0 = cy - 0.62 - j * 0.16, cy - 0.62 - (j + 1) * 0.16 + 0.013
        for k in range(7):
            a0, a1 = math.radians(k / 7 * 180 + 1.6), math.radians((k + 1) / 7 * 180 - 1.6)
            r = 0.33
            q = [Vector((cx + math.cos(a) * r, y, math.sin(a) * r * 1.12)) for a, y in ((a0, y0), (a1, y0), (a1, y1), (a0, y1))]
            bloc(q, Vector((math.cos((a0 + a1) / 2), 0, math.sin((a0 + a1) / 2))))
    maille(v, f, blanc, 'igloo')
    o = cyl(0.31, 0.5, (cx, cy - 0.83, 0), joint, n=28, rot=(math.radians(90), 0, 0)); o.scale = (1, 1.12, 1)
    # façade de l'entrée : arche claire et intérieur chaud
    ya = cy - 1.1
    n = 16
    A = [(math.cos(k / n * math.pi), math.sin(k / n * math.pi) * 1.12) for k in range(n + 1)]
    maille([(cx + a * 0.335, ya, b * 0.335) for a, b in A] + [(cx + a * 0.225, ya, b * 0.225) for a, b in A], [(k, k + 1, n + 2 + k, n + 1 + k) for k in range(n)], blanc, 'arche')
    nomme(maille([(cx + a * 0.23, ya + 0.004, b * 0.23) for a, b in A], [tuple(range(n + 1))], mat('#c98a4a', 0.8, 0, 0.35), 'fond'), 'vitre-igloo')
    pingouin(0.62, -0.55, 40, 1.15, '#c1272d'); pingouin(1.12, -0.3, -25, 0.95); pingouin(-0.88, -0.75, -15, 1.05, '#2f7d5b'); pingouin(-1.1, -0.62, 20, 0.72)
    # trou de pêche
    forme_plane([(0.95 + math.cos(k / 24 * math.tau) * 0.23, -0.72 + math.sin(k / 24 * math.tau) * 0.23) for k in range(24)], 0.012, mat_eau(), 'sol-eau')
    b = Charpente(); b.polyligne([Vector((0.72, -0.63, 0.24)), Vector((0.86, -0.69, 0.42)), Vector((0.94, -0.72, 0.45))], 0.012); b.objet('canne-peche', mat('#7a4a2c'))
    b = Charpente(); b.poutre((0.94, -0.72, 0.45), (0.94, -0.72, 0.01), 0.005); b.objet('fil', mat('#e4ecf4'))
    lampadaire(-0.6, -1.1, 0.5)
    for x, y, rz in ((0.98, 0.85, 20), (1.1, 1.02, 60), (1.0, 0.98, 0)):
        pave((0.2, 0.15, 0.13), (x, y, EP + 0.06), mat_glace(), rz)
    pave((0.2, 0.15, 0.13), (1.02, 0.93, EP + 0.19), mat_glace(), 35)
    gerbe(-1.15, 1.05, 0.5, 5, 32)
    sapin(1.15, 0.35, 0.85, 0.25, 0.85, seed=33)


def h_sapins():
    chemin([(-0.2, -0.55), (0.12, -0.95), (-0.05, -1.25), (0.0, -1.5)], larg=0.26, seed=41)
    neige(lambda x, y: 0.10 * math.exp(-((x - 0.3) ** 2 + (y - 0.6) ** 2) / 0.5), seed=9)
    for i, (x, y, h, r) in enumerate(((0.12, 0.72, 2.2, 0.62), (-0.78, 0.92, 1.75, 0.5), (0.95, 0.78, 1.6, 0.46), (-1.08, 0.12, 1.25, 0.36), (1.12, -0.1, 1.05, 0.32), (-1.12, -0.92, 0.75, 0.25))):
        sapin(x, y, h, r, 0.8, seed=42 + i)
    cerf(0.42, -0.28, 215, 1.0, seed=50)
    cerf(-0.38, 0.02, -40, 0.68, seed=51)
    rocher_neige(0.85, -0.85, 0.24, 52); rocher_neige(1.1, -0.98, 0.14, 53); rocher_neige(-0.72, -0.62, 0.16, 54)
    # souche enneigée
    cyl(0.12, 0.17, (-0.62, -1.02, 0), mat('#6a4a34', 0.95), n=12); tas(-0.62, -1.02, 0.12, 0.07, 55, 0.16)
    houx(0.55, -1.12, 0.14, 56)


def h_cascade():
    """Cascade de glace à grimper, au piolet."""
    chemin([(0.0, -0.95), (0.1, -1.2), (0.0, -1.5)], larg=0.28, seed=61)
    bassin = lambda x, y: math.hypot((x + 0.05) / 0.68, (y + 0.5) / 0.36) - 1
    neige(lambda x, y: 0.05 * doux((y - 0.1) / 0.8), lambda x, y: bassin(x, y) * 0.4, seed=11)
    forme_plane(contour_organique(-0.05, -0.5, 0.72, 0.4, 3, ampl=0.05), 0.016, mat_patinoire(), 'sol-glace')
    n1, n2 = 58, 42
    rnd = random.Random(62)
    v, f = [], []
    def roc(x, y):
        z = 0.0
        for k, h in enumerate((0.72, 0.66, 0.62)):
            av = 0.02 + 0.2 * k + 0.2 * bruit.noise(Vector((x * 1.5, k * 5.1, 2))) + 0.09 * bruit.noise(Vector((x * 5, k * 3.3, 7))) + 0.32 * max(0, abs(x) - 0.75)
            cote = 1.26 - 0.2 * k + 0.16 * bruit.noise(Vector((y * 2, k * 4.4, 11)))
            m_ = min(y - av, cote - abs(x), 1.36 - 0.04 * k - y)
            z += h * doux(m_ / 0.11)
        return z
    for j in range(n2 + 1):
        for i in range(n1 + 1):
            x = -1.42 + 2.84 * i / n1 + (rnd.uniform(-0.014, 0.014) if 0 < i < n1 else 0)
            y = -0.4 + 1.82 * j / n2 + (rnd.uniform(-0.012, 0.012) if 0 < j < n2 else 0)
            z = roc(x, y)
            v.append((x, y, z + (0.07 * bruit.noise(Vector((x * 4, y * 4, 3))) if z > 0.05 else -0.05)))
    for j in range(n2):
        for i in range(n1):
            q = (j * (n1 + 1) + i, j * (n1 + 1) + i + 1, (j + 1) * (n1 + 1) + i + 1, (j + 1) * (n1 + 1) + i)
            if max(v[a][2] for a in q) > 0:
                f += [q[:3], (q[0], q[2], q[3])] if (i + j) % 2 else [(q[0], q[1], q[3]), q[1:]]
    fal = maille(v, f, mat_roche('#7d7b84'), 'falaise')
    # parois découpées puis bousculées : reliefs de roche plutôt que murs lisses
    import bmesh
    for lim in (0.3, 0.16):
        bm = bmesh.new(); bm.from_mesh(fal.data)
        bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if e.calc_length() > lim], cuts=1 if lim < 0.2 else 2, use_grid_fill=False)
        bmesh.ops.triangulate(bm, faces=[q for q in bm.faces if len(q.verts) > 3])
        bm.to_mesh(fal.data); bm.free()
    for q in fal.data.vertices:
        if q.co.z > 0.04:
            p = q.co * 2.6
            q.co += Vector((bruit.noise(p + Vector((9, 0, 0))) * 0.13, bruit.noise(p + Vector((0, 7, 3))) * 0.15, bruit.noise(p) * 0.03))
    def paroi(x, z):  # où commence la roche, vue de face, à cette hauteur
        y = -0.4
        while y < 1.2 and roc(x, y) < z:
            y += 0.02
        return y
    # la glace : colonnes et draperies qui descendent des terrasses
    m, glace = Masse(70), mat_glace()
    rnd = random.Random(71)
    def draperie(xc, larg, haut, pied, n, r):
        for k in range(n):
            u = rnd.uniform(-1, 1)
            h1 = haut - 0.16 * u * u * haut - rnd.random() * 0.06
            bas = pied if rnd.random() < 0.72 else rnd.uniform(pied + 0.1, pied + 0.5 * (haut - pied))
            y0 = rnd.uniform(-0.05, 0.05) + 0.05 * u * u
            P, prec = [], 9.0
            for i in range(10):
                z = h1 + (bas - h1) * i / 9
                q = 1 - (z - pied) / (haut - pied)
                X = xc + u * larg * (1 + 0.35 * q)
                prec = min(prec - (haut - pied) * 0.012, paroi(X, max(0.05, z - 0.04)) - 0.09 - (haut - pied) * 0.08 * q ** 2)
                P.append(Vector((X + rnd.uniform(-0.01, 0.01), prec + y0, z)))
            r0 = r * rnd.uniform(0.7, 1.25)
            m.branche(P, r0, r0 * 1.35 if bas == pied else 0.004, lin('#ffffff'), 8)
            m.coeur(P[0], (r0, r0, r0 * 0.8), lin('#ffffff'), 8, 5)
            m.branche([P[0], P[0] + Vector((0, 0.3, 0.0))], r0 * 0.95, r0 * 0.5, lin('#ffffff'), 7)
    draperie(-0.03, 0.34, 1.97, 0.0, 80, 0.055)
    draperie(0.72, 0.12, 1.36, 0.66, 18, 0.03)
    draperie(-0.74, 0.14, 1.36, 0.66, 20, 0.03)
    o = m.objet('glace'); o.data.materials.clear(); o.data.materials.append(glace)
    yg = lambda x, z: min(q.co.y for q in o.data.vertices if abs(q.co.x - x) < 0.05 and abs(q.co.z - z) < 0.12)
    ya, yb, yc = yg(0.12, 1.0) - 0.05, yg(0.1, 1.5) - 0.02, yg(0.06, 1.9) - 0.02
    # grimpeurs encordés, piolets en main
    for x, y, z, c, cq in ((0.12, ya, 0.98, '#e0662b', '#e0b52b'), (-0.52, -0.62, 0.02, '#3b6fb5', '#c1272d')):
        haut = z > 0.5
        personnage((x, y, z), c, 0, 'grimpe' if haut else 'debout', 0.3)
        sphere(0.031, (x, y, z + 0.288), mat(cq, 0.4), n=12)
        if haut:
            for s in (-1, 1):
                b = Charpente(); b.poutre((x + s * 0.036, y, z + 0.33), (x + s * 0.045, y + 0.02, z + 0.42), 0.01); b.poutre((x + s * 0.045, y - 0.03, z + 0.42), (x + s * 0.045, y + 0.07, z + 0.41), 0.01); b.objet('piolet', mat('#2b2f36', 0.4, 0.5))
    b = Charpente(); b.polyligne([Vector((0.12, ya - 0.03, 1.11)), Vector((0.1, yb, 1.5)), Vector((0.06, yc, 1.98))], 0.011); b.polyligne([Vector((0.13, ya - 0.05, 1.09)), Vector((-0.15, ya - 0.24, 0.5)), Vector((-0.5, -0.64, 0.16))], 0.011); b.objet('corde', mat('#e23a40', 0.7))
    sapin(-1.12, -0.35, 1.05, 0.3, 0.8, seed=75); sapin(1.12, -0.42, 0.85, 0.26, 0.8, seed=76)
    rocher_neige(0.85, -0.78, 0.17, 77); rocher_neige(-0.9, -0.95, 0.14, 78)
    gerbe(0.62, -1.02, 0.28, 4, 79)


def h_refuge():
    chemin([(-0.05, -0.12), (0.05, -0.55), (-0.1, -1.05), (0.0, -1.5)], larg=0.3, seed=81)
    neige(lambda x, y: 0.08 * math.exp(-((x - 0.1) ** 2 + (y - 0.5) ** 2) / 0.6), seed=13)
    cabane(0.1, 0.42, 1.15, 0.8, 0.52, 0.52, '#7d3b2e', seed=82)
    lampadaire(-0.45, -0.62)
    # bûches rangées, sous la neige
    for i in range(4):
        for j in range(3 - i // 2):
            cyl(0.045, 0.32, (0.98, -0.32 + i * 0.0 + j * 0.093 + (i % 2) * 0.046, 0.1 + i * 0.08), mat(['#9a6a3f', '#8a5c36'][(i + j) % 2]), n=9, rot=(0, math.radians(90), 0))
    q = tas(0, 0, 1, 1, 6); q.scale = (0.17, 0.17, 0.05); q.location = (0.98, -0.25, 0.4)
    # skis et bâtons plantés
    for k, (x, c) in enumerate(((-0.72, '#d42c36'), (-0.64, '#d42c36'), (-0.98, '#3b6fb5'), (-0.9, '#3b6fb5'))):
        p = pave((0.05, 0.012, 0.62), (x, -0.28 + (k // 2) * 0.12, 0.33), mat(c, 0.4)); p.rotation_euler = (math.radians(9), math.radians(4 if k % 2 else -4), 0)
    luge(0.72, -0.85, -30, 1.1)
    bonhomme(-0.92, -0.82, 0.42, 10, '#7a4a2c', '#e0b52b')
    sapin(-1.08, 0.75, 1.75, 0.45, 0.8, seed=83); sapin(1.15, 1.08, 1.4, 0.36, 0.8, seed=84); sapin(-0.55, 1.22, 1.15, 0.32, 0.8, seed=85)
    rocher_neige(1.14, -1.05, 0.15, 86)


def h_arbre_givre():
    chemin([(0.35, -0.65), (0.05, -0.95), (0.1, -1.25), (0.0, -1.5)], larg=0.28, seed=91)
    neige(lambda x, y: 0.1 * math.exp(-((x + 0.02) ** 2 + (y - 0.25) ** 2) / 0.35), seed=15)
    arbre(0.0, 0.25, 2.1, 0.92, GIVRE, seed=93, n_boules=11, ecorce='#6d625f', taille=0.024, cotes=5, pen=0.1, densite=430, fleurs=['#c4e2f7', '#e8f4fc'], part=0.2)
    m = Masse(94)  # cristaux de givre suspendus
    for k in range(150):
        a, d = m.rnd.uniform(0, math.tau), m.rnd.uniform(0.45, 1.0)
        p = Vector((0.04 + math.cos(a) * d, 0.27 + math.sin(a) * d, 1.42 - 0.3 * d + m.rnd.uniform(-0.1, 0.05)))
        if max(abs(p.x), abs(p.y)) > LIMITE:
            continue
        m.branche([p, p - Vector((0, 0, m.rnd.uniform(0.06, 0.2)))], 0.012, 0.001, lin('#a9d2f0'), 5)
    m.objet('cristaux')
    petales(0, 0.1, 1.2, 1.1, 260, GIVRE, 95, 0.018, EP + 0.02)
    banc_neige(0.62, -0.42, 12)
    lampadaire(1.1, -0.35)
    houx(-1.02, 0.95, 0.24, 96); houx(1.08, 0.95, 0.2, 97); houx(-0.75, -1.0, 0.18, 98)
    gerbe(-1.08, -0.35, 0.34, 5, 99)
    # rouges-gorges
    for x, y, z, rz in ((0.5, -0.42, 0.18, 200), (-0.5, -0.75, EP, 30), (-0.36, -0.86, EP, 80)):
        o = [sphere(0.036, (0, 0, 0.038), mat('#7a5a42', 0.8), (1.25, 0.9, 0.95), 12), sphere(0.027, (0.022, 0, 0.034), mat('#e0582b', 0.8), (1, 0.95, 1.05), 10),
             sphere(0.024, (0.03, 0, 0.074), mat('#7a5a42', 0.8), n=10), cyl(0.005, 0.02, (0.06, 0, 0.072), mat('#2b2320'), n=5, r2=0.001, rot=(0, math.radians(90), 0)), pave((0.05, 0.022, 0.008), (-0.055, 0, 0.048), mat('#5f4433', 0.8))]
        groupe(o, x, y, z, rz)


def h_traineau():
    chemin([(0.45, -0.85), (0.1, -1.15), (0.0, -1.5)], larg=0.26, seed=101)
    neige(lambda x, y: -0.03 * math.exp(-((abs(y - 0.08) - 0.13) / 0.03) ** 2) * (1 if x > -0.1 else 0) + 0.05 * math.exp(-((y - 1.0) / 0.3) ** 2), seed=17)
    rouge, orr = mat('#b51f2b', 0.45), mat('#e2ab3a', 0.35, 0.5)
    prof = [(-0.42, 0.16), (-0.52, 0.34), (-0.5, 0.42), (-0.4, 0.4), (-0.3, 0.3), (-0.1, 0.26), (0.08, 0.3), (0.2, 0.44), (0.3, 0.62), (0.4, 0.66), (0.43, 0.58), (0.38, 0.3), (0.32, 0.16)]
    o = []
    for s in (-1, 1):
        y0, y1 = s * 0.23, s * 0.26
        n = len(prof)
        v = [(x, y0, z) for x, z in prof] + [(x, y1, z) for x, z in prof]
        o.append(maille(v, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(k, (k + 1) % n, n + (k + 1) % n, n + k) for k in range(n)], rouge, 'flanc'))
        L = Charpente(); L.polyligne([Vector((x, s * 0.245, z)) for x, z in prof[1:11]], 0.035, 0.028); o.append(L.objet('lisere', orr))
        p = Charpente(); p.polyligne([Vector((0.5, s * 0.2, 0.03)), Vector((-0.45, s * 0.2, 0.02)), Vector((-0.62, s * 0.2, 0.07)), Vector((-0.7, s * 0.2, 0.18)), Vector((-0.66, s * 0.2, 0.28)), Vector((-0.58, s * 0.2, 0.27))], 0.028)
        for x in (-0.28, 0.25):
            p.poutre((x, s * 0.2, 0.02), (x, s * 0.2, 0.18), 0.024)
        o.append(p.objet('patin', orr))
    o.append(pave((0.8, 0.48, 0.03), (-0.03, 0, 0.17), rouge))
    a = pave((0.03, 0.48, 0.36), (0.37, 0, 0.42), rouge); a.rotation_euler = (0, math.radians(12), 0); o.append(a)
    a = pave((0.03, 0.48, 0.2), (-0.46, 0, 0.27), rouge); a.rotation_euler = (0, math.radians(-25), 0); o.append(a)
    # hotte et cadeaux
    o.append(sphere(0.2, (0.17, 0, 0.44), mat('#8a5a38', 0.9), (0.85, 1.0, 1.15), 18)); o.append(cyl(0.07, 0.09, (0.17, 0, 0.63), mat('#8a5a38', 0.9), n=12, r2=0.11))
    avant = set(bpy.data.objects)
    cadeau(0.14, 0.03, 0.12, '#2f7d5b', '#f0d27a', 20, 1.0, 0.68); cadeau(0.05, -0.13, 0.12, '#3b6fb5', '#e9e4da', -10, 0.9, 0.3); cadeau(0.24, -0.09, 0.09, '#e0b52b', '#c1272d', 30, 1.1, 0.66)
    o += [q for q in bpy.data.objects if q not in avant]
    # le Père Noël
    px = -0.2
    o += [cyl(0.105, 0.22, (px, 0, 0.27), mat('#c1272d', 0.75), n=14, r2=0.075), cyl(0.112, 0.035, (px, 0, 0.26), mat('#eef3f8', 0.9), n=14), sphere(0.062, (px, 0, 0.54), mat('#f1c27d', 0.6), n=14),
          sphere(0.062, (px - 0.022, 0, 0.505), mat('#eef3f8', 0.9), (0.8, 1.0, 1.05), 12), cyl(0.068, 0.028, (px, 0, 0.568), mat('#eef3f8', 0.9), n=14), cyl(0.058, 0.13, (px, 0, 0.59), mat('#c1272d', 0.75), n=12, r2=0.012), sphere(0.024, (px, 0, 0.725), mat('#eef3f8', 0.9), n=10)]
    for s in (-1, 1):
        b = Charpente(); b.poutre((px, s * 0.085, 0.44), (px - 0.13, s * 0.09, 0.4), 0.05); o.append(b.objet('bras', mat('#c1272d', 0.75)))
    groupe(o, 0.62, 0.08, EP - 0.02, 0, 1.12)
    for x, y in ((-0.42, 0.24), (-0.42, -0.1), (-1.0, 0.24), (-1.0, -0.1)):
        cerf(x, y, 180, 0.88, renne=True, seed=int(x * 10 + y * 50) + 40)
    r = Charpente()
    for y in (0.24, -0.1):
        r.polyligne([Vector((0.48, 0.07 + (y - 0.07) * 0.6, 0.52)), Vector((-0.25, y, 0.4)), Vector((-0.56, y, 0.41)), Vector((-1.12, y, 0.41))], 0.012)
    r.objet('renes', mat('#5b3626', 0.8))
    sapin(-1.0, 1.05, 1.5, 0.4, 0.8, seed=103); sapin(-0.3, 1.15, 1.1, 0.32, 0.8, seed=104); sapin(1.12, 1.1, 1.3, 0.35, 0.8, seed=105)
    lampadaire(-0.55, -0.95); lampadaire(1.15, -0.75)
    canne(0.62, -1.15, 0.36, 180); canne(-1.15, -0.72, 0.36, 0)
    cadeau(-0.95, -1.05, 0.16, '#7a57b5', '#f0d27a', 20)


# ---------- Propositions, 2 × 2 ----------
def echoppe(x, y, rz, c1, c2, produits, seed=1):
    """Chalet de marché de Noël : comptoir garni, auvent rayé, toit enneigé, guirlande."""
    W, D, H = 1.0, 0.62, 0.62
    bois, clair = mat('#8a5a38', 0.85), mat('#a9743f', 0.85)
    o = [pave((W, D, 0.04), (0, 0, 0.04), bois), pave((W, 0.04, H), (0, D / 2 - 0.02, H / 2 + 0.03), bois), pave((W, 0.05, 0.27), (0, -D / 2 + 0.03, 0.16), clair), pave((W + 0.08, 0.15, 0.03), (0, -D / 2, 0.31), bois)]
    for s in (-1, 1):
        o.append(pave((0.04, D, H * 0.55), (s * (W / 2 - 0.02), 0, 0.2), bois))
        for yy in (-1, 1):
            o.append(pave((0.055, 0.055, H), (s * (W / 2 - 0.02), yy * (D / 2 - 0.02), H / 2 + 0.03), bois))
        zb = H + 0.02 + 0.32 * (1 - D / (D + 0.2)) - 0.03
        o.append(maille([(s * W / 2, -D / 2, H), (s * W / 2, D / 2, H), (s * W / 2, D / 2, zb), (s * W / 2, 0, H + 0.31), (s * W / 2, -D / 2, zb)], [(0, 1, 2, 3, 4)], clair, 'pignon'))
    for k in range(10):  # auvent festonné
        p = pave((W * 1.12 / 10, 0.26, 0.016), (-W * 0.56 + (k + 0.5) * W * 0.112, -D / 2 - 0.13, H - 0.035), mat(c1 if k % 2 else c2, 0.8)); p.rotation_euler = (math.radians(24), 0, 0)
        o.append(p)
    rnd = random.Random(seed)
    for k in range(13):
        q = Vector((-W * 0.42 + k * W * 0.07, -D / 2 + rnd.uniform(-0.03, 0.03), 0.345))
        c = produits[k % len(produits)]
        o.append(sphere(0.03, q, mat(c, 0.5), n=10) if k % 3 else cyl(0.026, 0.07, (q.x, q.y, 0.325), mat(c, 0.6), n=10))
    o += personnage((0.05, 0.05, 0.08), rnd.choice(['#c1272d', '#2f7d5b', '#3b6fb5']), 0, 'debout', 0.44)
    o += bonnet((0.05, 0.05, 0.08), 0.44, '#c1272d')
    o.append(nomme(cyl(0.035, 0.07, (0.28, -D / 2 + 0.06, H - 0.12), mat('#ffdf9a', 0.6, 0, 1.2), n=8, lisse=False), 'lantern-echoppe'))
    L = [Vector((-W * 0.56 + i / 14 * W * 1.12, -D / 2 - 0.255, H - 0.1 - 0.025 * abs(math.sin(i / 14 * math.pi * 4)))) for i in range(15)]
    o += guirlande(L, 16)
    o += toit_neige(W + 0.16, D + 0.2, 0.32, H + 0.02, c1, seed=seed)
    return groupe(o, x, y, 0.0, rz, 1.12)


def h_marche_noel():
    dalle(4.7, 4.3, mat_paves(), 0.012, 0.03, 0, -0.1)
    chemin([(-1.65, -2.2), (-1.65, -2.8), (-1.65, -3.3)], larg=0.46, seed=111)
    chemin([(1.65, -2.2), (1.65, -2.8), (1.65, -3.3)], larg=0.46, seed=112)
    place = lambda x, y: max(abs(x) - 2.28, abs(y + 0.1) - 2.08)
    neige(None, place, seed=19)
    # sapin au centre, dans un bac
    cyl(0.62, 0.17, (0, 0.35, 0), mat_pierre('Bac', '#b9b2a6', '#8d867a', (0.2, 0.085)), n=24)
    tas(0, 0.35, 0.56, 0.07, 3, 0.16)
    ray, zz = sapin(0, 0.35, 3.3, 1.05, 0.28, seed=113, z=0.14, etages=10, dens=1200, taille=0.052)
    pts = []
    for k in range(380):
        t = 0.02 + 0.94 * k / 379
        a = k / 379 * math.tau * 8.5
        pts.append((math.cos(a) * (ray(t) + 0.035), 0.35 + math.sin(a) * (ray(t) + 0.035), zz(t)))
    guirlande(pts, 240)
    n = 0
    for k in range(10):
        nb = max(3, 14 - k)
        for i in range(nb):
            t = (k + 0.1) / 10 + 0.008
            a = i / nb * math.tau + k * 0.7
            sphere(0.062 - 0.0028 * k, (math.cos(a) * (ray(t) + 0.02), 0.35 + math.sin(a) * (ray(t) + 0.02), zz(t) - 0.05), mat(['#d42c36', '#e9b23a', '#e9e4da'][n % 3], 0.25, 0.35), n=12)
            n += 1
    etoile(0, 0.35, 3.56, 0.2)
    for x, y, s, c1, c2, rz in ((-0.78, -0.12, 0.26, '#c1272d', '#f0d27a', 15), (-0.5, -0.42, 0.2, '#3b6fb5', '#e9e4da', -20), (0.62, -0.32, 0.28, '#2f7d5b', '#f0d27a', 30), (0.88, 0.0, 0.18, '#e0b52b', '#c1272d', 0)):
        cadeau(x, y, s, c1, c2, rz, 0.85, 0.015)
    echoppe(-1.7, 1.55, 25, '#b51f2b', '#eef3f8', ['#c1272d', '#e9b23a', '#e9e4da'], 114)
    echoppe(0.0, 2.12, 0, '#2f7d5b', '#eef3f8', ['#b9793f', '#8a5a38', '#e9b23a'], 115)
    echoppe(1.7, 1.55, -25, '#b51f2b', '#eef3f8', ['#3b6fb5', '#d42c36', '#e9e4da'], 116)
    echoppe(-2.05, -0.75, 90, '#2f7d5b', '#eef3f8', ['#e0662b', '#e9b23a', '#c1272d'], 117)
    echoppe(2.05, -0.75, -90, '#b51f2b', '#eef3f8', ['#7a57b5', '#e9e4da', '#d42c36'], 118)
    # mâts et guirlandes tendues vers le sapin
    fer = mat('#31363d', 0.5, 0.4)
    for x, y in ((-2.2, -2.0), (2.2, -2.0), (-0.75, -2.0), (0.75, -2.0)):
        lampadaire(x, y, 1.0)
    for a, b in (((-2.2, -2.0, 1.02), (-0.75, -2.0, 1.02)), ((0.75, -2.0, 1.02), (2.2, -2.0, 1.02)), ((-0.75, -2.0, 1.02), (0.75, -2.0, 1.02))):
        L = [Vector(a).lerp(Vector(b), i / 16) - Vector((0, 0, 0.2 * math.sin(i / 16 * math.pi))) for i in range(17)]
        f = Charpente(); f.polyligne(L, 0.008); f.objet('fil', fer)
        guirlande(L, 16)
    for x, y, c, bn in ((-1.1, -1.35, '#3b6fb5', '#e0b52b'), (-0.9, -1.3, '#d6335c', '#e9e4da'), (0.35, -1.45, '#e0662b', '#2f7d5b'), (1.25, -1.2, '#2f7d5b', '#c1272d'), (1.1, 0.75, '#7a57b5', '#e9e4da'), (-1.25, 0.55, '#c1272d', '#3b6fb5'), (-1.5, -1.95, '#e0b52b', '#c1272d'), (1.6, -1.8, '#3b6fb5', '#e9e4da')):
        passant(x, y, c, bn, 0.44, 0.013)
    # brasero
    cyl(0.12, 0.17, (-0.1, -1.0, 0), mat('#2b2f36', 0.5, 0.4), n=12, r2=0.17)
    nomme(cyl(0.13, 0.12, (-0.1, -1.0, 0.16), mat('#ff7a1c', 0.6, 0, 0.8), n=8, r2=0.02, lisse=False), 'lantern-brasero')
    for i, (x, y, h, r) in enumerate(((-2.85, 2.75, 1.9, 0.5), (2.85, 2.75, 2.1, 0.52), (-1.0, 2.95, 1.3, 0.36), (1.05, 2.95, 1.4, 0.38), (-2.9, 0.75, 1.3, 0.36), (2.9, 0.75, 1.3, 0.36), (-2.85, -2.6, 1.1, 0.33), (2.85, -2.6, 1.1, 0.33))):
        sapin(x, y, h, r, 0.8, seed=120 + i)
    bonhomme(0.0, -2.72, 0.62, 0)
    houx(-0.8, -2.72, 0.2, 130); houx(0.8, -2.72, 0.2, 131)
    canne(-1.15, -2.55, 0.5, 180); canne(1.15, -2.55, 0.5, 0)


def h_piste_luge():
    """Colline de neige : piste de luge, téléski et petit chalet au sommet."""
    chemin([(1.65, -2.35), (1.8, -2.8), (1.65, -3.3)], larg=0.44, seed=141)
    PX = lambda y: 0.35 * math.sin(y * 1.25 + 0.4) - 0.15  # axe de la piste
    def H(x, y):
        c = 1.75 * doux((y + 2.3) / 4.2) * (1 - 0.5 * doux((y - 2.0) / 1.2))
        lat = 1 - doux((abs(x) - 1.35) / 1.6)
        fond = 1 - doux((y - 2.35) / 0.8)
        z = c * lat * fond
        if -2.3 < y < 2.0:  # piste creusée, bordée de bourrelets
            d = abs(x - PX(y))
            z += 0.07 * math.exp(-((d - 0.42) / 0.1) ** 2) - 0.06 * math.exp(-(d / 0.3) ** 4)
        return z
    neige(H, None, seed=21)
    sol = lambda x, y: EP + H(x, y)
    pente = lambda x, y: math.degrees(math.atan2(H(x, y + 0.15) - H(x, y - 0.15), 0.3))
    cabane(-0.15, 2.0, 1.05, 0.72, 0.5, 0.48, '#7d3b2e', 0, 142, cheminee=True)
    bpy.context.view_layer.update()
    dz = sol(-0.15, 1.75) - 0.05
    for o in list(bpy.context.scene.objects):
        if o.parent is None and o.type == 'MESH' and abs(o.matrix_world.translation.x + 0.15) < 0.75 and abs(o.matrix_world.translation.y - 2.0) < 0.65 and not o.name.startswith(('sol', 'herbe')):
            o.matrix_world = Matrix.Translation((0, 0, dz)) @ o.matrix_world
    # drapeaux du slalom
    for k, y in enumerate((1.25, 0.65, 0.05, -0.55, -1.15, -1.7)):
        s = 1 if k % 2 else -1
        x = PX(y) + s * 0.5
        z = sol(x, y)
        cyl(0.012, 0.42, (x, y, z - 0.03), mat('#e9e4da', 0.6), n=6)
        maille([(x, y, z + 0.38), (x, y, z + 0.24), (x + 0.2, y, z + 0.31)], [(0, 1, 2), (2, 1, 0)], mat('#d42c36' if k % 2 else '#3b6fb5', 0.7), 'fanion')
    # lugeurs
    for x0, y, c, bn, cl in ((0.05, 0.95, '#e0662b', '#2f7d5b', '#c1272d'), (-0.05, -0.25, '#3b6fb5', '#e0b52b', '#2f7d5b'), (0.05, -1.45, '#d6335c', '#e9e4da', '#3b6fb5')):
        x = PX(y) + x0
        o = luge(0, 0, 0, 1.0, 0, cl)
        for dy, cc, bb in ((0.06, c, bn),):
            o += [cyl(0.065, 0.17, (0, dy, 0.1), mat(cc, 0.75), n=10, r2=0.045), sphere(0.05, (0, dy, 0.31), mat('#f1c27d', 0.6), n=10), cyl(0.053, 0.05, (0, dy, 0.325), mat(bb, 0.8), n=10, r2=0.025), sphere(0.02, (0, dy, 0.39), mat('#eef3f8', 0.9), n=8), pave((0.09, 0.2, 0.05), (0, dy - 0.1, 0.115), mat('#2b2d42', 0.8))]
        bpy.context.view_layer.update()
        R = Matrix.Translation((x, y, sol(x, y) - 0.005)) @ Matrix.Rotation(math.radians(pente(x, y)), 4, 'X') @ Matrix.Scale(1.3, 4)
        for q in o:
            q.matrix_world = R @ q.matrix_world
        # traces derrière la luge
    # téléski
    fer = mat('#3f4750', 0.5, 0.4)
    T = [(1.45, -1.9), (1.45, -0.4), (1.35, 1.1)]
    S = []
    for x, y in T:
        z = sol(x, y)
        cyl(0.035, 1.0, (x, y, z - 0.05), fer, n=8)
        pave((0.5, 0.05, 0.05), (x, y, z + 0.95), fer)
        tas(x, y, 0.1, 0.035, 5, z + 0.975)
        S.append(Vector((x, y, z + 0.93)))
    for s in (-0.22, 0.22):
        c = Charpente(); c.polyligne([p + Vector((s, 0, 0)) for p in S], 0.012); c.objet('cable', mat('#22262b'))
    for k, t in enumerate((0.2, 0.75, 1.35, 1.8)):
        a, b = S[int(t)], S[int(t) + 1]
        p = a.lerp(b, t % 1) + Vector((-0.22, 0, 0))
        g = sol(p.x, p.y)
        c = Charpente(); c.poutre(p, (p.x, p.y - 0.06, g + 0.2), 0.01); c.objet('perche', mat('#22262b'))
        passant(p.x, p.y - 0.08, ['#e0b52b', '#7a57b5', '#2f7d5b', '#c1272d'][k], ['#c1272d', '#e9e4da', '#e0b52b', '#3b6fb5'][k], 0.36, g)
        for s in (-1, 1):
            q = pave((0.028, 0.34, 0.01), (p.x + s * 0.035, p.y - 0.06, g + 0.012), mat('#d42c36', 0.4)); q.rotation_euler = (math.radians(pente(p.x, p.y)), 0, 0)
    for i, (x, y, h, r) in enumerate(((-2.55, 1.6, 2.0, 0.55), (-1.95, 2.55, 1.8, 0.48), (-2.75, 0.3, 1.6, 0.45), (-1.95, 0.85, 1.5, 0.42), (2.55, 1.9, 2.0, 0.52), (1.75, 2.55, 1.7, 0.46), (2.75, 0.5, 1.5, 0.42), (-2.6, -1.2, 1.3, 0.38), (2.7, -1.0, 1.15, 0.34), (-1.6, -0.45, 1.05, 0.32), (-2.95, -1.95, 0.95, 0.3))):
        sapin(x, y, h, r, 0.8, seed=150 + i, z=max(0.0, H(x, y)))
    bonhomme(-2.1, -2.5, 0.7, -10)
    lampadaire(1.05, -2.55, 0.75); lampadaire(2.35, -2.45, 0.75)
    luge(-0.75, -2.65, 40, 1.4, coul='#2f7d5b')
    passant(-0.95, -2.35, '#e0b52b', '#c1272d', 0.4); passant(0.55, -2.5, '#7a57b5', '#e9e4da', 0.4)
    rocher_neige(2.75, -1.9, 0.25, 165)


def h_palais():
    """Palais de glace : tours à six faces, flèches, arche et jardins de cristaux."""
    chemin([(-1.65, -3.3), (-1.55, -2.75), (-0.75, -2.3), (0.0, -2.05)], larg=0.46, seed=171)
    chemin([(1.65, -3.3), (1.55, -2.75), (0.75, -2.3), (0.0, -2.05)], larg=0.46, seed=172)
    douve = lambda x, y: math.hypot(x, y - 0.45) - 2.42
    neige(lambda x, y: 0.1 * math.exp(-((douve(x, y) - 0.2) / 0.16) ** 2), None if False else (lambda x, y: douve(x, y) if y > -1.75 or abs(x) > 0.42 else 1), seed=23)
    g, gc = mat_glace(), mat_glace('GlaceClaire', (0.36, 0.66, 0.88), (0.82, 0.94, 1.0), 0.28)
    gf = mat_glace('GlaceFonce', (0.08, 0.28, 0.62), (0.45, 0.72, 0.95), 0.2)
    cyl(2.44, 0.02, (0, 0.45, 0), mat_patinoire(), n=64).name = 'sol-douve'
    cyl(1.98, 0.16, (0, 0.45, 0), gc, n=12, lisse=False)
    cyl(1.9, 0.05, (0, 0.45, 0.15), mat_neige(), n=12, lisse=False)
    # pont et marches
    pave((0.72, 0.75, 0.05), (0, -1.68, 0.15), gc)
    for k in range(3):
        pave((0.72, 0.13, 0.05), (0, -2.1 - k * 0.12, 0.115 - k * 0.04), gc)
    for s in (-1, 1):
        for k in range(4):
            cristal(s * 0.39, -1.42 - k * 0.24, 0.42, 0.045, 0, 0, k, g)

    def tour(x, y, r, h, fl, cr=True, m=g):
        n = 6
        avant = set(bpy.data.objects)
        cyl(r, h, (x, y, 0.15), m, n=n, lisse=False)
        cyl(r * 1.12, 0.07, (x, y, 0.15 + h), gc, n=n, lisse=False)
        cyl(r * 1.0, r * 0.28, (x, y, 0.15 + h - r * 0.28), gc, n=n, r2=r * 1.12, lisse=False)
        if cr:
            for k in range(n):
                a = k / n * math.tau
                cristal(x + math.cos(a) * r * 1.0, y + math.sin(a) * r * 1.0, 0.15 + h + 0.07 + r * 0.55, r * 0.13, 0, 0, k, gc)
        cyl(r * 0.86, fl, (x, y, 0.2 + h), gf, n=n, r2=0.004, lisse=False)
        for q in bpy.data.objects:
            if q not in avant and q.name.startswith(('Cyl', 'Cone')):
                q.rotation_euler.z = math.radians(30)
        sphere(0.035, (x, y, 0.2 + h + fl), mat('#e8f6ff', 0.2, 0, 0.8), n=10)
        # fenêtres hautes
        for q in range(max(1, int(h / 0.62))):
            for k in range(n):
                a = (k + 0.5) / n * math.tau
                R = r * math.cos(math.pi / n) + 0.004
                p = pave((r * 0.26, 0.02, 0.24), (x + math.cos(a) * R, y + math.sin(a) * R, 0.52 + q * 0.6), mat('#dff3ff', 0.3, 0, 0.6), math.degrees(a) + 90)
                nomme(p, 'vitre-palais')

    cy = 0.6
    tour(0, cy + 0.15, 0.62, 2.0, 1.55)
    for x, y, r, h, fl in ((-0.85, cy + 0.65, 0.34, 1.65, 1.0), (0.85, cy + 0.65, 0.34, 1.45, 1.0), (-0.72, cy - 0.62, 0.3, 1.25, 0.85), (0.72, cy - 0.62, 0.3, 1.25, 0.85)):
        tour(x, y, r, h, fl)
    # enceinte
    W = [(-1.5, cy - 1.0), (-1.62, cy + 0.5), (-0.95, cy + 1.32), (0.95, cy + 1.32), (1.62, cy + 0.5), (1.5, cy - 1.0)]
    for x, y in W:
        tour(x, y, 0.2, 0.75, 0.6, False)
    for (xa, ya), (xb, yb) in list(zip(W, W[1:])) + [(W[0], (-0.42, cy - 1.32)), ((0.42, cy - 1.32), W[5])]:
        L = math.hypot(xb - xa, yb - ya)
        a = math.degrees(math.atan2(yb - ya, xb - xa))
        pave((L, 0.1, 0.5), ((xa + xb) / 2, (ya + yb) / 2, 0.4), g, a)
        for k in range(int(L / 0.17)):
            t = (k + 0.5) / int(L / 0.17)
            cristal(xa + (xb - xa) * t, ya + (yb - ya) * t, 0.65 + (0.2 if k % 2 else 0.12), 0.045, 0, 0, k, gc)
    # porte en ogive
    for s in (-1, 1):
        tour(s * 0.42, cy - 1.32, 0.15, 0.85, 0.5, False)
    b = Charpente()
    for s in (-1, 1):
        b.polyligne([Vector((s * 0.3, cy - 1.32, 0.15)), Vector((s * 0.3, cy - 1.32, 0.6)), Vector((s * 0.2, cy - 1.32, 0.82)), Vector((0, cy - 1.32, 0.98))], 0.08, 0.12)
    b.objet('ogive', gc)
    nomme(pave((0.3, 0.02, 0.5), (0, cy + 0.15 - 0.545, 0.42), mat('#dff3ff', 0.3, 0, 0.6)), 'vitre-porte')
    # flocon au-dessus de la porte du donjon
    f = Charpente()
    c0 = Vector((0, cy + 0.15 - 0.56, 1.45))
    for k in range(6):
        a = k / 6 * math.tau + math.pi / 6
        d = Vector((math.cos(a), 0, math.sin(a)))
        f.poutre(c0, c0 + d * 0.24, 0.026)
        for s in (-1, 1):
            e = Vector((math.cos(a + s * 0.9), 0, math.sin(a + s * 0.9)))
            f.poutre(c0 + d * 0.13, c0 + d * 0.13 + e * 0.085, 0.02)
    f.objet('flocon', mat('#f2faff', 0.3, 0, 0.8))
    for i, (x, y, h) in enumerate(((-2.75, -1.2, 0.85), (2.75, -1.1, 0.95), (-2.6, 2.7, 1.1), (2.6, 2.75, 1.0), (-2.75, -2.7, 0.55), (2.75, -2.7, 0.6), (0.0, -2.8, 0.4))):
        gerbe(x, y, h, 6, 173 + i)
    for i, (x, y, h, r) in enumerate(((-2.95, 1.0, 1.3, 0.34), (2.95, 1.2, 1.4, 0.35), (-1.2, 2.98, 1.1, 0.3), (1.2, 2.98, 1.2, 0.3), (-2.1, -2.2, 0.9, 0.28), (2.1, -2.2, 0.9, 0.28))):
        sapin(x, y, h, r, 0.95, seed=180 + i)
    lampadaire(-0.75, -2.62, 0.75); lampadaire(0.75, -2.62, 0.75)
    pingouin(-0.55, -2.9, 10, 1.5, '#3b6fb5'); pingouin(0.5, -2.95, -20, 1.3)


CATALOGUE = {
    'sapin-noel': (h_sapin_noel, 1, 2.6, True, 'herbe'),
    'bonhomme-neige': (h_bonhomme, 1, 2.6, True, 'herbe'),
    'patinoire': (h_patinoire, 1, 2.6, True, 'herbe'),
    'igloo': (h_igloo, 1, 2.6, True, 'herbe'),
    'sapins-neige': (h_sapins, 1, 2.6, True, 'herbe'),
    'cascade-glace': (h_cascade, 1, 2.6, True, 'herbe'),
    'refuge-neige': (h_refuge, 1, 2.6, True, 'herbe'),
    'arbre-givre': (h_arbre_givre, 1, 2.6, True, 'herbe'),
    'traineau': (h_traineau, 1, 2.6, True, 'herbe'),
    'marche-noel': (h_marche_noel, 2, 4.4, True, 'herbe'),
    'piste-luge': (h_piste_luge, 2, 4.4, True, 'herbe'),
    'palais-glace': (h_palais, 2, 4.4, True, 'herbe'),
}

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
sens = list(SENS)
if '--sens' in argv:
    i = argv.index('--sens')
    sens = argv[i + 1].split(',')
    argv = argv[:i] + argv[i + 2:]
out = os.path.abspath(argv[0] if argv else os.path.join(ICI_H, 'out', 'hiver'))
os.makedirs(out, exist_ok=True)
tout_rendre(argv[1:] or list(CATALOGUE), sens, out)
