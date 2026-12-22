"""
Atelier ville — propositions de décors de volcan (hors appli tant qu'ils ne sont pas choisis).

  blender -b -P atelier-ville/volcan.py -- atelier-ville/out/batiments [id ...] [--sens g|d|g2|d2]
  (nuit : ATELIER_NUIT=1 et atelier-ville/out-nuit/batiments)

Mêmes caméra, soleil et outils que desert.py. Le basalte vient de l'appli (sol « volcan ») : les scènes n'ajoutent
que ses reliefs, de la même matière. La lave (`mat_lave`) luit d'elle-même ; `lueur` rougit les objets voisins la
nuit, jamais le sol.
"""
import os, ast
ICI_L = os.path.dirname(os.path.abspath(__file__))
_fd = os.path.join(ICI_L, 'desert.py')
__file__ = _fd
exec(compile(open(_fd, encoding='utf8').read().split('\nCATALOGUE = {')[0], _fd, 'exec'))
for _n in ast.parse(open(os.path.join(ICI_L, 'sols.py'), encoding='utf8').read()).body:
    if isinstance(_n, ast.FunctionDef) and _n.name in ('_images_sol', 'mat_lave'):
        exec(compile(ast.Module([_n], []), 'sols.py', 'exec'))

BRAISE = ['#3d0d12', '#7d1514', '#b82a14', '#e24f18', '#fb8a2a']
JUNGLE = ['#2c5a34', '#3d7a3c', '#5b9a45', '#86bb58']
FOUGERE = ('#2f6a3c', '#4c8d48', '#7fb35c')
BOIS, BOIS2 = '#6b4630', '#8a5f3e'


# ---------- Matières ----------
def mat_basalte(c1='#564b4d', c2='#766962'):
    return mat_bruitee('Basalte' + c1, c1, c2, 5.5, 0.55)


def mat_roche_teinte():
    return mat_couleurs('RocheTeinte', 0.95, 0, 0.7)


def recolorer(o, m):
    o.data.materials.clear(); o.data.materials.append(m)
    return o


# ---------- Lumière et formes ----------
def pied_lanterne(x, y, h=0.62, rz=0.0):
    """Potence de bois brûlé à lanterne, calée par un bloc de basalte."""
    e = Vector((math.cos(math.radians(rz)), math.sin(math.radians(rz)), 0)); p = Vector((x, y, 0)); b = Charpente()
    b.poutre(p, p + Vector((0, 0, h)), 0.034); b.poutre(p + Vector((0, 0, h - 0.03)) - e * 0.03, p + Vector((0, 0, h - 0.01)) + e * 0.17, 0.024); b.poutre(p + Vector((0, 0, h - 0.14)), p + Vector((0, 0, h - 0.03)) + e * 0.1, 0.016)
    b.objet('potence', mat('#5a3d2e', 0.85))
    lanterne(p.x + e.x * 0.14, p.y + e.y * 0.14, h - 0.235, s=1.0, chaine=0.05); scorie(x + 0.03, y - 0.02, 0.06, int(abs(x) * 50) + 3)


LUEURS = []


def lueur(x, y, z, force=5.0, coul=(1.0, 0.3, 0.07)):
    """La nuit, la lave rougit les objets autour d'elle (pas le sol : voir `eclairer`)."""
    if not NUIT:
        return
    li = bpy.data.lights.new('lueur-lave', 'POINT')
    li.energy, li.color, li.shadow_soft_size = force, coul, 0.25
    o = bpy.data.objects.new('lueur-lave', li)
    e = bpy.data.objects.new('support-lueur', None)  # tourne avec la scène, contrairement aux lumières seules
    for q in (e, o):
        bpy.context.scene.collection.objects.link(q)
    o.parent = e; o.location = (x, y, z)
    LUEURS.append(o)


def eclairer(fn):
    """Construit le décor, puis réserve ses lueurs aux objets en volume."""
    def construit():
        LUEURS.clear()
        fn()
        if LUEURS:
            bpy.context.view_layer.update()
            c = bpy.data.collections.new('recepteurs-lave')
            for o in bpy.context.scene.objects:
                if o.type == 'MESH' and _est_volume(o):
                    c.objects.link(o)
            for l in LUEURS:
                l.light_linking.receiver_collection = c
    return construit


def scorie(x, y, s, seed=1, z=0.0, plat=0.7):
    """Bloc de basalte."""
    o = rocher((x, y, z), (s, s * 0.85, s * plat), seed=seed, sub=3, rugo=0.05)
    for v in o.data.vertices:
        v.co *= 1 + 0.32 * bruit.noise(v.co * 1.4 + Vector((seed * 2.3, 0, 0)))
    return recolorer(o, mat_basalte())


def scories(pts, seed=1):
    return [scorie(x, y, s, seed * 10 + i) for i, (x, y, s) in enumerate(pts)]


def colonnes(h, r=0.13, x0=-1.4, x1=1.4, y0=-1.4, y1=1.4, seed=1, m=None):
    """Orgues : prismes à six pans serrés dont la hauteur suit h(x, y) (rien si h <= 0)."""
    rnd = random.Random(seed)
    vs, fs = [], []
    for j in range(int((y1 - y0) / (1.5 * r)) + 1):
        for i in range(int((x1 - x0) / (math.sqrt(3) * r)) + 1):
            x = x0 + (i + 0.5 * (j % 2)) * math.sqrt(3) * r; y = y0 + j * 1.5 * r
            z = h(x, y)
            if z <= 0.02:
                continue
            z = max(0.05, z + rnd.uniform(-0.09, 0.09) * min(1, z * 2))
            dx, dy, inc = rnd.uniform(-0.006, 0.006), rnd.uniform(-0.006, 0.006), rnd.uniform(-0.12, 0.12)
            t0 = -0.03
            while t0 < z:
                t1 = min(z, t0 + rnd.uniform(0.3, 0.75))
                if z - t1 < 0.14:
                    t1 = z
                b = len(vs); e = 0.013
                sx, sy, q = rnd.uniform(-0.005, 0.005), rnd.uniform(-0.005, 0.005), r * 0.985
                for zz, k in ((t0, 1), (t1 - e, 1), (t1, 1 - e / r)):
                    for p in range(6):
                        a = math.radians(30 + 60 * p)
                        vs.append((x + dx + sx + math.cos(a) * q * k, y + dy + sy + math.sin(a) * q * k, zz + (inc * math.cos(a) * r if t1 == z and zz > t0 else 0)))
                for g in (0, 6):
                    fs += [(b + g + p, b + g + (p + 1) % 6, b + g + 6 + (p + 1) % 6, b + g + 6 + p) for p in range(6)]
                fs.append(tuple(b + 12 + p for p in range(6)))
                t0 = t1
    return maille(vs, fs, m or mat_basalte(), 'orgues')


def champ(fn, coul, x0, x1, y0, y1, N, nom='massif', matiere=None, seuil=0.004):
    """Relief z = fn(x, y), teinté point par point par coul(x, y, z)."""
    v, c = [], []
    for j in range(N + 1):
        for i in range(N + 1):
            x, y = x0 + (x1 - x0) * i / N, y0 + (y1 - y0) * j / N
            z = fn(x, y)
            v.append((x, y, max(z, 0.0))); c.append((*coul(x, y, z), 1.0))
    f = [q for q in ((j * (N + 1) + i, j * (N + 1) + i + 1, (j + 1) * (N + 1) + i + 1, (j + 1) * (N + 1) + i) for j in range(N) for i in range(N)) if max(v[a][2] for a in q) > seuil]
    o = maille(v, f, matiere or mat_roche_teinte(), nom, True)
    o.data.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', np.clip(np.array(c), 0, 1).astype('f').ravel())
    return o


def melange_c(a, b, t):
    t = max(0.0, min(1.0, t))
    return lin(a) * (1 - t) + lin(b) * t if isinstance(a, str) and isinstance(b, str) else np.array(a) * (1 - t) + np.array(b) * t


def coulee(pts, larg, h, ep=0.035, nom='coulee', nu=14):
    """Ruban de lave posé sur le relief h(x, y), bombé ; larg(v) = demi-largeur (v de 0 à 1)."""
    C = courbe3([(x, y, 0) for x, y in pts], 0.05)
    n = len(C) - 1
    def P(u, v):
        k = v * n; i = min(n - 1, int(k)); p = C[i].lerp(C[i + 1], k - i)
        d = (C[min(n, i + 2)] - C[max(0, i - 1)]).normalized()
        a = (u - 0.5) * 2
        q = p + Vector((-d.y, d.x, 0)) * a * larg(v) * (1 + 0.18 * math.sin(v * 23 + (u > 0.5) * 2))
        return Vector((q.x, q.y, h(q.x, q.y) + ep * (1 - a * a) ** 0.5 + 0.006))
    return nappe(P, nu, max(8, n * 2), lambda u, v: '#ffffff', nom=nom, matiere=mat_lave())


def flaque(cx, cy, rx, ry, z=0.012, seed=1, ampl=0.12, m=None, nom='sol-lave'):
    return forme_plane(contour_organique(cx, cy, rx, ry, seed, 60, ampl), z, m or mat_lave(), nom)


def nuage(boules, c='#f1efee', nom='vapeur', alpha=1.0, seed=1, c2=None):
    """Panache bourgeonnant (petites boules fondues sur les grosses) ; alpha < 1 : vapeur légère aux bords fondus."""
    mb = bpy.data.metaballs.new('mb'); r_ = 0.024 if max(b[3] for b in boules) < 0.24 else 0.045
    mb.resolution = mb.render_resolution = r_; mb.threshold = 0.4
    ob = bpy.data.objects.new('mb' + str(seed) + nom, mb); bpy.context.scene.collection.objects.link(ob)
    rnd = random.Random(seed)
    for x, y, z, r in boules:
        e = mb.elements.new(); e.co = (x, y, z); e.radius = r * 1.4
        for k in range(11):
            t = (k + 0.5) / 11; a = k * 2.39996 + seed; h = 1 - 2 * t; q = math.sqrt(1 - h * h)
            d = r * rnd.uniform(0.72, 0.95)
            e = mb.elements.new(); e.co = (x + math.cos(a) * q * d, y + math.sin(a) * q * d, z + h * d); e.radius = r * rnd.uniform(0.5, 0.72)
    bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bpy.data.objects.remove(ob); bpy.data.metaballs.remove(mb)
    cle = f'Vapeur{c}{alpha}'
    m = bpy.data.materials.get(cle)
    if not m:
        m = _mat(cle, c, 1.0)
        N, L = m.node_tree.nodes, m.node_tree.links
        b = N.get('Principled BSDF'); b.inputs['Specular IOR Level'].default_value = 0
        if alpha < 1:
            m.surface_render_method = 'BLENDED'; m.show_transparent_back = False
            lw = N.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.5
            mr = N.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = 0.95; mr.inputs['From Max'].default_value = 0.25
            mr.inputs['To Min'].default_value = 0; mr.inputs['To Max'].default_value = alpha; mr.interpolation_type = 'SMOOTHSTEP'
            L.new(lw.outputs['Facing'], mr.inputs['Value']); L.new(mr.outputs['Result'], b.inputs['Alpha'])
    me.materials.clear(); me.materials.append(m)
    for p in me.polygons:
        p.use_smooth = True
    o = bpy.data.objects.new(nom, me); bpy.context.scene.collection.objects.link(o)
    if alpha < 1:
        o.visible_shadow = False
    return o


def flamme(x, y, z, s=0.3, seed=1, lum=True):
    """Feu : langues effilées, jaune au cœur et à la base, rouge à la pointe."""
    rnd = random.Random(seed)
    D = ['#fff0a0', '#ffd048', '#ff9a1f', '#f4590f', '#c92a0c']
    o = []
    for i in range(8):
        a = i * 2.39996 + seed
        d = 0 if i == 0 else rnd.uniform(0.13, 0.25)
        h = 1.15 if i == 0 else rnd.uniform(0.45, 0.85)
        w, ph = (0.21 if i == 0 else rnd.uniform(0.1, 0.15)), rnd.uniform(0, 6)
        def P(u, v):
            r = w * (math.sin(math.pi * min(1, (v * 0.88 + 0.12)) ** 0.62)) ** 0.9 * (1 - 0.15 * v)
            ox, oy = math.cos(a) * d * (1 - 0.45 * v) + 0.07 * math.sin(v * 4.5 + ph) * v, math.sin(a) * d * (1 - 0.45 * v) + 0.06 * math.cos(v * 4 + ph) * v
            return Vector((x + s * (ox + r * math.cos(u * math.tau)), y + s * (oy + r * math.sin(u * math.tau)), z + s * h * v))
        def col(u, v):
            q = max(0, min(3.999, (v * (0.75 if i == 0 else 1.0) + 0.05 * math.sin(u * 12 + ph)) * 4)); return melange_c(D[int(q)], D[int(q) + 1], q % 1)
        o.append(nappe(P, 12, 16, col, vers=(x, y, z + s * 0.3), nom='flamme', matiere=mat_ardent()))
    for q in o:
        q.visible_shadow = False
    if lum:  # la source est cachée au cœur du feu
        nomme(sphere(0.02, (x, y, z + 0.3 * s), mat_ardent(), n=8), 'lantern-flamme')
    return o


def torche(x, y, h=0.55, z=0.0, s=0.2):
    """Vasque de pierre sur un fût de basalte."""
    p = mat_basalte('#57494a', '#857570')
    tournage([(0.075, 0), (0.05, 0.05), (0.036, 0.1), (0.032, h * 0.8), (0.085, h * 0.95), (0.092, h), (0.05, h)], p, (x, y, z), 8, 'torchere', False)
    flamme(x, y, z + h - 0.02, s, int(x * 90 + y * 40) % 97)


def explorateur(x, y, c='#e8772e', casque='#f4f1ea', s=0.42, z=0.0, rz=0, pose='debout'):
    return personnage((x, y, z), c, rz, pose, s) + [sphere(0.105 * s, (x, y, z + 0.955 * s), mat(casque, 0.4), (1, 1, 0.8), 12)]


def paillote(x, y, s=1.0, rz=0.0, seed=1):
    """Case ronde au toit de palmes."""
    o = [cyl(0.36 * s, 0.4 * s, (0, 0, 0), mat_adobe('#c79a6a'), n=28)]
    m = Masse(seed)
    for k in range(620):
        t = (k + 0.5) / 620
        a = k * 2.39996
        r = 0.56 * s * (1 - t * 0.97)
        z = s * (0.34 + 0.56 * t)
        e = Vector((math.cos(a), math.sin(a), 0))
        lat = Vector((-e.y, e.x, 0)) * 0.03 * s
        p, q = e * r * 0.82 + Vector((0, 0, z + 0.1 * s)), e * (r + 0.055 * s) + Vector((0, 0, z - 0.05 * s))
        m.poly([p - lat, q - lat * 1.3, q + lat * 1.3, p + lat], m.teinte(['#8d6a35', '#b48c49', '#d3ad66'], m.rnd.random()), (e * 0.6 + Vector((0, 0, 0.8))).normalized())
    o.append(m.objet('chaume')); o.append(cyl(0.54 * s, 0.56 * s, (0, 0, 0.32 * s), mat('#7a5a2c', 1), n=28, r2=0.02))
    o += ouverture(0, -0.362 * s, 0, 0.2 * s, 0.3 * s, 0, 'plein', mat('#3b2417', 0.9), mat(BOIS, 0.9), 0.025, 0.02)
    o += ouverture(-0.345 * s, -0.1 * s, 0.14 * s, 0.1 * s, 0.13 * s, -74, 'plein', VITRE(), mat(BOIS, 0.9), 0.015, 0.02, 'vitre-case')
    return groupe(o, x, y, 0, rz)


def barriere(pts, h=0.2, m=None):
    b = Charpente()
    P = [Vector((x, y, 0)) for x, y in pts]
    for p in P:
        b.poutre(p, p + Vector((0, 0, h)), 0.028)
    for z in (h * 0.5, h * 0.9):
        b.polyligne([p + Vector((0, 0, z)) for p in P], 0.018)
    return b.objet('barriere', m or mat(BOIS2, 0.85))


# ---------- Dragon ----------
def tube(m, pts, rayons, coul, n=22, rl=1.0, lat0=(0, 1, 0)):
    """Corps à section ovale le long d'une courbe ; coul(u, v) : u = 0,25 sur le dos, 0,75 sous le ventre."""
    C = courbe3(pts, 0.035)
    N_ = len(C) - 1
    # rayon interpolé à l'abscisse de chaque point donné
    seg = [0]
    for a, b in zip(pts, pts[1:]):
        seg.append(seg[-1] + max(2, int((Vector(b) - Vector(a)).length / 0.035)))
    def ray(i):
        for k in range(len(seg) - 1):
            if i <= seg[k + 1]:
                t = doux((i - seg[k]) / (seg[k + 1] - seg[k]))
                return rayons[k] * (1 - t) + rayons[k + 1] * t
        return rayons[-1]
    L0 = Vector(lat0)
    an = []
    for i, p in enumerate(C):
        d = (C[min(i + 1, N_)] - C[max(i - 1, 0)]).normalized()
        l = (L0 - d * d.dot(L0)).normalized() if abs(d.dot(L0)) < 0.98 else Vector((1, 0, 0)).cross(d).normalized()
        if i and l.dot(an[-1][3]) < 0:
            l = -l
        h = d.cross(l)
        r = ray(i)
        an.append(([(p + (l * math.cos(k / n * math.tau) * rl + h * math.sin(k / n * math.tau)) * r, l * math.cos(k / n * math.tau) + h * math.sin(k / n * math.tau)) for k in range(n)], h, r, l, p, d))
    for i in range(N_):
        for k in range(n):
            q = [an[i][0][k], an[i][0][(k + 1) % n], an[i + 1][0][(k + 1) % n], an[i + 1][0][k]]
            m.poly([a[0] for a in q], coul((k + 0.5) / n, i / N_, i, k), [a[1] for a in q])
    return an


def dragon(x, y, z=0.0, rz=0.0, s=1.0, pal=('#7d1420', '#b3202a', '#d8412f', '#f0733a'), ventre=('#e0a050', '#f4cf86'), voile=('#e8772e', '#b3202a'), bebe=False, seed=1):
    """Dragon assis, tourné vers +x : écailles facettées, crête, ailes déployées, queue enroulée."""
    m = Masse(seed)
    def ecaille(u, v, i, k):
        bas = abs(u - 0.75)
        if bas < 0.13:
            return m.teinte(list(ventre), 0.35 + 0.6 * ((i // 3) % 2)) 
        return m.teinte(list(pal), 0.28 + 0.42 * (0.5 + 0.5 * math.sin(u * math.tau)) + (0.13 if (i + 2 * (k % 2)) % 4 < 2 else -0.05))
    q = 0.72 if bebe else 1.0  # cou plus court chez le petit
    S = [(-0.75, 1.3, 0.05), (-1.4, 1.12, 0.06), (-1.78, 0.62, 0.1), (-1.6, 0.14, 0.2), (-1.1, 0, 0.42), (-0.55, 0, 0.62), (-0.08, 0, 0.72), (0.34, 0, 0.88), (0.6, 0, 0.88 + 0.3 * q), (0.66, 0, 0.88 + 0.62 * q), (0.8, 0, 0.88 + 0.86 * q), (0.98, 0, 0.88 + 0.93 * q)]
    R = [0.012, 0.05, 0.085, 0.13, 0.2, 0.3, 0.29, 0.29, 0.185, 0.135, 0.125, 0.12]
    an = tube(m, S, R, ecaille, 24, 0.92)
    corne, os_ = lin('#efe0c0'), lin('#3a2422')
    # crête dorsale
    for i in range(4, len(an) - 4, 3):
        _, h, r, l, p, d = an[i]
        t = i / len(an)
        e = (0.05 + 0.13 * math.sin(math.pi * min(1, t * 1.05))) * (1.2 if bebe else 1)
        b = p + h * r * 0.96
        som = b + h * e - d * e * 0.55
        for sg in (-1, 1):
            m.poly([b - d * 0.045, b + d * 0.045, som], m.teinte(['#f0a03a', '#f7c45e'], 0.5), (l * sg + h * 0.3).normalized())
    # bout de queue en pique
    p, d = an[0][4], -an[0][5]
    l = an[0][3]
    for sg in (-1, 1):
        m.poly([p - d * 0.05, p + d * 0.04 + l * 0.1 * sg, p + d * 0.2], lin(pal[2]), Vector((0, 0, 1)))
    # tête
    tz = 0.88 + 0.93 * q; kt = 1.35 if bebe else 1.0
    T = lambda a, b, c: Vector((0.96 + a * kt, b * kt, tz + c * kt))
    tube(m, [T(0, 0, 0), T(0.12, 0, 0.03), T(0.26, 0, 0.0), T(0.4, 0, -0.035), T(0.5, 0, -0.05)], [0.12 * kt, 0.145 * kt, 0.1 * kt, 0.08 * kt, 0.045 * kt], lambda u, v, i, k: m.teinte(list(pal), 0.35 + 0.35 * math.sin(u * math.tau) + 0.15 * (i % 2)), 20, 0.95)
    tube(m, [T(0.06, 0, -0.08), T(0.24, 0, -0.13), T(0.42, 0, -0.145)], [0.07 * kt, 0.058 * kt, 0.03 * kt], lambda u, v, i, k: m.teinte(list(ventre) if u > 0.5 else [pal[0], pal[1]], 0.5), 14, 1.2)
    for sg in (-1, 1):
        m.coeur(T(0.15, 0.108 * sg, 0.075), (0.042 * kt, 0.03 * kt, 0.045 * kt), lin('#ffd84a'), 10, 8); m.coeur(T(0.165, 0.131 * sg, 0.077), (0.014 * kt, 0.012 * kt, 0.034 * kt), lin('#1c1012'), 8, 6)
        m.coeur(T(0.15, 0.1 * sg, 0.122), (0.07 * kt, 0.03 * kt, 0.02 * kt), lin(pal[0]), 8, 5)
        m.coeur(T(0.47, 0.03 * sg, -0.012), (0.018 * kt, 0.014 * kt, 0.014 * kt), os_, 7, 5)
        m.branche([T(0.03, 0.07 * sg, 0.1), T(-0.1, 0.12 * sg, 0.2), T(-0.27, 0.13 * sg, 0.25), T(-0.38, 0.1 * sg, 0.34)], 0.04 * kt, 0.004, corne, 9)
        for a, c in ((-0.02, 0.0), (0.02, -0.07)):  # collerette
            m.poly([T(a, 0.1 * sg, c + 0.04), T(a, 0.1 * sg, c - 0.04), T(a - 0.17, 0.2 * sg, c + 0.02)], lin(voile[0]), Vector((0.4, sg, 0.3)).normalized())
        if not bebe:
            for k in range(5):
                b = T(0.24 + 0.055 * k, (0.072 - 0.009 * k) * sg, -0.055)
                m.poly([b - Vector((0.012, 0, 0)), b + Vector((0.012, 0, 0)), b - Vector((0, 0, 0.04))], corne, Vector((0, sg, 0)))
    # pattes
    for sg in (-1, 1):
        for P_, rr in (([(0.32, 0.2 * sg, 0.74), (0.24, 0.32 * sg, 0.44), (0.42, 0.33 * sg, 0.08)], (0.14, 0.085, 0.06)), ([(-0.5, 0.2 * sg, 0.58), (-0.22, 0.36 * sg, 0.36), (-0.48, 0.38 * sg, 0.2), (-0.36, 0.4 * sg, 0.06)], (0.24, 0.17, 0.085, 0.065))):
            tube(m, P_, rr, lambda u, v, i, k: m.teinte(list(pal), 0.3 + 0.3 * m.rnd.random()), 14, 0.9)
            f = Vector(P_[-1])
            m.coeur(f + Vector((0.07, 0, -0.02)), (0.13, 0.085, 0.045), lin(pal[1]), 12, 6)
            for k in (-1, 0, 1):
                m.branche([f + Vector((0.15, 0.05 * k, -0.02)), f + Vector((0.215, 0.062 * k, -0.01)), f + Vector((0.255, 0.066 * k, -0.045))], 0.021, 0.002, corne, 6)
    # ailes
    ka = 0.62 if bebe else 1.0
    for sg in (-1, 1):
        W = lambda a, b, c: Vector((0.12 + (a - 0.12) * ka, sg * (0.18 + (b - 0.18) * ka), 0.98 + (c - 0.98) * ka))
        ep, co, po = W(0.12, 0.18, 0.98), W(-0.12, 0.62, 1.62), W(0.16, 1.02, 2.12)
        B = [W(0.02, 2.0, 1.96), W(-0.42, 1.86, 1.42), W(-0.8, 1.42, 1.0), W(-0.86, 0.84, 0.78), W(-0.72, 0.2, 0.8)]
        m.branche([ep, co, po], 0.06 * ka, 0.036 * ka, lin(pal[1]), 9)
        m.branche([po, po + (po - co) * 0.3 + Vector((0.08, 0, 0.02))], 0.028 * ka, 0.002, corne, 6)
        creux = lambda a, b, t: a.lerp(b, t)
        for j, b in enumerate(B[:-1]):
            mil = po.lerp(b, 0.5) + Vector((0, 0, 0.1 * ka))
            m.branche([po, mil, b], 0.026 * ka, 0.006, lin(pal[1]), 7)
        no = Vector((0.45, -0.25 * sg, 0.7)).normalized()
        nn = 9
        for a, b in zip(B, B[1:]):
            def M(u, v):
                bout = a.lerp(b, u)
                rac = po if b is not B[-1] else po.lerp(ep, u)
                e = v * (1 - 0.17 * math.sin(math.pi * u))
                p = rac.lerp(bout, e)
                return p + Vector((0, 0, 0.1 * ka * math.sin(math.pi * e) - 0.05 * ka * math.sin(math.pi * u) * v))
            for i in range(nn):
                for j in range(nn):
                    c = [M(i / nn, j / nn), M((i + 1) / nn, j / nn), M((i + 1) / nn, (j + 1) / nn), M(i / nn, (j + 1) / nn)]
                    if j == 0 and b is not B[-1]:
                        c = c[1:]
                    col = lin(voile[0]) * (1 - j / nn) + lin(voile[1]) * (j / nn)
                    m.poly(c, col * m.rnd.uniform(0.94, 1.06), no)
    o = m.objet('dragon')
    recolorer(o, mat_couleurs('Ecailles', 0.5, 0.0, 0.25))
    return groupe([o], x, y, z, rz, s)


def pieces(cx, cy, r, h, n=160, seed=1, z=0.0):
    """Tas de pièces d'or."""
    rnd = random.Random(seed)
    or_ = mat('#ffc53d', 0.3, 0.3)
    o = rocher((cx, cy, z), (r * 0.94, r * 0.94, h * 0.9), seed=seed, sub=3, rugo=0.03); recolorer(o, mat('#dd9a1f', 0.45, 0.2))
    v, f = [], []
    for _ in range(n):
        a, k = rnd.uniform(0, math.tau), rnd.random() ** 0.6
        px, py = cx + math.cos(a) * k * r * 1.12, cy + math.sin(a) * k * r * 1.12
        pz = z + max(0.012, h * 1.12 * (1 - k ** 2) ** 0.7)
        nr = Vector((math.cos(a) * k + rnd.uniform(-0.5, 0.5), math.sin(a) * k + rnd.uniform(-0.5, 0.5), 1.0)).normalized()
        u = nr.cross(Vector((0, 1, 0))).normalized(); w = nr.cross(u)
        b = len(v); q = 0.03
        for e in (-0.005, 0.005):
            v += [Vector((px, py, pz)) + (u * math.cos(t / 10 * math.tau) + w * math.sin(t / 10 * math.tau)) * q + nr * e for t in range(10)]
        f += [tuple(b + 10 + t for t in range(10))] + [(b + t, b + (t + 1) % 10, b + 10 + (t + 1) % 10, b + 10 + t) for t in range(10)]
    maille(v, f, or_, 'pieces')


def gemme(x, y, h, c, z=0.0, penche=10, az=0, seed=1):
    o = cristal(x, y, h, h * 0.24, penche, az, seed, mat(c, 0.12, 0, 0.35)); o.location.z = z
    return o


# ---------- Propositions, une case ----------
def l_geyser():
    """Geyser : bassin aux couleurs d'arc-en-ciel, terrasses de travertin et grande gerbe d'eau."""
    chemin([(0.42, -0.98), (0.16, -1.25), (0.0, -1.5)], larg=0.26, seed=401)
    cx, cy = -0.12, 0.22
    def d(x, y):
        a = math.atan2(y - cy, x - cx)
        return math.hypot((x - cx) / 1.12, (y - cy) / 0.92) * (1 + 0.07 * math.sin(3 * a + 1) + 0.045 * math.sin(5 * a) + 0.05 * bruit.noise(Vector((x * 3, y * 3, 0))))
    def z(x, y):
        k = d(x, y)
        if k > 0.99:
            return 0.0
        t = (0.99 - k) / 0.5 * 3.0
        i = int(min(2.999, t)); return 0.055 * (i + doux(min(1, (t - i) / 0.35))) - (0.09 * doux((0.42 - k) / 0.07))
    CO = [(0.0, '#f6f2df'), (0.42, '#f3e7c0'), (0.5, '#eecb62'), (0.62, '#e39a34'), (0.78, '#c9602c'), (0.94, '#8f4630'), (1.0, '#5d4a48')]
    def col(x, y, z_):
        k0 = d(x, y); k = min(0.999, k0 + 0.03 * bruit.noise(Vector((x * 9, y * 9, 3))))
        q = ((0.99 - k0) / 0.5 * 3.0) % 1
        lev = 0.42 * math.exp(-((q - 0.36) / 0.09) ** 2) - 0.22 * math.exp(-((q - 0.1) / 0.1) ** 2) if 0.5 < k0 < 0.99 else 0  # lèvre claire de chaque vasque
        for (a, c1), (b, c2) in zip(CO, CO[1:]):
            if k < b:
                c_ = melange_c(c1, c2, (k - a) / (b - a)); return melange_c(c_, lin('#fff2cf'), lev) if lev > 0 else c_ * (1 + lev)
        return lin(CO[-1][1])
    champ(z, col, -1.4, 1.2, -1.0, 1.4, 260, 'travertin')
    TE = ['#0f6f9c', '#1f9cba', '#48c3cb', '#8fe0d4']
    def eau(u, v):
        a = u * math.tau; r = 0.435 * v
        return Vector((cx + math.cos(a) * r * 1.12, cy + math.sin(a) * r * 0.92, 0.135))
    nappe(eau, 60, 14, lambda u, v: melange_c(TE[min(2, int(v * 3))], TE[min(3, int(v * 3) + 1)], v * 3 % 1), nom='sol-eau', matiere=mat_eau_oasis())
    # gerbe : colonne d'eau striée, jets qui retombent, panache de vapeur
    EAU = ['#7fc4dc', '#b9e2ee', '#eefaff', '#ffffff']
    def jet(u, v):
        a = u * math.tau; r = (0.075 + 0.05 * v + 0.09 * v ** 6) * (1 + 0.13 * math.sin(7 * a + v * 9) + 0.07 * math.sin(13 * a - v * 14))
        return Vector((cx + math.cos(a) * r + 0.02 * math.sin(v * 6), cy + math.sin(a) * r, 0.12 + 1.35 * v))
    def cj(u, v):
        q = max(0, min(2.999, (0.62 + 0.75 * bruit.noise(Vector((math.cos(u * math.tau) * 3.5, math.sin(u * math.tau) * 3.5, v * 2.2))) + 0.2 * v) * 3)); return melange_c(EAU[int(q)], EAU[int(q) + 1], q % 1)
    nappe(jet, 70, 50, cj, vers=(cx, cy, 0.8), nom='jet', matiere=mat_couleurs('Gouttes', 0.25))
    m = Masse(402)
    for k in range(64):
        a, r, H = m.rnd.uniform(0, 6.3), m.rnd.uniform(0.14, 0.42), m.rnd.uniform(0.75, 1.5)
        t1 = m.rnd.uniform(0.78, 0.97)
        L_ = [Vector((cx + math.cos(a) * r * t, cy + math.sin(a) * r * t, 0.14 + H * 4 * t * (1 - t))) for t in [0.12 + (t1 - 0.12) * j / 12 for j in range(13)]]
        m.branche(L_, 0.02, 0.005, lin(EAU[1 + k % 3]), 6); m.bouton(L_[-1] - Vector((0, 0, 0.05)), m.rnd.uniform(0.012, 0.02), lin('#d9f1f6'), 1.5)
    recolorer(m.objet('gouttes'), mat_couleurs('Gouttes', 0.25))
    for k in range(5):  # remous au pied
        a = k / 5 * math.tau; sphere(0.05, (cx + math.cos(a) * 0.09, cy + math.sin(a) * 0.09, 0.14), mat('#f2fbfd', 0.4), (1.2, 1.2, 0.6), 12)
    nuage([(cx, cy, 1.5, 0.16), (cx + 0.14, cy + 0.02, 1.56, 0.15), (cx - 0.14, cy + 0.03, 1.55, 0.14), (cx + 0.02, cy + 0.12, 1.68, 0.17), (cx + 0.16, cy + 0.1, 1.76, 0.15), (cx + 0.05, cy + 0.08, 1.9, 0.14), (cx + 0.17, cy + 0.14, 2.0, 0.1)], '#fbfeff', 'panache', 1.0, 3)
    nuage([(cx - 0.55, cy + 0.3, 0.2, 0.11), (cx - 0.62, cy + 0.33, 0.36, 0.12), (cx - 0.56, cy + 0.36, 0.52, 0.09)], '#ffffff', 'vapeur', 0.55, 5)
    # belvédère de planches
    b = Charpente()
    for k in range(9):
        b.poutre((0.2 + 0.085 * k, -1.02, 0.07), (0.2 + 0.085 * k, -0.68, 0.07), 0.074, 0.02)
    for x in (0.22, 0.86):
        for y in (-0.98, -0.72):
            b.poutre((x, y, 0), (x, y, 0.07), 0.03)
    b.objet('ponton', mat(BOIS2, 0.85))
    b = Charpente()
    for x in (0.2, 0.54, 0.88):
        b.poutre((x, -0.68, 0.07), (x, -0.68, 0.3), 0.026)
    b.poutre((0.2, -0.68, 0.29), (0.88, -0.68, 0.29), 0.022); b.objet('garde-corps', mat(BOIS, 0.85))
    explorateur(0.38, -0.84, '#2f7fc1', '#e8c15a', 0.4, 0.08, 10); explorateur(0.68, -0.86, '#d9435e', '#f4f1ea', 0.36, 0.08, -10)
    pied_lanterne(-0.4, -1.12, 0.55, 0)
    scories([(1.12, 0.5, 0.17), (1.2, 0.2, 0.1), (-1.22, -0.55, 0.15), (0.95, 1.12, 0.19), (-1.15, 1.15, 0.13), (1.15, -0.45, 0.1)], 40)
    for x, y, r in ((-1.05, -0.95, 0.2), (1.2, 0.95, 0.17), (1.15, -1.1, 0.18)):
        agave(x, y, r, int(r * 100), FOUGERE)
    touffes_seches([(-0.75, -0.95), (-1.25, 0.1), (0.5, 1.25)], 403, 0.15, ('#7f8f4a', '#a3ad5a', '#c4c777'))


def l_orgues():
    """Orgues de basalte : une voie d'escalade au milieu des colonnes."""
    chemin([(-0.12, -0.7), (0.1, -1.1), (0.0, -1.5)], larg=0.26, seed=411)
    relief(lambda x, y: 0.1 * math.exp(-((math.hypot(x, (y - 0.4) / 0.8) - 1.05) / 0.2) ** 2), seed=41, theme='volcan')
    def h(x, y):
        q = math.hypot((x + 0.12) / 1.05, (y - 0.5) / 0.78)
        if q > 1:
            return 0
        k = 2.15 * doux((1.02 - q) / 0.62) * (0.88 + 0.35 * bruit.noise(Vector((x * 1.6, y * 1.6, 4))))
        if x > 0.42:
            k *= 0.62
        if y < 0.02 and x < -0.55:
            k *= 0.55
        return max(0.12, k)
    o1 = colonnes(h, 0.135, -1.35, 1.25, -0.5, 1.4, 42)
    bpy.context.view_layer.update()
    def surf(x, z):
        ok, loc, n, _, _, _ = _rayon(Vector((x, -2.0, z)), Vector((0, 1, 0)))
        return (loc if ok else Vector((x, 0.2, z))), n
    L = [(-0.22 + 0.13 * math.sin(k * 1.9), 0.25 + 0.13 * k) for k in range(12)]
    prises([surf(x, z)[0] + Vector((0, -0.012, 0)) for x, z in L if surf(x, z)[0].y < 0.6], 412, (0.028, 0.042))
    xg, zg = -0.2, 0.78
    yg = min(surf(xg + dx, zg + d_)[0].y for d_ in (0.02, 0.15, 0.3, 0.42) for dx in (-0.05, 0.05)) - 0.055
    explorateur(xg, yg, '#f2b52e', '#e8453c', 0.4, zg, 0, 'grimpe')
    b = Charpente()
    b.polyligne([Vector((xg + 0.02, yg - 0.05, zg + 0.18)), Vector((0.05, yg - 0.14, 0.5)), Vector((0.16, -0.62, 0.22))], 0.012)
    y2 = surf(-0.2, 1.42)[0]
    b.poutre((xg + 0.02, yg - 0.05, zg + 0.18), (y2.x, y2.y - 0.03, 1.42), 0.012); b.objet('corde', mat('#2f7fc1', 0.7))
    explorateur(0.16, -0.62, '#2f9e6b', '#f4f1ea', 0.4, 0, 0)
    pave((0.36, 0.24, 0.06), (-0.52, -0.72, 0.03), mat('#e8772e', 0.8), -12)
    zt = max(v.co.z for v in o1.data.vertices); p = max(o1.data.vertices, key=lambda v: v.co.z).co
    cyl(0.012, 0.34, (p.x, p.y, zt - 0.03), mat('#f3ede0', 0.6), n=6)
    nappe(lambda u, v: Vector((p.x + 0.2 * u, p.y + 0.02 * math.sin(u * 6), zt + 0.3 - 0.12 * v * (1 - 0.5 * u) - 0.03 * u)), 10, 4, lambda u, v: '#e8453c', nom='drapeau')
    pied_lanterne(0.72, -0.95, 0.58, 180)
    scories([(0.95, -0.35, 0.16), (1.18, -0.1, 0.11), (-1.05, -0.55, 0.14), (-1.22, -0.3, 0.09), (1.2, 1.15, 0.15)], 43)
    agave(-1.08, -1.05, 0.22, 413, FOUGERE); agave(1.12, -1.12, 0.17, 414, FOUGERE)
    buisson(1.18, 0.55, 0.15, JUNGLE, 415); touffes_seches([(-0.8, -1.2), (0.6, -1.25), (-1.25, 0.2)], 416, 0.15, ('#7f8f4a', '#a3ad5a', '#c4c777'))


def l_mare():
    """Mare de lave : croûtes flottantes, bulles et pont de pierre."""
    chemin([(0.1, -0.86), (0.08, -1.1), (0.0, -1.5)], larg=0.28, seed=421)
    cx, cy = 0.02, 0.28
    C = contour_organique(cx, cy, 0.98, 0.78, 7, 60, 0.09)
    dist = lambda x, y: min(math.hypot(a - x, b - y) for a, b in C[::2]) * (-1 if math.hypot((x - cx) / 0.98, (y - cy) / 0.78) < 1 else 1)
    relief(lambda x, y: 0.15 * math.exp(-((dist(x, y) - 0.12) / 0.1) ** 2), lambda x, y: dist(x, y) + 0.05, seed=44, theme='volcan')
    forme_plane(C, 0.03, mat_lave('LaveMare', 3.2), 'sol-lave')
    rnd = random.Random(422)
    for k in range(40):
        a = k / 40 * math.tau + rnd.uniform(-0.04, 0.04)
        x, y = cx + math.cos(a) * 1.02, cy + math.sin(a) * 0.82
        if y < -0.35 and abs(x - 0.05) < 0.3 or y > 0.9 and abs(x - 0.05) < 0.3:
            continue
        scorie(x, y, rnd.uniform(0.08, 0.17), 440 + k, 0.0, rnd.uniform(0.6, 1.0))
    for x, y, s in ((-0.55, 0.45, 0.17), (0.6, 0.55, 0.15), (0.55, 0.05, 0.12), (-0.5, 0.0, 0.11), (-0.3, 0.72, 0.1), (0.72, 0.3, 0.08)):  # croûtes
        forme_plane(contour_organique(x, y, s * 1.2, s, int(x * 100) + 200, 14, 0.2), 0.042, mat_basalte('#3a2c2c', '#5d4842'), 'sol-croute')
    for x, y, r in ((-0.68, 0.22, 0.075), (0.4, 0.32, 0.06), (-0.35, 0.28, 0.05), (0.5, 0.75, 0.055)):
        sphere(r, (x, y, 0.03), mat('#ff9a2c', 0.35, 0, 0.8), (1, 1, 0.8), 14)
    # pont en arc
    pi, jo = mat_basalte('#6b5d5b', '#9a8a83'), mat_basalte('#544848', '#7b6d69')
    arc = lambda t: 0.1 + 0.36 * math.sin(math.pi * t)
    M = [(-0.7 + 1.96 * t, arc(t)) for t in [k / 26 for k in range(27)]]
    v = []
    for y, z in M:
        e = 0.1 + 0.05 * abs(2 * (y + 0.7) / 1.96 - 1)
        v += [(-0.13, y, z), (0.23, y, z), (0.23, y, max(0.0, z - e)), (-0.13, y, max(0.0, z - e))]
    f = [(4 * i + a, 4 * i + (a + 1) % 4, 4 * i + 4 + (a + 1) % 4, 4 * i + 4 + a) for i in range(26) for a in range(4)] + [(3, 2, 1, 0), (104, 105, 106, 107)]
    maille(v, f, pi, 'pont')
    b = Maconnerie()
    for i in range(0, 27):
        y, z = M[i]
        for x in (-0.13, 0.23):
            b.bloc((x, y, z + 0.045), 0, 0.055, 0.066, 0.1 + 0.02 * (i % 2))
    b.objet('parapet', jo)
    explorateur(0.05, 0.28, '#8b5cf6', '#e8c15a', 0.4, arc(0.5), 60)
    for x, y in ((-0.28, -0.88), (0.4, -0.88)):
        torche(x, y, 0.5)
    lueur(-0.45, 0.3, 0.4, 5); lueur(0.6, 0.3, 0.4, 5)
    scories([(1.2, -0.75, 0.16), (-1.18, -0.85, 0.13), (-1.22, 1.2, 0.16), (1.25, 1.2, 0.12)], 46)
    agave(-0.95, -1.12, 0.2, 423, FOUGERE); agave(1.0, -1.1, 0.17, 424, FOUGERE); touffes_seches([(0.75, -1.2), (-1.25, -0.4)], 425, 0.15, ('#7f8f4a', '#a3ad5a', '#c4c777'))


def l_braise():
    """Arbres de braise : troncs noirs, feuillage ardent, étincelles."""
    chemin([(0.28, -0.72), (0.12, -1.1), (0.0, -1.5)], larg=0.26, seed=431)
    relief(lambda x, y: 0.09 * math.exp(-(((x + 0.3) / 0.7) ** 2 + ((y - 0.4) / 0.6) ** 2)), seed=45, theme='volcan')
    br = mat_couleurs('Braise', 0.7, 0.13)
    for x, y, h, r, sd, nb in ((-0.38, 0.42, 1.95, 0.78, 432, 10), (0.78, 0.72, 1.4, 0.55, 433, 8), (-0.98, -0.62, 0.95, 0.4, 434, 7)):
        o = arbre(x, y, h, r, BRAISE, sd, n_boules=nb, densite=900, taille=0.031, ecorce='#2c2325', fleurs=['#ffa63a', '#ffc050'], part=0.03)
        recolorer(o, br)
    o = petales(-0.2, 0.1, 1.25, 1.1, 210, BRAISE, 435, 0.024); recolorer(o, br)
    m = Masse(436)  # étincelles
    for _ in range(46):
        a, d = m.rnd.uniform(0, 6.3), m.rnd.random() ** 0.5
        m.bouton(Vector((-0.25 + math.cos(a) * d * 1.0, 0.35 + math.sin(a) * d * 0.85, m.rnd.uniform(0.35, 2.25))), m.rnd.uniform(0.007, 0.014), lin('#ffb347'))
    recolorer(m.objet('etincelles'), mat_couleurs('Etincelles', 0.6, 1.2))
    banc(0.72, -0.42, -8); personnage((0.66, -0.4, 0.02), '#3b6fb5', -8, 'debout', 0.36)
    lanterne_pierre(-0.18, -0.92, 1.05); lanterne_pierre(1.12, -0.85, 0.9)
    lueur(-0.35, 0.3, 1.2, 3.5, (1.0, 0.42, 0.12))
    scories([(0.35, 0.95, 0.15), (1.2, 0.2, 0.12), (-1.2, 0.95, 0.17), (-1.22, 0.1, 0.09), (-0.55, -1.12, 0.1), (1.18, 1.2, 0.1)], 47)
    agave(0.75, -1.12, 0.19, 437, FOUGERE); agave(-0.62, 1.15, 0.2, 438, FOUGERE)


def l_onsen():
    """Source chaude : bain dans la roche, pavillon de bois et vapeur."""
    chemin([(0.72, -0.62), (0.3, -1.12), (0.0, -1.5)], larg=0.26, seed=441)
    relief(lambda x, y: 0.12 * math.exp(-(((x + 0.95) / 0.35) ** 2 + ((y - 0.9) / 0.5) ** 2)), seed=48, theme='volcan')
    cx, cy = -0.36, -0.08
    C = contour_organique(cx, cy, 0.76, 0.6, 5, 60, 0.08)
    TE = ['#2f9fb0', '#5cc0c4', '#93dad3', '#c5eadf']
    def eau(u, v):
        k = u * 60 % 60; i = int(k); a, b = C[i % 60], C[(i + 1) % 60]
        x, y = a[0] + (b[0] - a[0]) * (k - i), a[1] + (b[1] - a[1]) * (k - i)
        return Vector((cx + (x - cx) * v, cy + (y - cy) * v, 0.05))
    nappe(eau, 60, 14, lambda u, v: melange_c(TE[min(2, int(v * 3))], TE[min(3, int(v * 3) + 1)], v * 3 % 1), nom='sol-eau', matiere=mat_eau_oasis())
    rnd = random.Random(442)
    for k in range(30):
        a = k / 30 * 60
        x, y = C[int(a)]
        s = rnd.uniform(0.09, 0.17)
        scorie(cx + (x - cx) * 1.07, cy + (y - cy) * 1.07, s, 450 + k, -0.01, rnd.uniform(0.6, 0.95))
    # baigneurs
    for x, y, c in ((-0.62, 0.12, '#5b3a26'), (-0.12, 0.16, '#d9a441'), (-0.42, -0.36, '#2b2325')):
        cyl(0.055, 0.1, (x, y, 0.03), mat('#f1c27d', 0.6), n=12, r2=0.045); sphere(0.05, (x, y, 0.175), mat('#f1c27d', 0.6), n=12); sphere(0.052, (x, y, 0.19), mat(c, 0.9), (1, 1, 0.75), 12)
        pave((0.075, 0.075, 0.018), (x, y, 0.236), mat('#fbfaf6', 0.9), 20)
    # pavillon : plancher, poteaux, deux pans de tuiles, rideaux
    px, py, w, d = 0.52, 0.72, 1.36, 0.86
    pave((w + 0.1, d + 0.14, 0.09), (px, py, 0.045), mat(BOIS2, 0.8))
    b = Charpente()
    for sx in (-1, 0, 1):
        for sy in (-1, 1):
            b.poutre((px + sx * w * 0.46, py + sy * d * 0.44, 0.08), (px + sx * w * 0.46, py + sy * d * 0.44, 0.78), 0.05)
    for sy in (-1, 1):
        b.poutre((px - w * 0.52, py + sy * d * 0.44, 0.76), (px + w * 0.52, py + sy * d * 0.44, 0.76), 0.055)
    b.objet('ossature', mat('#7c2f23', 0.75))
    pave((w * 0.9, 0.03, 0.62), (px, py + d * 0.42, 0.42), mat('#ead9b8', 0.9)); pave((0.03, d * 0.86, 0.62), (px + w * 0.45, py, 0.42), mat('#ead9b8', 0.9))
    for k in (-1, 1):
        nomme(pave((0.36, 0.012, 0.3), (px + 0.3 * k, py + d * 0.42 + 0.02, 0.44), mat('#f3dc9b', 0.7, 0, 0.2)), 'baie-papier')
    m = Masse(443)
    for sg in (-1, 1):
        for j in range(8):
            for i in range(30):
                u0, u1 = i / 30, (i + 1) / 30; v0, v1 = j / 8, (j + 1) / 8
                def T(u, v):
                    y = sg * (0.04 + (d / 2 + 0.16) * v); return Vector((px - w / 2 - 0.14 + (w + 0.28) * u, py + y, 1.17 - 0.42 * v ** 0.8 + 0.05 * (abs(u - 0.5) * 2) ** 3 + 0.018 * math.sin(u * 30 * math.pi) ** 2 - 0.012 * (v * 8 % 1)))
                m.poly([T(u0, v0 + 0.001), T(u1, v0 + 0.001), T(u1, v1 - 0.001), T(u0, v1 - 0.001)], m.teinte(['#33424d', '#465a66', '#5c727e'], 0.3 + 0.4 * (i % 2) + 0.2 * m.rnd.random()), Vector((0, sg * 0.45, 0.9)).normalized())
    m.objet('toit')
    c = Charpente(); c.poutre((px - w / 2 - 0.16, py, 1.19), (px + w / 2 + 0.16, py, 1.19), 0.09, 0.07); c.objet('faitage', mat('#2b3740', 0.8))
    for sx in (-1, 1):
        maille([(px + sx * (w / 2 - 0.02), py - d / 2, 0.79), (px + sx * (w / 2 - 0.02), py + d / 2, 0.79), (px + sx * (w / 2 - 0.02), py, 1.13)], [(0, 1, 2)], mat('#ead9b8', 0.9), 'pignon')
    for k in range(4):  # noren
        x0 = px - 0.6 + 0.3 * k
        nappe(lambda u, v: Vector((x0 + 0.02 + 0.25 * u, py - d * 0.44 - 0.03 - 0.02 * math.sin(u * 6 + k) * v, 0.73 - 0.24 * v)), 8, 6, lambda u, v: '#f4ead4' if math.hypot(u - 0.5, (v - 0.5) * 0.95) < 0.24 else '#23508a', nom='noren')
    lanterne_pierre(-1.16, -0.62, 1.05); lanterne_pierre(0.24, -0.9, 0.95)
    for x in (px - 0.55, px + 0.6):
        suspension(x, py - d * 0.47, 0.56)
    tournage([(0.07, 0), (0.085, 0.11), (0.075, 0.11), (0.07, 0.03)], mat('#c99a5e', 0.8), (0.42, -0.28, 0), 16, 'seau'); personnage((0.86, -0.18, 0), '#e9e4f5', 30, 'debout', 0.4)
    for k, (x, y, h_, r) in enumerate(((-0.72, 0.0, 0.16, 0.12), (-0.3, 0.12, 0.2, 0.13), (-0.12, -0.24, 0.14, 0.1))):
        nuage([(x, y, h_, r), (x + 0.05, y + 0.04, h_ + 0.17, r * 1.05), (x - 0.02, y + 0.07, h_ + 0.35, r * 0.9), (x + 0.05, y + 0.1, h_ + 0.5, r * 0.6)], '#ffffff', 'vapeur', 0.36, 7 + k)
    bambous(-1.02, 1.05, 0.3, 0.22, 17, 444, (1.0, 1.5)); agave(1.18, -0.95, 0.2, 445, FOUGERE); buisson(-1.2, 0.35, 0.15, JUNGLE, 446, ['#e0528a', '#f7b3cb'], 0.2)
    scories([(1.22, -0.35, 0.12), (-0.75, -1.12, 0.13), (-1.2, -1.15, 0.09)], 49)


def l_forge():
    """Forge du volcan : fournaise alimentée par un canal de lave, enclume, armes et cheminée."""
    chemin([(0.3, -0.62), (0.12, -1.05), (0.0, -1.5)], larg=0.28, seed=451)
    P1, P2 = '#5b4e4e', '#7a6a66'
    pierre_ = mat_pierre('PierreForge', '#6f6264', '#40363a', (0.2, 0.11))
    x0, y0, w, d, h = 0.12, 0.55, 1.62, 1.1, 0.86
    # murs avec grande arche ouverte devant
    pave((0.14, d, h), (x0 - w / 2 + 0.07, y0, h / 2), pierre_); pave((0.14, d, h), (x0 + w / 2 - 0.07, y0, h / 2), pierre_); pave((w, 0.14, h), (x0, y0 + d / 2 - 0.07, h / 2), pierre_)
    A = contour_arc(1.02, 0.7, 'plein')
    yv = y0 - d / 2
    ext = [(-w / 2, 0), (-w / 2, h), (w / 2, h), (w / 2, 0)]
    pts = [(x0 + u, yv, z) for u, z in ext + A[::-1]]
    n = len(pts)
    maille(pts + [(a, b + 0.14, c) for a, b, c in pts], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)], pierre_, 'facade')
    ouverture(x0, yv, 0, 1.02, 0.7, 0, 'plein', mat('#000000', 1), mat_basalte('#8b7b75', '#a99890'), 0.07, 0.035)[0].hide_render = True
    # toit d'ardoise à deux pans
    m = Masse(452)
    for sg in (-1, 1):
        for j in range(8):
            for i in range(20):
                def T(u, v): return Vector((x0 - w / 2 - 0.1 + (w + 0.2) * u, y0 + sg * (0.01 + (d / 2 + 0.12) * v), h + 0.52 - 0.56 * v - 0.014 * (v * 8 % 1)))
                q = 0.5 * (j % 2) / 20
                a, b_ = min(1, i / 20 + q), min(1, (i + 1) / 20 + q)
                m.poly([T(a, j / 8 + 0.001), T(b_, j / 8 + 0.001), T(b_, (j + 1) / 8 - 0.001), T(a, (j + 1) / 8 - 0.001)], m.teinte(['#3b3440', '#544b58', '#6d6270'], m.rnd.random()), Vector((0, sg * 0.68, 0.73)))
                if j % 2 and i == 0:
                    m.poly([T(0, j / 8 + 0.001), T(q, j / 8 + 0.001), T(q, (j + 1) / 8 - 0.001), T(0, (j + 1) / 8 - 0.001)], m.teinte(['#3b3440', '#544b58'], 0.5), Vector((0, sg * 0.68, 0.73)))
    m.objet('toit')
    for sx in (-1, 1):
        maille([(x0 + sx * (w / 2 - 0.02), y0 - d / 2, h - 0.01), (x0 + sx * (w / 2 - 0.02), y0 + d / 2, h - 0.01), (x0 + sx * (w / 2 - 0.02), y0, h + 0.49)], [(0, 1, 2)], pierre_, 'pignon')
    # cheminée
    pave((0.36, 0.36, 1.25), (x0 - 0.48, y0 + 0.22, 1.05), pierre_); pave((0.44, 0.44, 0.08), (x0 - 0.48, y0 + 0.22, 1.69), mat_basalte('#8b7b75', '#a99890'))
    nomme(pave((0.24, 0.24, 0.03), (x0 - 0.48, y0 + 0.22, 1.73), mat_lave()), 'braises')
    nuage([(x0 - 0.48, y0 + 0.22, 1.8, 0.1), (x0 - 0.45, y0 + 0.24, 1.95, 0.13), (x0 - 0.36, y0 + 0.27, 2.12, 0.15), (x0 - 0.22, y0 + 0.3, 2.28, 0.15), (x0 - 0.05, y0 + 0.33, 2.38, 0.11)], '#a39a9b', 'fumee', 0.95, 8)
    # fournaise au fond
    four = [pave((0.56, 0.3, 0.56), (0, 0.15, 0.28), mat_basalte(P1, P2))] + ouverture(0, -0.005, 0.08, 0.36, 0.34, 0, 'plein', mat_lave(), mat_basalte('#8b7b75', '#a99890'), 0.04, 0.03)
    groupe(four, x0 + 0.36, y0 - 0.12, 0, -90); flamme(x0 + 0.3, y0 - 0.12, 0.1, 0.24, 5, False)
    lueur(x0 - 0.05, y0 - 0.15, 0.42, 6); lueur(x0 + 0.05, y0 - 0.68, 0.3, 2.5)
    # canal de lave
    K = [(-1.32, 0.98), (-1.12, 0.55), (-1.05, 0.1), (-0.72, -0.12), (-0.28, -0.18)]
    coulee(K, lambda v: 0.075, lambda x, y: 0.03, 0.012, 'sol-coulee')
    C_ = courbe3([(*p, 0) for p in K], 0.13)
    M = Maconnerie()
    for a, b_ in zip(C_, C_[1:]):
        e = (b_ - a).normalized(); q = Vector((-e.y, e.x, 0)); c = (a + b_) / 2
        for sg in (-1, 1):
            M.bloc((c.x + q.x * 0.13 * sg, c.y + q.y * 0.13 * sg, 0.055), math.atan2(e.y, e.x), 0.12, 0.085, 0.12)
    M.objet('margelle', mat_basalte(P1, '#8b7b75'))
    tournage([(0.2, 0), (0.2, 0.13), (0.14, 0.13), (0.14, 0.05)], mat_basalte(P1, P2), (-0.2, -0.2, 0), 14, 'creuset', False); flaque(-0.2, -0.2, 0.145, 0.145, 0.1, 3, 0.02)
    # enclume, forgeron, épée rougie
    ex, ey = 0.72, -0.36
    cyl(0.1, 0.17, (ex, ey, 0), mat(BOIS, 0.9), n=14)
    fer = mat('#5a616b', 0.35, 0.75)
    pave((0.16, 0.09, 0.05), (ex, ey, 0.195), fer); pave((0.08, 0.06, 0.05), (ex, ey, 0.24), fer); pave((0.27, 0.105, 0.05), (ex, ey, 0.285), fer); cyl(0.045, 0.14, (ex - 0.19, ey, 0.285), fer, n=10, r2=0.006, rot=(0, -math.pi / 2, 0))
    pave((0.32, 0.03, 0.012), (ex + 0.06, ey, 0.318), mat('#ff8a2c', 0.5, 0, 1.0), 14)
    personnage((ex + 0.1, ey + 0.24, 0), '#8f4b2c', 180, 'debout', 0.52); pave((0.1, 0.02, 0.2), (ex + 0.1, ey + 0.18, 0.28), mat('#4b3426', 0.9))
    c = Charpente(); c.poutre((ex + 0.03, ey + 0.2, 0.42), (ex - 0.05, ey + 0.06, 0.52), 0.02); c.objet('manche', mat(BOIS2, 0.9)); pave((0.07, 0.07, 0.11), (ex - 0.05, ey + 0.05, 0.53), fer, 20)
    # râtelier d'armes, boucliers, tonneau
    c = Charpente()
    for x in (0.86, 1.26):
        c.poutre((x, -0.92, 0), (x, -0.86, 0.44), 0.035)
    for z in (0.16, 0.36):
        c.poutre((0.82, -0.91 + z * 0.1, z), (1.3, -0.91 + z * 0.1, z), 0.028)
    c.objet('ratelier', mat(BOIS2, 0.85))
    for k in range(4):
        x = 0.92 + 0.1 * k
        pave((0.03, 0.01, 0.4), (x, -0.94, 0.27), mat('#cfd6dc', 0.25, 0.85)); pave((0.085, 0.022, 0.018), (x, -0.94, 0.44), mat('#d9a83c', 0.3, 0.8)); pave((0.018, 0.018, 0.08), (x, -0.94, 0.49), mat('#5b2e22', 0.9))
    for x, z, c1 in ((x0 - 0.68, 0.6, '#a3262f'), (x0 + 0.68, 0.6, '#1f5f8b')):
        for r, col, e in ((0.115, '#d9a83c', 0), (0.095, c1, 0.008), (0.03, '#d9a83c', 0.02)):
            cyl(r, 0.02, (x, yv - 0.015 - e, z), mat(col, 0.4, 0.5 if r != 0.095 else 0), n=20, rot=(math.pi / 2, 0, 0))
    tournage([(0.1, 0), (0.125, 0.12), (0.1, 0.25), (0.085, 0.25), (0.09, 0.2)], mat(BOIS2, 0.85), (1.12, 0.05, 0), 16, 'tonneau'); forme_plane([(1.12 + math.cos(k / 16 * math.tau) * 0.095, 0.05 + math.sin(k / 16 * math.tau) * 0.095) for k in range(16)], 0.215, mat_eau(), 'eau')
    pied_lanterne(-0.62, -0.95, 0.58, 0)
    scories([(-1.22, -0.55, 0.15), (1.2, 1.22, 0.14), (-1.25, 1.25, 0.17), (0.62, -1.25, 0.1), (-1.0, -1.15, 0.1)], 50); agave(1.24, -0.42, 0.18, 453, FOUGERE)


def l_nid():
    """Nid de dragon : œufs tachetés et dragonneau sorti de sa coquille."""
    chemin([(0.32, -0.92), (0.12, -1.2), (0.0, -1.5)], larg=0.26, seed=461)
    relief(lambda x, y: 0.14 * math.exp(-((math.hypot(x, y - 0.15) - 0.88) / 0.22) ** 2), seed=51, theme='volcan')
    colonnes(lambda x, y: (1.15 * doux((y - 0.72 + 0.3 * abs(x + 0.4)) / 0.5) * (0.8 + 0.5 * bruit.noise(Vector((x * 2, y * 2, 1))))) if y > 0.86 - 0.12 * abs(x) and abs(x) < 1.25 else 0, 0.13, -1.3, 1.3, 0.6, 1.4, 52)
    cx, cy = -0.02, 0.05
    m = Masse(462)  # nid de branches
    for k in range(230):
        a, t = m.rnd.uniform(0, 6.283), m.rnd.random()
        r, z = 0.72 + 0.17 * math.cos(t * math.pi) * m.rnd.uniform(0.6, 1.1), 0.05 + 0.3 * math.sin(t * math.pi) * m.rnd.uniform(0.5, 1.0)
        e, tg = Vector((math.cos(a), math.sin(a), 0)), Vector((-math.sin(a), math.cos(a), 0))
        d = (tg * m.rnd.choice((-1, 1)) + m.alea() * 0.4); d.z *= 0.6; d.normalize()
        p, l = Vector((cx, cy, z)) + e * r, m.rnd.uniform(0.14, 0.3)
        m.branche([p - d * l - e * 0.05, p + e * 0.02, p + d * l - e * 0.05], m.rnd.uniform(0.014, 0.026), 0.008, m.teinte(['#3a2a26', '#5e4334', '#8a6748'], m.rnd.random()), 6)
    m.objet('nid')
    cyl(0.68, 0.09, (cx, cy, 0.0), mat_bruitee('Paille', '#a07a3c', '#d9b76a', 26, 0.8), n=36)
    def oeuf(x, y, h, c1, c2, sd, pen=0.0, casse=False):
        rnd = random.Random(sd)
        T = [(rnd.uniform(0, 1), rnd.uniform(0.15, 0.9), rnd.uniform(0.05, 0.1)) for _ in range(15)]
        def P(u, v):
            a, b = u * math.tau, (v - 0.5) * math.pi
            r = 0.36 * h * math.cos(b) * (1 - 0.16 * math.sin(b)); return Vector((math.cos(a) * r, math.sin(a) * r, h * 0.5 * (1 + math.sin(b))))
        def col(u, v):
            for a, b, q in T:
                if math.hypot(min(abs(u - a), 1 - abs(u - a)) * 2.2 * math.cos((v - 0.5) * 3), v - b) < q:
                    return c2
            return c1
        if casse:
            Q = lambda u, v: P(u, v * (0.5 + 0.07 * abs((u * 9 % 1) - 0.5) * 2))
            return groupe([nappe(Q, 54, 16, lambda u, v: col(u, v * 0.5), vers=(0, 0, h * 0.4), nom='coquille', matiere=mat_couleurs('Coquille', 0.35))], x, y, 0.08, pen)
        o = nappe(P, 150, 90, col, vers=(0, 0, h * 0.45), nom='oeuf', matiere=mat_couleurs('Coquille', 0.35)); o.rotation_euler = (math.radians(pen), math.radians(pen * 0.7), 0); o.location = (x, y, 0.08)
    oeuf(-0.42, 0.2, 0.52, '#c9402f', '#f0b04a', 1, 7); oeuf(-0.12, 0.44, 0.5, '#7b4fb0', '#e0c3f5', 2, -8); oeuf(-0.4, -0.22, 0.44, '#2f7fa8', '#bfe6ee', 3, 10)
    oeuf(0.3, 0.12, 0.5, '#2f9e7b', '#d6f0b4', 4, 0, True)
    dragon(0.2, -0.08, 0.1, -72, 0.44, ('#14604f', '#1f8c6e', '#3bb58a', '#7fd9a4'), ('#f0d48a', '#faecb8'), ('#f0a03a', '#e06a2f'), True, 463)
    pieces(0.92, -0.42, 0.17, 0.1, 70, 5); gemme(0.74, -0.62, 0.17, '#e0384f', 0, 18, 200, 2); gemme(1.12, -0.5, 0.14, '#3b8fe0', 0, 14, 20, 3); gemme(-0.98, -0.62, 0.3, '#e0384f', 0, 8, 120, 4); gemme(-1.1, -0.5, 0.2, '#f0803c', 0, 20, 150, 5)
    explorateur(-0.62, -1.02, '#d99a2b', '#8a5f3e', 0.42, 0, 20); torche(0.78, -1.08, 0.48)
    scories([(1.2, 0.35, 0.14), (-1.22, 0.3, 0.16), (-1.25, -1.15, 0.11), (1.22, -0.95, 0.1)], 53); agave(-0.95, -1.2, 0.16, 464, FOUGERE); touffes_seches([(1.25, -0.1), (-1.28, -0.15)], 465, 0.15, ('#7f8f4a', '#a3ad5a', '#c4c777'))


def l_station():
    """Station des volcanologues : dômes blancs, antenne parabolique et capteurs."""
    chemin([(0.12, -0.72), (0.05, -1.1), (0.0, -1.5)], larg=0.28, seed=471)
    relief(lambda x, y: 0.12 * math.exp(-(((x + 1.0) / 0.3) ** 2 + ((y - 0.3) / 0.6) ** 2)), seed=54, theme='volcan')
    bl, gr, orr = mat('#f1efe9', 0.5), mat('#5b626c', 0.5, 0.4), mat('#e8672a', 0.55)
    def dome(x, y, r, bande=True, n=36):
        H = 0.2
        cyl(r * 1.06, 0.06, (x, y, 0), gr, n=n)
        prof = [(r, 0.05), (r, H)] + [(r * math.cos(t), H + r * 0.92 * math.sin(t)) for t in [k / 14 * math.pi / 2 for k in range(1, 14)]] + [(0.004, H + r * 0.92)]
        tournage(prof, bl, (x, y, 0), n, 'dome')
        if bande:
            tournage([(r * 1.012, H + 0.005), (r * 1.018, H + 0.02), (r * 1.012, H + 0.075), (r * 0.98, H + 0.075)], orr, (x, y, 0), n, 'bande')
        b = Charpente()  # nervures
        for k in range(8):
            a = k / 8 * math.tau
            b.polyligne([Vector((x + math.cos(a) * r * 1.004 * math.cos(t), y + math.sin(a) * r * 1.004 * math.cos(t), H + r * 0.926 * math.sin(t))) for t in [j / 10 * math.pi / 2 for j in range(2, 11)]], 0.012)
        b.objet('nervures', mat('#c9ccd0', 0.6))
        return H + r * 0.92
    ht = dome(-0.35, 0.42, 0.62); dome(0.72, 0.62, 0.4)
    cyl(0.17, 0.55, (0.24, 0.53, 0.19), bl, n=20, rot=(0, math.pi / 2, 0.1))
    # sas d'entrée, hublots
    pave((0.42, 0.34, 0.46), (-0.3, -0.22, 0.23), bl); pave((0.46, 0.38, 0.035), (-0.3, -0.22, 0.475), orr); ouverture(-0.3, -0.392, 0.02, 0.24, 0.36, 0, 'plein', mat('#40566b', 0.3, 0.3), gr, 0.025, 0.02)
    nomme(pave((0.1, 0.03, 0.05), (-0.3, -0.42, 0.44), mat('#ffe2a0', 0.5, 0, 1.0)), 'lantern-sas')
    for cx, cy, r, L in ((-0.35, 0.42, 0.62, (195, 160, 235, 330)), (0.72, 0.62, 0.4, (250, 300, 10, 90))):
        for a in L:
            t = math.radians(a)
            e = Vector((math.cos(t), math.sin(t), 0))
            el = 0.62
            p = Vector((cx, cy, 0.2)) + e * r * math.cos(el) + Vector((0, 0, r * 0.92 * math.sin(el)))
            q = (e * math.cos(el) + Vector((0, 0, math.sin(el)))).to_track_quat('Z', 'Y').to_euler()
            cyl(0.085, 0.03, p, gr, n=20, rot=tuple(q)); nomme(cyl(0.066, 0.036, p, mat('#9fd0e6', 0.2), n=20, rot=tuple(q)), 'hublot')
            if NUIT:
                recolorer(bpy.context.active_object, LUEUR())
    # parabole
    cyl(0.03, 0.2, (-0.35, 0.42, ht - 0.02), gr, n=10)
    par = tournage([(0.004, 0)] + [(0.3 * k / 9, 0.13 * (k / 9) ** 2) for k in range(1, 10)] + [(0.3, 0.137)] + [(0.29 * k / 9, 0.13 * (k / 9) ** 2 + 0.018) for k in range(9, 0, -1)], bl, (0, 0, 0), 32, 'parabole', True, False)
    b = Charpente()
    for k in range(3):
        a = k / 3 * math.tau
        b.poutre((math.cos(a) * 0.26, math.sin(a) * 0.26, 0.11), (0, 0, 0.3), 0.012)
    pt = b.objet('bras', gr); so = sphere(0.03, (0, 0, 0.3), orr, n=10)
    bpy.context.view_layer.update()
    T = Matrix.Translation((-0.35, 0.42, ht + 0.16)) @ Matrix.Rotation(math.radians(-115), 4, 'Z') @ Matrix.Rotation(math.radians(42), 4, 'Y')
    for o in (par, pt, so):
        o.matrix_world = T @ o.matrix_world
    # mât de mesures
    b = Charpente()
    mx, my = 1.12, -0.12
    for sx, sy in ((-1, -1), (1, -1), (0, 1)):
        b.poutre((mx + sx * 0.1, my + sy * 0.1, 0), (mx + sx * 0.02, my + sy * 0.02, 1.45), 0.017)
    for k in range(9):
        q = 0.1 - 0.08 * k / 9; z = 0.05 + 0.155 * k
        P = [Vector((mx + sx * q, my + sy * q, z)) for sx, sy in ((-1, -1), (1, -1), (0, 1), (-1, -1))]
        b.polyligne(P, 0.011)
    b.poutre((mx - 0.15, my, 1.4), (mx + 0.15, my, 1.4), 0.014); b.objet('mat', orr)
    for sx in (-1, 1):
        sphere(0.034, (mx + 0.15 * sx, my, 1.44), bl, n=10)
    nomme(sphere(0.028, (mx, my, 1.5), mat('#ff5a3c', 0.4, 0, 1.0), n=10), 'feu-mat')
    # panneaux solaires, caisses, sismographe, fumerolle étudiée
    for k in range(2):
        o = pave((0.3, 0.2, 0.014), (0.52 + 0.33 * k, 0.02, 0.17), mat('#1f3f73', 0.2, 0.4)); o.rotation_euler = (math.radians(38), 0, 0)
        c = Charpente(); c.poutre((0.52 + 0.33 * k, 0.06, 0), (0.52 + 0.33 * k, 0.05, 0.18), 0.02)
        for j in (-1, 0, 1):
            c.poutre((0.52 + 0.33 * k + 0.09 * j, -0.065, 0.115), (0.52 + 0.33 * k + 0.09 * j, 0.09, 0.242), 0.006)
        c.objet('support', gr)
    for x, y, s, c in ((0.42, -0.5, 0.16, '#e8b23a'), (0.6, -0.46, 0.12, '#5b626c'), (0.45, -0.49, 0.1, '#e8672a')):
        z = 0.128 if s == 0.1 else 0
        pave((s, s * 0.8, s * 0.8), (x, y, z + s * 0.4), mat(c, 0.6), 12); pave((s * 1.02, s * 0.1, s * 0.82), (x, y, z + s * 0.4), gr, 12)
    flaque(-0.92, -0.72, 0.2, 0.13, 0.014, 4, 0.2); relief(lambda x, y: 0.05 * math.exp(-((math.hypot((x + 0.92) / 1.4, y + 0.72) - 0.2) / 0.06) ** 2), lambda x, y: math.hypot((x + 0.92) / 1.4, y + 0.72) - 0.13, seed=55, theme='volcan')
    nuage([(-0.95, -0.68, 0.16, 0.06), (-0.97, -0.64, 0.28, 0.07), (-0.93, -0.61, 0.42, 0.065), (-0.97, -0.6, 0.54, 0.045)], '#f1eeec', 'vapeur', 0.5, 9)
    argent = '#cdd4db'
    for x, y, rz in ((-0.6, -0.92, 200), (0.3, -0.78, 20)):
        personnage((x, y, 0), argent, rz, 'debout', 0.44); sphere(0.055, (x, y, 0.42), mat(argent, 0.3, 0.6), n=14); sphere(0.036, (x + (-0.022 if x < 0 else 0.0), y - 0.026, 0.42), mat('#e8a03a', 0.15, 0.5), n=12)
    c = Charpente(); c.poutre((-0.66, -0.9, 0.27), (-0.84, -0.8, 0.12), 0.012); c.objet('sonde', gr)
    cyl(0.012, 0.62, (1.2, -0.78, 0), gr, n=6); nappe(lambda u, v: Vector((1.2 - 0.26 * u, -0.78 + 0.02 * math.sin(u * 6), 0.6 - 0.16 * v)), 12, 4, lambda u, v: '#f1efe9' if 0.36 < v < 0.64 else '#e8672a', nom='drapeau')
    scories([(-1.2, 1.15, 0.18), (1.2, 1.2, 0.15), (-1.22, -0.2, 0.12), (0.85, -1.15, 0.12), (-0.2, 1.28, 0.1)], 56); agave(-1.15, -1.2, 0.17, 472, FOUGERE); touffes_seches([(0.6, -1.25), (1.28, 0.3)], 473, 0.15, ('#7f8f4a', '#a3ad5a', '#c4c777'))
    lueur(-0.9, -0.72, 0.25, 2)


def l_cascade():
    """Cascade de lave entre les orgues de basalte."""
    chemin([(0.55, -0.98), (0.2, -1.22), (0.0, -1.5)], larg=0.26, seed=481)
    xc = -0.12
    def h(x, y):
        if y < 0.42 + 0.35 * bruit.noise(Vector((x * 1.3, 2, 0))) - 0.28 * abs(x + 0.1):
            return 0
        k = 2.15 - 0.55 * abs(x + 0.3) ** 1.5 + 0.3 * bruit.noise(Vector((x * 2.2, y * 2.2, 6)))
        k *= 0.55 + 0.45 * doux((y - 0.2) / 0.7)
        if abs(x - xc) < 0.27:
            return 1.62 if y > 0.62 else 0
        return max(0.2, k)
    colonnes(h, 0.13, -1.38, 1.4, 0.0, 1.42, 57)
    Zh, yf = 1.68, 0.5
    def chute(u, v):
        a = (u - 0.5) * 2
        if v < 0.3:
            t = v / 0.3; y, z = 1.35 - (1.35 - yf - 0.1) * t, Zh
        elif v < 0.4:
            t = (v - 0.3) / 0.1; y, z = yf + 0.1 - 0.12 * math.sin(t * math.pi / 2), Zh - 0.1 * (1 - math.cos(t * math.pi / 2))
        else:
            t = (v - 0.4) / 0.6; y, z = yf - 0.02 - 0.09 * t, Zh - 0.1 - (Zh - 0.12) * t
        l = 0.2 + 0.09 * max(0, v - 0.4)
        b = (1 - a * a) ** 0.5 * 0.07 + 0.018 * math.sin(a * 9 + 1)
        return Vector((xc + a * l, y - (b if v >= 0.35 else 0), z + (b * 0.6 if v < 0.35 else 0)))
    # lave étirée dans le sens de la chute
    LV = ['#a81f0c', '#e2460f', '#ff7a18', '#ffb02e', '#ffe07a']
    def clv(u, v):
        q = 4 * max(0, min(0.999, 0.5 + 0.75 * bruit.noise(Vector((u * 6 + 0.5 * math.sin(v * 9), v * 2.6, 3))) + 0.28 * bruit.noise(Vector((u * 15, v * 5, 7)))))
        return melange_c(LV[int(q)], LV[int(q) + 1], q % 1)
    nappe(chute, 150, 170, clv, vers=(xc, 3, 0.5), nom='cascade-lave', matiere=mat_ardent())
    # bassin, trop-plein
    cx, cy = -0.12, -0.02
    C = contour_organique(cx, cy, 0.72, 0.5, 3, 60, 0.09)
    forme_plane(C, 0.04, mat_lave('LaveMare', 3.2), 'sol-lave')
    rnd = random.Random(482)
    for k in range(34):
        x, y = C[int(k / 34 * 60)]
        if y > 0.36:
            continue
        s = rnd.uniform(0.08, 0.16)
        scorie(cx + (x - cx) * 1.07, cy + (y - cy) * 1.08, s, 580 + k, 0, rnd.uniform(0.6, 1.0))
    coulee([(-0.62, -0.3), (-0.88, -0.6), (-0.86, -0.95), (-1.1, -1.25)], lambda v: 0.1 * (1 - 0.55 * v), lambda x, y: 0.0, 0.03, 'sol-coulee')
    nuage([(xc - 0.28, 0.22, 0.14, 0.09), (xc - 0.33, 0.24, 0.27, 0.09), (xc - 0.3, 0.26, 0.4, 0.065), (xc + 0.32, 0.2, 0.13, 0.08), (xc + 0.36, 0.22, 0.25, 0.07)], '#cfc4c1', 'vapeur', 0.55, 11)
    for x, y, s in ((0.15, -0.12, 0.09), (-0.4, 0.06, 0.08), (-0.02, -0.28, 0.06)):
        forme_plane(contour_organique(x, y, s * 1.2, s, int(x * 100) + 200, 14, 0.2), 0.052, mat_basalte('#3a2c2c', '#5d4842'), 'sol-croute')
    # belvédère de bois et explorateurs
    b = Charpente()
    for k in range(8):
        b.poutre((0.68 + 0.085 * k, -0.86, 0.2), (0.68 + 0.085 * k, -0.48, 0.2), 0.074, 0.022)
    for x in (0.7, 1.26):
        for y in (-0.82, -0.52):
            b.poutre((x, y, 0), (x, y, 0.44 if y > -0.6 or x < 1 else 0.44), 0.032)
    for y in (-0.48,):
        b.poutre((0.68, y, 0.42), (1.28, y, 0.42), 0.024)
    b.poutre((0.7, -0.82, 0.42), (0.7, -0.48, 0.42), 0.024); b.poutre((1.26, -0.82, 0.42), (1.26, -0.48, 0.42), 0.024); b.objet('belvedere', mat(BOIS2, 0.85))
    for k in range(2):
        pave((0.26, 0.09, 0.066 * (k + 1)), (0.97, -0.99 + 0.09 * k, 0.033 * (k + 1)), mat(BOIS, 0.9))
    explorateur(0.86, -0.64, '#2f9e6b', '#f4f1ea', 0.4, 0.21, 0); explorateur(1.1, -0.68, '#f2b52e', '#e8453c', 0.38, 0.21, 0)
    torche(-0.42, -1.0, 0.48); torche(1.18, -1.15, 0.42)
    lueur(xc, 0.12, 0.9, 7); lueur(xc, -0.2, 0.35, 4)
    scories([(1.2, 0.1, 0.16), (-1.2, 0.05, 0.17), (0.35, -1.2, 0.08), (-1.28, -0.5, 0.1)], 58); agave(-1.22, -0.88, 0.15, 483, FOUGERE); buisson(1.25, -0.2, 0.12, JUNGLE, 484)


def mat_ardent():
    """Lave teintée par les sommets (cascade) : luit de sa propre couleur, jour et nuit."""
    m = bpy.data.materials.get('Ardent')
    if m:
        return m
    m = mat_sommets().copy(); m.name = 'Ardent'
    N, L = m.node_tree.nodes, m.node_tree.links
    b = N.get('Principled BSDF'); b.inputs['Roughness'].default_value = 0.45
    a = next(n for n in N if n.type == 'ATTRIBUTE')
    L.new(a.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 1.0 if NUIT else 0.65
    return m


def l_temple():
    """Temple du feu : pyramide à degrés, rigoles de lave et brasier au sommet."""
    chemin([(0.0, -1.0), (0.0, -1.25), (0.0, -1.5)], larg=0.34, seed=491)
    relief(lambda x, y: 0.1 * math.exp(-((y - 1.3) / 0.14) ** 2) * doux((1.35 - abs(x)) / 0.3), seed=59, theme='volcan')
    P = [mat_pierre('PierreTemple', '#8a7873', '#51444a', (0.24, 0.12)), mat_basalte('#6b5b5a', '#927f79'), mat_basalte('#9a877f', '#b8a59a')]
    y0, z = 0.28, 0.0
    lav = mat_lave()
    T = [(2.05, 0.36), (1.6, 0.34), (1.18, 0.32), (0.78, 0.3)]
    for i, (c, h) in enumerate(T):
        pave((c, c, h), (0, y0, z + h / 2), P[0]); pave((c + 0.07, c + 0.07, 0.055), (0, y0, z + h - 0.027), P[2])
        # frise de glyphes incandescents
        for face in range(4):
            a = face * math.pi / 2
            for k in range(int(c / 0.2)):
                u = -c / 2 + 0.1 + (c - 0.2) * k / max(1, int(c / 0.2) - 1)
                if face == 0 and abs(u) < 0.36:
                    continue
                q = Vector((math.cos(a) * u + math.sin(a) * (c / 2 + 0.004), math.sin(a) * u - math.cos(a) * (c / 2 + 0.004), 0))
                pave((0.055, 0.012, 0.075 if k % 2 else 0.035), (q.x, y0 + q.y, z + h * 0.45), lav, face * 90)
                if k % 2 == 0:
                    pave((0.022, 0.012, 0.09), (q.x, y0 + q.y, z + h * 0.45), lav, face * 90)
        z += h
    # escalier central et rigoles
    n = 15
    ya, yb = -1.02, y0 - 0.38
    for k in range(n):
        t = k / n
        zz = z * (k + 1) / n
        yy = ya + (yb - ya) * t
        pave((0.36, yb - yy + 0.12, z / n + 0.002), (0, (yy + yb + 0.12) / 2, zz - z / n / 2), P[2] if k % 2 else P[1])
    for sg in (-1, 1):
        v = [(sg * 0.18 + e, yy, zz) for e in (0, sg * 0.17) for yy, zz in ((ya - 0.06, 0), (ya - 0.06, 0.1), (yb + 0.1, z + 0.1), (yb + 0.1, 0))]
        maille(v, [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], P[1], 'rampe')
        zr = lambda y: 0.1 + z * (y - ya + 0.06) / (yb + 0.1 - ya + 0.06)
        nappe(lambda u, w: Vector((sg * (0.225 + 0.085 * u), yb + 0.08 + (ya - 0.05 - yb - 0.08) * w, zr(yb + 0.08 + (ya - 0.05 - yb - 0.08) * w) + 0.004 + 0.02 * math.sin(u * math.pi))), 6, 50, lambda u, w: '#ffffff', nom='rigole', matiere=lav)
        flaque(sg * 0.29, ya - 0.17, 0.14, 0.1, 0.014, 5 + sg, 0.12); torche(sg * 0.62, -1.04, 0.5, 0, 0.21)
    # édicule du sommet : quatre piliers, vasque et feu
    for sx in (-1, 1):
        for sy in (-1, 1):
            pave((0.1, 0.1, 0.4), (sx * 0.27, y0 + sy * 0.27, z + 0.2), P[1]); pave((0.13, 0.13, 0.04), (sx * 0.27, y0 + sy * 0.27, z + 0.42), P[2])
            v = [(sx * 0.27 + a, y0 + sy * 0.27 + b, z + 0.43) for a, b in ((-0.06, -0.06), (0.06, -0.06), (0.06, 0.06), (-0.06, 0.06))] + [(sx * 0.32, y0 + sy * 0.32, z + 0.68)]
            maille(v, [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], P[2], 'corne')
    tournage([(0.13, 0), (0.08, 0.05), (0.08, 0.1), (0.21, 0.2), (0.22, 0.24), (0.15, 0.22)], P[2], (0, y0, z), 12, 'vasque', False)
    flamme(0, y0, z + 0.19, 0.62, 77)
    # gardiens de pierre
    for sg in (-1, 1):
        x, y = sg * 1.12, -0.82
        pave((0.3, 0.3, 0.12), (x, y, 0.06), P[1]); pave((0.21, 0.19, 0.34), (x, y, 0.29), P[0]); pave((0.27, 0.23, 0.22), (x, y, 0.56), P[2]); pave((0.32, 0.26, 0.05), (x, y, 0.69), P[1])
        for e in (-1, 1):
            pave((0.055, 0.012, 0.035), (x + e * 0.062, y - 0.117, 0.59), lav); pave((0.045, 0.06, 0.2), (x + e * 0.125, y - 0.05, 0.3), P[1])
        pave((0.12, 0.012, 0.03), (x, y - 0.117, 0.505), lav)
    explorateur(0.0, -0.72, '#d99a2b', '#8a5f3e', 0.4, z * 4 / 15, 0)
    lueur(0, y0 - 0.1, z + 0.55, 5); lueur(-0.4, -1.0, 0.35, 2.5); lueur(0.4, -1.0, 0.35, 2.5)
    for i, (x, y, r) in enumerate(((-1.2, -0.3, 0.17), (1.22, -0.25, 0.15), (-1.22, 1.1, 0.18), (1.2, 1.15, 0.17))):
        buisson(x, y, r, JUNGLE, 492 + i, ['#e8453c', '#f7a03c'], 0.12)
    dattier(-1.22, 0.45, 1.15, 0.48, 496, False, 0.08, 180); agave(1.22, 0.35, 0.2, 497, FOUGERE); agave(-0.88, -1.22, 0.16, 498, FOUGERE); scories([(0.95, -1.22, 0.1), (1.28, 0.75, 0.1)], 60)


# ---------- Propositions, 2 × 2 ----------
def l_dragon():
    """Dragon rouge sur son trésor, dans un cirque de basalte."""
    chemin([(-1.25, -2.0), (-1.6, -2.6), (-1.65, -3.3)], larg=0.42, seed=501); chemin([(1.3, -2.1), (1.6, -2.6), (1.65, -3.3)], larg=0.42, seed=502)
    relief(lambda x, y: 0.2 * math.exp(-(((x - 0.1) / 1.9) ** 2 + ((y - 0.95) / 2.0) ** 2) ** 3) + 0.1 * math.exp(-((math.hypot(x, y) - 2.5) / 0.3) ** 2), seed=61, theme='volcan')
    def h(x, y):
        a = math.atan2(y - 0.3, x)
        q = math.hypot(x, (y - 0.3))
        f = doux((math.sin(a) + (0.05 if x > 0 else -0.42)) / 0.5)
        if q < 2.35 + 0.2 * bruit.noise(Vector((a * 2, 0, 1))) or q > 3.15 or f <= 0.02 or max(abs(x), abs(y)) > 3.0:
            return 0
        return f * (1.35 + 0.8 * bruit.noise(Vector((a * 2.4, 3, 1))) + 0.6 * bruit.noise(Vector((x * 2, y * 2, 5)))) * (0.75 + 0.25 * doux((q - 2.3) / 0.4))
    colonnes(h, 0.17, -3.1, 3.1, -0.4, 3.1, 62)
    dragon(0.12, 0.12, 0.17, -58, 1.36, seed=503)
    pieces(-0.75, -0.95, 0.72, 0.34, 420, 6, 0.0); pieces(0.95, -1.2, 0.5, 0.22, 230, 7); pieces(1.75, -0.35, 0.42, 0.2, 170, 8); pieces(-1.75, -0.2, 0.45, 0.22, 170, 9)
    for i, (x, y, h_, c, z_) in enumerate(((-1.05, -1.2, 0.24, '#e0384f', 0.16), (-0.45, -1.3, 0.2, '#3b8fe0', 0.12), (0.8, -1.4, 0.2, '#35b36b', 0.1), (1.2, -1.05, 0.22, '#e0384f', 0.14), (1.9, -0.55, 0.18, '#9b51e0', 0.1), (-1.95, -0.4, 0.2, '#35b36b', 0.1))):
        gemme(x, y, h_, c, z_, 16, 70 * i, i)
    # coffre ouvert, couronne, épée et bouclier d'un chevalier
    bois, fer = mat('#7a4a2a', 0.8), mat('#d9a83c', 0.3, 0.8)
    x, y = 0.28, -1.75
    pave((0.52, 0.32, 0.24), (x, y, 0.12), bois, 8)
    for k in (-1, 1):
        pave((0.05, 0.335, 0.25), (x + 0.17 * k, y + 0.024 * k, 0.122), fer, 8)
    pieces(x, y, 0.2, 0.09, 80, 11, 0.21)
    o = pave((0.52, 0.32, 0.09), (x - 0.02, y + 0.24, 0.35), bois, 8); o.rotation_euler = (math.radians(-68), 0, math.radians(8))
    tournage([(0.1, 0), (0.1, 0.07), (0.092, 0.07), (0.092, 0)], fer, (-0.72, -0.98, 0.37), 20, 'couronne', False, False)
    for k in range(6):
        a = k / 6 * math.tau; cyl(0.022, 0.06, (-0.72 + math.cos(a) * 0.096, -0.98 + math.sin(a) * 0.096, 0.435), fer, n=4, r2=0.002, lisse=False)
    o = pave((0.045, 0.014, 0.62), (-1.55, -1.35, 0.33), mat('#cfd6dc', 0.25, 0.85), 20); o.rotation_euler = (math.radians(12), math.radians(9), 0.3); pave((0.18, 0.03, 0.03), (-1.51, -1.41, 0.6), fer, 20); cyl(0.018, 0.12, (-1.5, -1.42, 0.61), mat('#5b2e22', 0.9), n=8)
    for r, c, e in ((0.21, '#cfd6dc', 0), (0.175, '#1f5f8b', 0.012), (0.05, '#d9a83c', 0.03)):
        cyl(r, 0.03, (-1.95, -1.55 - e * 0.7, 0.17 + e), mat(c, 0.4, 0.5), n=26, rot=(math.radians(62), 0, math.radians(-25)))
    # chevalier prudent derrière son rocher
    scorie(1.55, -2.1, 0.36, 611, 0, 1.0); personnage((1.95, -2.35, 0), '#aeb7c0', 30, 'debout', 0.58); sphere(0.075, (1.95, -2.35, 0.545), mat('#cfd6dc', 0.3, 0.8), n=12); nappe(lambda u, v: Vector((1.95 + 0.02 * math.sin(v * 8), -2.33 + 0.12 * u, 0.62 + 0.09 * math.sin(u * 3) * (1 - v) + 0.03 * v)), 6, 4, lambda u, v: '#d9435e', nom='plumet')
    # lave
    for x, y, rx, ry, sd in ((-2.35, 0.75, 0.42, 0.3, 4), (2.4, 0.7, 0.38, 0.32, 6)):
        flaque(x, y, rx, ry, 0.03, sd, 0.12, mat_lave('LaveMare', 3.2)); rnd = random.Random(sd)
        for k in range(18):
            a = k / 18 * math.tau; scorie(x + math.cos(a) * rx * 1.12, y + math.sin(a) * ry * 1.12, rnd.uniform(0.07, 0.14), 700 + sd * 20 + k)
        lueur(x, y - 0.1, 0.6, 7)
    coulee([(-2.4, 0.5), (-2.65, -0.1), (-2.45, -0.8), (-2.75, -1.6)], lambda v: 0.13 * (1 - 0.6 * v), lambda x, y: 0.0, 0.035, 'sol-coulee')
    lueur(0.5, -1.4, 1.1, 5, (1.0, 0.5, 0.2))
    torche(-0.78, -2.45, 0.8, 0, 0.3); torche(0.8, -2.5, 0.8, 0, 0.3)
    m = Masse(504)  # ossements
    for x, y, a in ((-2.55, -2.3, 0.4), (-2.35, -2.5, 1.9), (2.6, -1.5, 0.9)):
        d = Vector((math.cos(a), math.sin(a), 0)); p = Vector((x, y, 0.04))
        m.branche([p - d * 0.17, p + d * 0.17], 0.024, 0.024, lin('#e6dcc4'), 8)
        for s_ in (-1, 1):
            for w in (-1, 1):
                m.coeur(p + d * 0.18 * s_ + Vector((-d.y, d.x, 0)) * 0.025 * w, (0.032, 0.032, 0.032), lin('#e6dcc4'), 8, 6)
    m.objet('os')
    scories([(2.75, -2.7, 0.24), (-2.8, -2.85, 0.2), (0.05, -2.85, 0.14), (2.85, 0.0, 0.2), (-2.9, 0.2, 0.18), (-1.05, -2.8, 0.1)], 63)
    for x, y, r in ((-2.2, -2.95, 0.24), (2.3, -2.95, 0.22), (2.85, -0.9, 0.24), (-2.95, -1.05, 0.2)):
        agave(x, y, r, int(abs(x) * 50), FOUGERE)


def l_volcan():
    """Grand volcan en éruption : cratère, coulées, panache, et village à ses pieds."""
    chemin([(-1.35, -2.35), (-1.62, -2.75), (-1.65, -3.3)], larg=0.42, seed=511); chemin([(1.4, -2.4), (1.62, -2.75), (1.65, -3.3)], larg=0.42, seed=512)
    cx, cy, r0, Hm = 0.15, 0.55, 0.58, 3.0
    COUL = [([(-0.12, 0.05), (-0.22, -0.45), (-0.08, -0.95), (-0.32, -1.45), (-0.2, -2.05), (-0.05, -2.5)], lambda v: 0.1 + 0.15 * v * (1.35 - v)),
            ([(-0.38, 0.35), (-0.95, 0.12), (-1.45, 0.22), (-1.95, -0.1), (-2.45, -0.15), (-2.8, -0.45)], lambda v: 0.09 + 0.13 * v * (1.35 - v)),
            ([(0.7, 0.7), (1.15, 0.62), (1.6, 0.85), (2.1, 0.72), (2.6, 0.95)], lambda v: 0.08 + 0.1 * v * (1.3 - v)),
            ([(0.2, 1.1), (0.05, 1.55), (0.28, 2.0), (0.1, 2.5)], lambda v: 0.08 + 0.1 * v * (1.3 - v))]
    axes = np.array([(p.x, p.y) for pts, _ in COUL for p in courbe3([(*q, 0) for q in pts], 0.06)])
    def haut(x, y):
        dx, dy = x - cx, y - cy
        a, r = math.atan2(dy, dx), math.hypot(dx, dy)
        ca, sa = math.cos(a), math.sin(a)
        R = 2.42 + 0.22 * bruit.noise(Vector((ca * 1.6, sa * 1.6, 2))) + 0.1 * math.sin(3 * a)
        bord = Hm + 0.2 * bruit.noise(Vector((ca * 2, sa * 2, 9))) - 0.16 * max(0, math.cos(a + 1.95)) ** 6
        if r < r0:
            return bord - 0.55 * doux((r0 - r) / 0.3)
        t = (r - r0) / (R - r0)
        if t >= 1:
            return 0.0
        k = (1 - t) ** 1.62 * (1 - 0.12 * math.sin(math.pi * t))
        rav = bruit.noise(Vector((ca * 5.5, sa * 5.5, r * 0.5))) * 0.16 + bruit.noise(Vector((x * 3.6, y * 3.6, 4))) * 0.1 + bruit.noise(Vector((x * 9, y * 9, 1))) * 0.035
        z = bord * k + rav * math.sin(math.pi * min(1, t * 1.05)) ** 0.6 * (1.1 - 0.5 * t)
        d = np.hypot(axes[:, 0] - x, axes[:, 1] - y).min()  # lit creusé des coulées
        return max(0.0, z - 0.1 * doux((0.32 - d) / 0.2) * min(1, z * 2))
    def col(x, y, z):
        r = math.hypot(x - cx, y - cy)
        n1, n2 = bruit.noise(Vector((x * 2.3, y * 2.3, 7))), bruit.noise(Vector((x * 8, y * 8, 2)))
        c = melange_c('#4a4042', '#75665f', 0.5 + 0.9 * n1 + 0.3 * n2)
        c = melange_c(c, lin('#9a4a35'), doux((z - 1.7 + 0.8 * n1) / 0.9) * 0.75)          # scories rouges vers le sommet
        c = melange_c(c, lin('#3a2c2e'), doux((z - 2.6 + 0.3 * n2) / 0.3) * 0.8)
        d = np.hypot(axes[:, 0] - x, axes[:, 1] - y).min()
        v = doux((0.95 - z + 0.55 * n1 + 0.2 * n2) / 0.3) * doux((d - 0.35) / 0.2) * doux((z - 0.02) / 0.08)
        c = melange_c(c, melange_c('#3c6634', '#7ba24a', 0.45 + 0.5 * n1 + 0.6 * n2 + 0.75 * bruit.noise(Vector((x * 26, y * 26, 5)))), v * (0.72 + 0.5 * bruit.noise(Vector((x * 17, y * 17, 8)))))            # pied reverdi
        return melange_c(c, lin('#2c2224'), doux((0.3 - d) / 0.12) * 0.7)
    champ(haut, col, -3.0, 3.1, -2.4, 3.15, 400, 'volcan')
    forme_plane([(cx + math.cos(k / 40 * math.tau) * 0.5, cy + math.sin(k / 40 * math.tau) * 0.5) for k in range(40)], Hm - 0.3, mat_lave('LaveMare', 3.2), 'lac-lave')
    for pts, l in COUL:
        coulee(pts, l, haut, 0.05, 'coulee', 12)
    for x, y, rx in ((-0.05, -2.52, 0.34), (-2.78, -0.46, 0.2)):
        flaque(x, y, rx, rx * 0.62, 0.02, int(rx * 100), 0.14, mat_lave('LaveMare', 3.2))
        rnd = random.Random(int(rx * 100))
        for k in range(12):
            a = math.pi + k / 11 * math.pi; scorie(x + math.cos(a) * rx * 1.15, y + math.sin(a) * rx * 0.75, rnd.uniform(0.05, 0.1), 800 + k + int(rx * 100))
    # gerbe de lave et bombes
    m = Masse(513)
    ro = m.rnd
    zc = Hm - 0.25
    for k in range(30):
        a, r, H = ro.uniform(0, math.tau), ro.uniform(0.25, 0.95), ro.uniform(0.6, 1.15)
        t1 = ro.uniform(0.45, 0.8)
        L = [Vector((cx + math.cos(a) * r * t, cy + math.sin(a) * r * t, zc + 4 * H * t * (1 - t) * 0.95 + 0.1)) for t in [t1 * j / 9 for j in range(10)]]
        c = lin(['#ffcf4a', '#ff9a2c', '#ff6a18'][k % 3])
        m.branche(L, 0.034, 0.008, c, 6); m.coeur(L[-1], (0.035, 0.035, 0.035), c, 8, 6)
    recolorer(m.objet('gerbe'), mat_ardent())
    # panache de cendres
    rnd = random.Random(514)
    B, B2 = [], []
    for k in range(13):
        t = k / 12
        q = (cx + 0.1 + 0.55 * t ** 1.5, cy + 0.12 + 0.3 * t ** 1.4, Hm + 0.5 + 1.35 * t, 0.25 + 0.36 * t)
        B.append(q)
        for j in range(3 if t > 0.2 else 1):
            a = rnd.uniform(0, 6.28); d = q[3] * 0.85
            B.append((q[0] + math.cos(a) * d, q[1] + math.sin(a) * d, q[2] + rnd.uniform(-0.12, 0.12), q[3] * rnd.uniform(0.5, 0.75)))
    nuage(B, '#8f8688', 'panache', 1.0, 15)
    lueur(cx, cy - 0.35, Hm + 0.35, 16); lueur(-0.2, -1.5, 0.95, 5); lueur(-1.8, -0.2, 0.85, 5)
    # village, palmiers et visiteurs au pied
    paillote(-1.95, -1.72, 1.0, -8, 515); paillote(1.35, -1.75, 1.05, 10, 516); paillote(2.35, -1.35, 0.85, 26, 517)
    for i, (x, y, h_, L) in enumerate(((-2.75, -1.25, 1.35, 0.6), (-1.2, -1.72, 1.1, 0.52), (2.75, -0.35, 1.45, 0.62), (1.95, -2.55, 1.2, 0.56), (-2.75, 1.75, 1.3, 0.6), (2.6, 2.3, 1.35, 0.6), (-1.9, 2.75, 1.15, 0.54), (-2.6, -2.75, 1.05, 0.5), (2.95, -2.1, 1.15, 0.52))):
        dattier(x, y, h_, L, 518 + i, False, 0.12, 40 * i)
    for i, (x, y, r) in enumerate(((-2.3, -0.95, 0.24), (-1.35, -1.25, 0.2), (0.95, -1.35, 0.22), (1.75, -0.95, 0.25), (2.5, 0.1, 0.24), (-2.6, 0.75, 0.25), (-2.2, 1.9, 0.24), (1.95, 2.35, 0.24), (0.75, 2.75, 0.2), (-0.9, 2.8, 0.22), (2.9, 1.5, 0.2), (0.75, -2.0, 0.15))):
        buisson(x, y, r, JUNGLE, 530 + i, ['#e8453c', '#f7a03c', '#f283b0'], 0.13, z=max(0, haut(x, y) - 0.04))
    for i, (x, y, r) in enumerate(((-2.95, -2.2, 0.26), (0.75, -2.7, 0.22), (2.7, -2.85, 0.26), (-0.75, -2.9, 0.2), (2.95, 0.65, 0.2), (-2.95, 0.15, 0.2), (1.15, -1.2, 0.2))):
        agave(x, y, r, 545 + i, FOUGERE)
    rnd, k = random.Random(560), 0  # maquis sur les pentes
    while k < 34:
        x, y = rnd.uniform(-2.3, 2.6), rnd.uniform(-1.9, 2.9); z = haut(x, y)
        if 0.08 < z < 0.85 and np.hypot(axes[:, 0] - x, axes[:, 1] - y).min() > 0.42:
            buisson(x, y, rnd.uniform(0.07, 0.13), JUNGLE, 600 + k, ['#e8453c', '#f7a03c'], 0.06, z=z - 0.03); k += 1
    barriere([(-0.95, -2.35), (-0.72, -2.2), (-0.62, -1.95)], 0.24)
    explorateur(-0.98, -2.12, '#f2b52e', '#e8453c', 0.5, 0, -30); explorateur(-1.2, -2.3, '#2f7fc1', '#f4f1ea', 0.46, 0, 10); explorateur(0.75, -2.35, '#8b5cf6', '#e8c15a', 0.48, 0, 30)
    torche(-2.2, -2.45, 0.62, 0, 0.24); torche(1.05, -2.62, 0.62, 0, 0.24)
    pirogue = lambda u, v: Vector((2.45 + 0.5 * (u - 0.5) * 2 * 0.9, -2.35 + math.sin((v - 0.5) * math.pi) * 0.1 * (1 - abs((u - 0.5) * 2) ** 2.4), 0.12 - math.cos((v - 0.5) * math.pi) * 0.1 + 0.08 * abs((u - 0.5) * 2) ** 3))
    nappe(pirogue, 24, 12, lambda u, v: '#c9432f' if min(v, 1 - v) < 0.16 else '#a8743f', nom='pirogue')
    scories([(-2.95, -0.95, 0.18), (0.45, -2.9, 0.12), (2.95, 2.95, 0.2), (-2.9, 2.75, 0.22), (1.4, 2.95, 0.15), (-0.35, 3.0, 0.14)], 64)


CATALOGUE = {
    'geyser': (eclairer(l_geyser), 1, 2.6, True, 'herbe'),
    'orgues-basalte': (eclairer(l_orgues), 1, 2.9, True, 'herbe'),
    'mare-lave': (eclairer(l_mare), 1, 2.6, True, 'herbe'),
    'arbres-braise': (eclairer(l_braise), 1, 2.7, True, 'herbe'),
    'source-chaude': (eclairer(l_onsen), 1, 2.6, True, 'herbe'),
    'forge-volcan': (eclairer(l_forge), 1, 2.8, True, 'herbe'),
    'nid-dragon': (eclairer(l_nid), 1, 2.6, True, 'herbe'),
    'station-volcan': (eclairer(l_station), 1, 2.6, True, 'herbe'),
    'cascade-lave': (eclairer(l_cascade), 1, 2.9, True, 'herbe'),
    'temple-feu': (eclairer(l_temple), 1, 2.8, True, 'herbe'),
    'dragon': (eclairer(l_dragon), 2, 4.6, True, 'herbe'),
    'grand-volcan': (eclairer(l_volcan), 2, 5.6, True, 'herbe'),
}

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
sens = list(SENS)
if '--sens' in argv:
    i = argv.index('--sens')
    sens = argv[i + 1].split(',')
    argv = argv[:i] + argv[i + 2:]
out = os.path.abspath(argv[0] if argv else os.path.join(ICI_L, 'out', 'volcan'))
os.makedirs(out, exist_ok=True)
tout_rendre(argv[1:] or list(CATALOGUE), sens, out)
