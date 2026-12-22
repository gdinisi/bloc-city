"""
Atelier ville — végétation de l'appli : arbres en fleurs, champs, jardins (catégorie « parcs »).

  blender -b -P atelier-ville/vegetation.py -- atelier-ville/out/batiments [id ...] [--sens g|d]
  (nuit : ATELIER_NUIT=1 et atelier-ville/out-nuit/batiments)

Même caméra, même soleil et mêmes sols que batiments.py. Le feuillage n'est plus une forme lisse :
chaque houppier est fait de milliers de petites feuilles / pétales (un seul maillage, couleur par sommet)
dont les normales suivent la boule de feuillage, pour une lumière douce.
"""
import os
ICI_V = os.path.dirname(os.path.abspath(__file__))
_f = os.path.join(ICI_V, 'batiments.py')
__file__ = _f
# tout batiments.py sauf son lancement en ligne de commande
exec(compile(open(_f, encoding='utf8').read().split('\nargv = sys.argv')[0], _f, 'exec'))

_add_ground = add_ground


def add_ground(w, d, sol='herbe'):
    """Sol dont les ombres s'estompent avant le bord de la case : sinon l'ombre d'un grand arbre s'arrête
    net à la limite avec la case voisine. Le sol est plat : sa couleur en plein soleil est une constante × l'herbe."""
    g = _add_ground(w, d, sol)
    m = g.data.materials[0]
    N, L = m.node_tree.nodes, m.node_tree.links
    b = N.get('Principled BSDF')
    b.inputs['Specular IOR Level'].default_value = 0.0
    sortie = next(n for n in N if n.type == 'OUTPUT_MATERIAL')
    # éclairement d'un sol plat en plein soleil (ou sous la lune) : mêmes valeurs que reset()
    if NUIT:
        c = math.cos(math.radians(48)) * 0.55 / math.pi
        plein_soleil = (c * 0.62 + 0.08, c * 0.74 + 0.12, c + 0.25, 1)
    else:
        c = math.cos(math.radians(52)) * 3.4 / math.pi
        plein_soleil = (c + 0.6, c * 0.86 + 0.528, c * 0.68 + 0.468, 1)
    plein = N.new('ShaderNodeMix'); plein.data_type = 'RGBA'; plein.blend_type = 'MULTIPLY'
    plein.inputs['Factor'].default_value = 1
    L.new(b.inputs['Base Color'].links[0].from_socket, plein.inputs[6])
    plein.inputs[7].default_value = plein_soleil
    em = N.new('ShaderNodeEmission'); L.new(plein.outputs[2], em.inputs['Color'])
    # distance au bord de la case : 1 au bord → 0 à 0,75 unité
    geo = N.new('ShaderNodeNewGeometry'); sep = N.new('ShaderNodeSeparateXYZ'); L.new(geo.outputs['Position'], sep.inputs[0])
    ab = []
    for k in (0, 1):
        n = N.new('ShaderNodeMath'); n.operation = 'ABSOLUTE'; L.new(sep.outputs[k], n.inputs[0]); ab.append(n)
    mx = N.new('ShaderNodeMath'); mx.operation = 'MAXIMUM'; L.new(ab[0].outputs[0], mx.inputs[0]); L.new(ab[1].outputs[0], mx.inputs[1])
    r = N.new('ShaderNodeMapRange'); r.interpolation_type = 'SMOOTHSTEP'
    r.inputs['From Min'].default_value = w / 2 - 0.75; r.inputs['From Max'].default_value = w / 2 - 0.03
    L.new(mx.outputs[0], r.inputs['Value'])
    mix = N.new('ShaderNodeMixShader')
    L.new(r.outputs['Result'], mix.inputs[0]); L.new(b.outputs[0], mix.inputs[1]); L.new(em.outputs[0], mix.inputs[2])
    L.new(mix.outputs[0], sortie.inputs['Surface'])
    return g


# ---------- Palettes (du plus sombre au plus clair) ----------
ROSE = ['#d0608c', '#e07ba3', '#ee98b9', '#f5b3cb', '#fbd0de']
MAGNOLIA = ['#b8628a', '#d08bab', '#dfaec2', '#e6c8d2', '#e8d8d8']
OR = ['#c98a10', '#e0a51a', '#f0bd2c', '#f7d04a', '#fbe077']
MAUVE = ['#6a4bb0', '#8161c6', '#9a7cd8', '#b39ae6', '#cdbcf0']
ROUGE = ['#9c2a1c', '#bd3a20', '#d65228', '#e67032', '#f09244']
VERT = ['#2f6b2c', '#3d8034', '#4f963c', '#66ab46', '#82bd55']
VERT_TENDRE = ['#4d8630', '#649c38', '#7db244', '#97c455', '#b1d36c']
VERT_FONCE = ['#1f5233', '#296440', '#35774a', '#458956', '#5a9b63']
SAULE = ['#5c8a38', '#739f42', '#8bb34f', '#a3c561', '#bad57a']
ECORCE = '#6d4a35'


def lin(h):
    return np.array([c ** 2.2 for c in hex_rgb(h)])


def mat_sommets(rough=0.75):
    """Matière qui lit la couleur de chaque sommet ; un peu de lumière passe à travers les feuilles."""
    nom = f'Sommets{rough}'
    m = bpy.data.materials.get(nom)
    if m:
        return m
    m = bpy.data.materials.new(nom)
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    b = N.get('Principled BSDF')
    b.inputs['Roughness'].default_value = rough
    b.inputs['Specular IOR Level'].default_value = 0.2
    a = N.new('ShaderNodeAttribute'); a.attribute_name = 'Col'
    L.new(a.outputs['Color'], b.inputs['Base Color'])
    # feuille vue de dos : on garde la normale de la boule de feuillage (sinon elle paraît noire)
    g = N.new('ShaderNodeNewGeometry')
    k = N.new('ShaderNodeMath'); k.operation = 'MULTIPLY_ADD'; k.inputs[1].default_value = -2; k.inputs[2].default_value = 1
    L.new(g.outputs['Backfacing'], k.inputs[0])
    v = N.new('ShaderNodeVectorMath'); v.operation = 'SCALE'
    L.new(g.outputs['Normal'], v.inputs[0]); L.new(k.outputs[0], v.inputs['Scale'])
    L.new(v.outputs[0], b.inputs['Normal'])
    return m


class Masse:
    """Accumule feuilles, pétales, tiges et branches dans un seul maillage coloré par sommet."""

    def __init__(self, seed=1):
        self.v, self.f, self.c, self.n = [], [], [], []
        self.rnd = random.Random(seed)

    def poly(self, pts, coul, nrm):
        """Facette ; `nrm` = une normale d'ombrage (ou une par sommet)."""
        ns = nrm if isinstance(nrm, list) else [nrm] * len(pts)
        g = (pts[1] - pts[0]).cross(pts[2] - pts[0])
        if g.dot(ns[0]) < 0:
            pts, ns = pts[::-1], ns[::-1]
        i = len(self.v)
        self.v += pts
        self.n += ns
        self.c += [coul] * len(pts)
        self.f.append(tuple(range(i, i + len(pts))))

    def teinte(self, pal, t):
        """Couleur de la palette à la hauteur t (0 sombre … 1 clair), légèrement variée."""
        t = max(0.0, min(0.999, t)) * (len(pal) - 1)
        i = int(t)
        a, b = lin(pal[i]), lin(pal[min(i + 1, len(pal) - 1)])
        return (a + (b - a) * (t - i)) * self.rnd.uniform(0.9, 1.08)

    def feuille(self, p, d, taille, coul, nrm=None, cotes=4, etire=1.0):
        """Feuille (losange) ou fleur (polygone rond) plaquée face à d."""
        d = d.normalized()
        ref = Vector((0, 0, 1)) if abs(d.z) < 0.9 else Vector((1, 0, 0))
        u = d.cross(ref).normalized()
        w = d.cross(u)
        a0 = self.rnd.uniform(0, math.tau)
        u, w = u * math.cos(a0) + w * math.sin(a0), w * math.cos(a0) - u * math.sin(a0)
        pts = [p + (u * math.cos(k / cotes * math.tau) * etire + w * math.sin(k / cotes * math.tau)) * taille for k in range(cotes)]
        self.poly(pts, coul, nrm or d)

    def alea(self):
        while True:
            v = Vector([self.rnd.uniform(-1, 1) for _ in range(3)])
            if 0.05 < v.length < 1:
                return v.normalized()

    def boule(self, c, r, pal, n, taille=0.045, centre=None, cotes=4, fleurs=None, part=0.0, etire=1.5):
        """Boule de feuillage : cœur sombre + n feuilles en surface. `fleurs` : palette mêlée (part = proportion)."""
        c, r = Vector(c), Vector(r if hasattr(r, '__len__') else (r, r, r))
        centre = Vector(centre) if centre is not None else c
        self.coeur(c, r * 0.86, lin(pal[0]) * 0.8)
        for _ in range(n):
            d = self.alea()
            if d.z < -0.75:
                continue
            k = self.rnd.uniform(0.84, 1.06)
            p = c + Vector((d.x * r.x, d.y * r.y, d.z * r.z)) * k
            nrm = (d * 0.65 + (p - centre).normalized() * 0.55 + self.alea() * 0.18).normalized()
            t = 0.42 + 0.38 * nrm.z + self.rnd.uniform(-0.25, 0.25) + (k - 0.95)
            fl = fleurs and self.rnd.random() < part
            self.feuille(p + (d * 0.012 if fl else d * 0), (d + self.alea() * 0.55), taille * self.rnd.uniform(0.7, 1.25),
                         self.teinte(fleurs if fl else pal, t + (0.1 if fl else 0)), nrm, 5 if fl else cotes, 1.0 if fl or cotes > 4 else etire)

    def coeur(self, c, r, coul, n=10, m=6):
        def pt(i, j):
            a, b = i / n * math.tau, (j / m - 0.5) * math.pi
            d = Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b)))
            return Vector((c[0] + d.x * r[0], c[1] + d.y * r[1], c[2] + d.z * r[2])), d
        for j in range(m):
            for i in range(n):
                q = [pt(i, j), pt(i + 1, j), pt(i + 1, j + 1), pt(i, j + 1)]
                if j == 0:
                    q = q[1:]
                elif j == m - 1:
                    q = q[:3]
                self.poly([x[0] for x in q], coul, [x[1] for x in q])

    def bouton(self, p, r, coul, rz=1.0):
        """Petit volume (octaèdre) : cœur de fleur, bouton de tulipe, galet."""
        X, Y, Z = Vector((r, 0, 0)), Vector((0, r, 0)), Vector((0, 0, r * rz))
        for sz in (1, -1):
            for a, b in ((X, Y), (Y, -X), (-X, -Y), (-Y, X)):
                n = (a.normalized() + b.normalized() + Vector((0, 0, sz * 0.8))).normalized()
                self.poly([p + a, p + b, p + Z * sz], coul, n)

    def branche(self, pts, r0, r1, coul, n=8):
        """Tube effilé le long d'une ligne brisée."""
        pts = [Vector(p) for p in pts]
        an = []
        for i, p in enumerate(pts):
            d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized()
            ref = Vector((1, 0, 0)) if abs(d.x) < 0.8 else Vector((0, 1, 0))
            u = d.cross(ref).normalized()
            w = d.cross(u)
            r = r0 + (r1 - r0) * i / (len(pts) - 1)
            an.append([(p + (u * math.cos(k / n * math.tau) + w * math.sin(k / n * math.tau)) * r,
                        u * math.cos(k / n * math.tau) + w * math.sin(k / n * math.tau)) for k in range(n)])
        for a, b in zip(an, an[1:]):
            for k in range(n):
                q = [a[k], a[(k + 1) % n], b[(k + 1) % n], b[k]]
                self.poly([x[0] for x in q], coul * (0.92 + 0.16 * (k % 3) / 2), [x[1] for x in q])

    def grappe(self, p, long, r, pal, n=40, taille=0.026):
        """Grappe de fleurs qui pend (glycine, cytise) : large en haut, pointue en bas."""
        for _ in range(n):
            t = self.rnd.random() ** 1.3
            d = self.alea(); d.z *= 0.3
            q = p + Vector((0, 0, -t * long)) + d * r * (1 - t) ** 0.7
            self.feuille(q, d + self.alea() * 0.4, taille * self.rnd.uniform(0.8, 1.2), self.teinte(pal, 0.95 - 0.75 * t + self.rnd.uniform(-0.15, 0.1)), (d + Vector((0, 0, 0.35))).normalized(), 5)

    def tige(self, p, h, coul, larg=0.006, pen=0.03):
        """Tige fine ; renvoie son sommet."""
        a = self.rnd.uniform(0, math.tau)
        s = p + Vector((math.cos(a) * pen, math.sin(a) * pen, h))
        for u in (Vector((larg, larg, 0)), Vector((larg, -larg, 0))):
            self.poly([p - u, p + u, s], coul, Vector((0.3, -0.3, 0.9)).normalized())
        return s

    def objet(self, nom='feuillage'):
        me = bpy.data.meshes.new(nom)
        me.from_pydata([tuple(p) for p in self.v], [], self.f)
        ca = me.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT')
        ca.data.foreach_set('color', np.concatenate([np.clip(np.array(self.c), 0, 1), np.ones((len(self.c), 1))], 1).astype('f').ravel())
        for p in me.polygons:
            p.use_smooth = True
        me.normals_split_custom_set_from_vertices([tuple(n.normalized()) for n in self.n])
        me.materials.append(mat_sommets())
        o = bpy.data.objects.new(nom, me)
        bpy.context.scene.collection.objects.link(o)
        return o


# ---------- Plantes ----------
def arbre(x, y, h, r, pal, seed=1, z=0.0, n_boules=9, densite=520, taille=0.045, tronc=None, ecorce=ECORCE, fleurs=None, part=0.0,
          cotes=4, aplati=0.72, fourche=0.36, pen=0.12):
    """Arbre à houppier en nuages : tronc courbe, branches vers chaque boule de feuillage."""
    m = Masse(seed)
    rnd = m.rnd
    tr = tronc or h * 0.05
    ec = lin(ecorce)
    a0 = rnd.uniform(0, math.tau)
    pied = Vector((x, y, z))
    f = pied + Vector((math.cos(a0) * pen * h, math.sin(a0) * pen * h, h * fourche))
    milieu = pied.lerp(f, 0.5) - Vector((math.cos(a0), math.sin(a0), 0)) * pen * h * 0.35
    m.branche([pied - Vector((0, 0, 0.02)), pied + Vector((0, 0, h * 0.04)), milieu, f], tr * 1.35, tr * 0.8, ec)
    for k in range(5):  # racines
        a = k / 5 * math.tau + a0
        m.branche([pied + Vector((math.cos(a) * tr * 2.6, math.sin(a) * tr * 2.6, -0.01)), pied + Vector((math.cos(a) * tr, math.sin(a) * tr, h * 0.035)), pied + Vector((0, 0, h * 0.1))], tr * 0.25, tr * 0.6, ec, 6)
    centre = Vector((x + math.cos(a0) * pen * h * 0.6, y + math.sin(a0) * pen * h * 0.6, z + h * 0.66))
    boules = [(centre + Vector((0, 0, r * 0.42)), r * 0.62)]
    n1 = (n_boules - 1) * 2 // 3
    for k in range(n1):
        a = k / n1 * math.tau + a0 + rnd.uniform(-0.2, 0.2)
        d = r * rnd.uniform(0.6, 0.76)
        boules.append((centre + Vector((math.cos(a) * d, math.sin(a) * d, -r * rnd.uniform(0.02, 0.24))), r * rnd.uniform(0.4, 0.52)))
    n2 = n_boules - 1 - n1
    for k in range(n2):
        a = k / max(1, n2) * math.tau + a0 + 0.6
        boules.append((centre + Vector((math.cos(a) * r * 0.42, math.sin(a) * r * 0.42, r * rnd.uniform(0.2, 0.34))), r * rnd.uniform(0.42, 0.54)))
    for c, br in boules:
        m.branche([f, f.lerp(c, 0.5) - Vector((0, 0, br * 0.2)), c], tr * 0.55, tr * 0.18, ec, 6)
        m.boule(c, (br, br, br * aplati), pal, int(densite * (br / 0.4) ** 2 * (0.045 / taille) ** 2 * 1.5), taille, centre - Vector((0, 0, r * 0.3)), cotes, fleurs, part)
    return m.objet('arbre')


def petales(x, y, rx, ry, n, pal, seed=1, taille=0.02, z=0.018):
    """Pétales tombés au sol, plus serrés vers le centre."""
    m = Masse(seed)
    for _ in range(n):
        a, k = m.rnd.uniform(0, math.tau), m.rnd.random() ** 0.62
        px, py = x + math.cos(a) * k * rx, y + math.sin(a) * k * ry
        if max(abs(px), abs(py)) > LIMITE:
            continue
        m.feuille(Vector((px, py, z + m.rnd.uniform(0, 0.006))), Vector((0, 0, 1)) + m.alea() * 0.25, taille * m.rnd.uniform(0.6, 1.2), m.teinte(pal, m.rnd.uniform(0.3, 1)), Vector((0, 0, 1)), 5)
    o = m.objet('petales')
    return o


LIMITE = 1.47


def buisson(x, y, r, pal=VERT, seed=1, fleurs=None, part=0.25, h=0.8, z=0.0, taille=0.032):
    m = Masse(seed)
    for k in range(4):
        a = k / 4 * math.tau + seed
        d = 0 if k == 0 else r * 0.45
        br = r * (0.75 if k == 0 else 0.58)
        m.boule((x + math.cos(a) * d, y + math.sin(a) * d, z + br * h * 0.62), (br, br, br * h), pal, int(900 * (br / 0.3) ** 2), taille, (x, y, z), fleurs=fleurs, part=part)
    return m.objet('buisson')


def pre(x0, y0, x1, y1, n, especes, seed=1, h=(0.1, 0.2), exclure=None, herbe=True):
    """Prairie : tiges et fleurs. `especes` = [(forme, couleurs, poids)] ; `exclure(x, y)` = zones laissées libres."""
    m = Masse(seed)
    rnd = m.rnd
    formes = [e for e in especes for _ in range(e[2])]
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        if exclure and exclure(x, y):
            continue
        p = Vector((x, y, 0))
        if herbe:
            for _ in range(3):
                m.tige(p + Vector((rnd.uniform(-0.04, 0.04), rnd.uniform(-0.04, 0.04), 0)), rnd.uniform(0.05, 0.13), m.teinte(VERT_TENDRE, rnd.random()), 0.007, 0.04)
        forme, coul, _ = rnd.choice(formes)
        fleur(m, p, rnd.uniform(*h), forme, coul)
    return m.objet('pre')


def fleur(m, p, h, forme, coul):
    rnd = m.rnd
    s = m.tige(p, h, m.teinte(VERT, rnd.uniform(0.3, 0.8)), 0.005)
    c = lin(rnd.choice(coul)) * rnd.uniform(0.88, 1.08)
    if forme == 'coquelicot':
        for k in range(4):
            a = k / 4 * math.tau + rnd.random()
            d = Vector((math.cos(a), math.sin(a), 0))
            m.feuille(s + d * 0.017, Vector((0, 0, 1)) - d * 0.5, 0.026, c, (Vector((0, 0, 1)) + d * 0.3).normalized(), 6)
        m.bouton(s + Vector((0, 0, 0.008)), 0.009, lin('#2a2030'))
    elif forme == 'marguerite':
        for k in range(7):
            a = k / 7 * math.tau
            d = Vector((math.cos(a), math.sin(a), 0))
            m.feuille(s + d * 0.016, Vector((0, 0, 1)) + d * 0.2, 0.011, c, Vector((0, 0, 1)), 5)
        m.bouton(s + Vector((0, 0, 0.004)), 0.009, lin('#f2b21c'))
    elif forme == 'epi':
        for k in range(9):
            t = k / 9
            d = m.alea(); d.z = 0
            m.feuille(s + d * 0.011 * (1.15 - t) + Vector((0, 0, t * 0.085 - 0.02)), d + Vector((0, 0, 0.3)), 0.014 * (1.2 - 0.6 * t), c * (0.82 + 0.35 * t), (d + Vector((0, 0, 0.7))).normalized(), 5)
    elif forme == 'tulipe':
        for k in range(5):
            a = k / 5 * math.tau
            d = Vector((math.cos(a), math.sin(a), 0))
            t = Vector((-d.y, d.x, 0)) * 0.021
            b = s - Vector((0, 0, 0.012))
            m.poly([b, b + d * 0.026 + t + Vector((0, 0, 0.028)), s + d * 0.017 + Vector((0, 0, 0.056)), b + d * 0.026 - t + Vector((0, 0, 0.028))], c * (0.86 + 0.07 * k), (d + Vector((0, 0, 0.35))).normalized())
        for k in (0, 1):  # feuilles longues à la base
            a = rnd.uniform(0, math.tau)
            d = Vector((math.cos(a), math.sin(a), 0))
            t = Vector((-d.y, d.x, 0)) * 0.012
            m.poly([p, p + d * 0.03 + t + Vector((0, 0, h * 0.35)), p + d * 0.055 + Vector((0, 0, h * 0.75)), p + d * 0.03 - t + Vector((0, 0, h * 0.35))], m.teinte(VERT, 0.6), Vector((0.2, -0.2, 0.95)).normalized())


def nenuphars(pts, seed=1, z=0.02):
    m = Masse(seed)
    for i, (x, y) in enumerate(pts):
        r = m.rnd.uniform(0.045, 0.085)
        a0 = m.rnd.uniform(0, math.tau)
        c = Vector((x, y, z + i * 0.0004))
        m.poly([c] + [c + Vector((math.cos(a0 + k / 12 * 5.7) * r, math.sin(a0 + k / 12 * 5.7) * r, 0)) for k in range(13)], m.teinte(VERT, m.rnd.uniform(0.4, 0.9)), Vector((0, 0, 1)))
        if i % 3 == 0:
            for cer, nb, inc in ((0.026, 7, 0.5), (0.014, 5, 1.1)):
                for k in range(nb):
                    a = k / nb * math.tau
                    d = Vector((math.cos(a), math.sin(a), 0))
                    m.feuille(c + d * cer + Vector((0, 0, 0.012 + inc * 0.01)), d * -inc + Vector((0, 0, 1)), 0.016, m.teinte(ROSE, 0.75), Vector((0, 0, 1)), 5)
            m.bouton(c + Vector((0, 0, 0.026)), 0.008, lin('#f7c93a'))
    return m.objet('nenuphars')


def mare(x, y, rx, ry, seed=1, galets=26):
    """Petite mare organique bordée de galets."""
    c = contour_organique(x, y, rx, ry, seed=seed, ampl=0.1)
    o = [forme_plane([(x + (a - x) * 1.1, y + (b - y) * 1.1) for a, b in c], 0.006, mat('#8f8468', 0.95), 'rive'), forme_plane(c, 0.013, mat_eau(), 'mare')]
    rnd = random.Random(seed)
    for k in range(galets):
        a, b = c[int(k / galets * len(c))]
        s = rnd.uniform(0.04, 0.085)
        o.append(rocher((x + (a - x) * 1.05, y + (b - y) * 1.05, -0.01), (s * 1.2, s, s * 0.7), rnd.choice(['#a39e93', '#b7b0a2', '#8f8a80']), seed=seed * 50 + k, sub=1))
    return o


def banc(x, y, rz=0):
    """Banc en lattes, pieds en fonte."""
    o = []
    a = math.radians(rz)
    def P(u, v, z): return (x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a), z)
    bois, fer = mat('#a8693c', 0.75), mat('#3a3f45', 0.5, 0.4)
    for v in (-0.06, 0.0, 0.06):
        o.append(pave((0.5, 0.045, 0.02), P(0, v, 0.15), bois, rz))
    for z in (0.23, 0.29):
        o.append(pave((0.5, 0.018, 0.045), P(0, 0.1, z), bois, rz))
    for u in (-0.2, 0.2):
        o.append(pave((0.025, 0.17, 0.02), P(u, 0.0, 0.13), fer, rz))
        for v in (-0.06, 0.08):
            o.append(pave((0.025, 0.02, 0.14 if v < 0 else 0.32), P(u, v, 0.07 if v < 0 else 0.16), fer, rz))
    return o


def nomme(o, nom):
    """« lantern… » : devient une source de lumière la nuit ; « vitre… » : fenêtre allumée."""
    o.name = nom
    if NUIT and nom.startswith('vitre'):
        o.data.materials.clear()
        o.data.materials.append(_mat_lumiere('Fenetre', 5.0))
    return o


def suspension(x, y, z):
    """Petite lanterne suspendue (chapeau et cage en métal)."""
    fer = mat('#3a3f45', 0.5, 0.4)
    nomme(cyl(0.04, 0.1, (x, y, z), mat('#ffdf9a', 0.6, 0, 1.2), n=8, lisse=False), 'lantern-suspendue')
    cyl(0.058, 0.045, (x, y, z + 0.1), fer, n=8, r2=0.012, lisse=False)
    cyl(0.048, 0.014, (x, y, z - 0.012), fer, n=8, lisse=False)


def lanterne_pierre(x, y, s=1.0):
    """Lanterne de jardin japonais."""
    p, l = mat('#a9a69c', 0.95), mat('#ffdf9a', 0.6, 0, 1.5)
    return [cyl(0.09 * s, 0.05 * s, (x, y, 0), p, n=6, lisse=False), cyl(0.04 * s, 0.2 * s, (x, y, 0.05 * s), p, n=8),
            cyl(0.09 * s, 0.035 * s, (x, y, 0.25 * s), p, n=6, lisse=False), nomme(cyl(0.05 * s, 0.09 * s, (x, y, 0.285 * s), l, n=6, lisse=False), 'lantern-pierre'),
            cyl(0.14 * s, 0.075 * s, (x, y, 0.375 * s), p, n=6, r2=0.03 * s, lisse=False), sphere(0.025 * s, (x, y, 0.465 * s), p, n=8)]


def rocaille(pts, seed=1):
    rnd = random.Random(seed)
    return [rocher((x, y, 0), (s, s * rnd.uniform(0.7, 0.95), s * rnd.uniform(0.55, 0.8)), rnd.choice(['#a39e93', '#b3aca0']), seed=seed * 20 + i) for i, (x, y, s) in enumerate(pts)]


# ---------- Propositions : arbres ----------
def v_cerisier():
    arbre(0.05, 0.25, 2.1, 0.92, ROSE, seed=3, n_boules=11, ecorce='#5a3d35', taille=0.04, cotes=5, pen=0.1)
    petales(0.0, 0.05, 1.45, 1.35, 900, ROSE, 4)
    chemin([(0.45, -0.72), (0.1, -0.95), (0.05, -1.25), (0.15, -1.5)], larg=0.28, seed=5)
    banc(0.62, -0.5, 12)
    deco('lantern', 1.12, -0.42, s=0.9)
    buisson(-1.05, 0.95, 0.24, VERT, 6, ROSE, 0.3)
    buisson(1.1, 0.9, 0.2, VERT, 7, ['#e8e0e0', '#ffffff'], 0.3)
    rocaille([(-1.0, -0.75, 0.15), (-0.82, -0.9, 0.09)], 3)


def v_magnolia():
    arbre(0.0, 0.25, 1.95, 0.85, MAGNOLIA, seed=12, n_boules=10, densite=520, taille=0.05, ecorce='#7d6a5c', cotes=6, pen=0.06, fourche=0.3, fleurs=VERT_TENDRE, part=0.1)
    petales(0, 0.1, 1.2, 1.1, 300, MAGNOLIA, 13, 0.028)
    # muret rond de pierre et couvre-sol fleuri au pied
    pr = mat_pierre('Muret', '#cfc3ab', '#9a8d75', (0.16, 0.07))
    for k in range(22):
        a = k / 22 * math.tau
        pave((0.175, 0.09, 0.13), (math.cos(a) * 0.6, 0.25 + math.sin(a) * 0.6, 0.065), pr, math.degrees(a) + 90)
    pre(-0.5, -0.25, 0.5, 0.75, 150, [('epi', ['#7a62c8', '#5f7fd8'], 2), ('marguerite', ['#ffffff'], 1)], 14, (0.1, 0.17), lambda x, y: math.hypot(x, y - 0.25) > 0.52 or math.hypot(x, y - 0.25) < 0.14)
    chemin([(0.0, -0.45), (-0.25, -0.85), (-0.1, -1.2), (-0.15, -1.5)], larg=0.28, seed=15)
    buisson(1.05, -0.7, 0.24, VERT_FONCE, 16, MAGNOLIA, 0.22)
    buisson(-1.1, 1.0, 0.22, VERT_FONCE, 17, MAGNOLIA, 0.22)


def v_cytise():
    """Pluie d'or : grappes jaunes pendantes."""
    arbre(0.05, 0.25, 1.95, 0.78, VERT_TENDRE, seed=22, n_boules=9, densite=420, fleurs=OR, part=0.62, pen=0.07, fourche=0.42)
    m = Masse(23)
    for k in range(230):
        a = m.rnd.uniform(0, math.tau)
        t = m.rnd.random() ** 0.8  # du haut du houppier (0) à son bord (1)
        d = 0.35 + 0.62 * t
        m.grappe(Vector((0.1 + math.cos(a) * d, 0.27 + math.sin(a) * d, 1.72 - 0.55 * t * t + m.rnd.uniform(-0.05, 0.05))), m.rnd.uniform(0.3, 0.52), 0.055, OR, 34, 0.024)
    m.objet('grappes')
    petales(0.05, 0.2, 1.15, 1.05, 500, OR, 24, 0.016)
    pre(-1.4, -1.35, 1.4, -0.55, 130, [('marguerite', ['#ffffff'], 2), ('epi', ['#6d7fe0'], 1)], 25, (0.08, 0.15), lambda x, y: abs(x - 0.05) < 0.3, herbe=False)
    chemin([(0.0, -0.4), (0.1, -0.9), (0.05, -1.5)], larg=0.3, seed=26)
    rocaille([(1.0, -0.2, 0.16), (1.18, -0.35, 0.1), (-1.15, 0.5, 0.12)], 27)


def v_erable():
    arbre(0.0, 0.3, 1.75, 0.9, ROUGE, seed=31, n_boules=11, taille=0.042, aplati=0.55, ecorce='#5b4034', pen=0.14, fourche=0.36)
    petales(0.0, 0.05, 1.4, 1.3, 700, ROUGE, 32, 0.022)
    lanterne_pierre(0.85, -0.6, 1.25)
    for i, (x, y) in enumerate(((0.0, -1.38), (-0.12, -1.1), (0.06, -0.84), (-0.06, -0.58), (-0.3, -0.38))):  # pas japonais
        cyl(0.115, 0.03, (x, y, 0), mat('#b5ae9f', 0.95), n=7, lisse=False)
    rocaille([(-0.9, -0.55, 0.22), (-1.12, -0.72, 0.12), (-0.72, -0.75, 0.1), (1.12, 0.6, 0.15)], 33)
    buisson(-1.05, 0.75, 0.24, VERT_FONCE, 34)
    buisson(1.1, 1.05, 0.2, VERT_FONCE, 35)


def v_saule():
    """Saule pleureur au bord d'une mare aux nénuphars."""
    arbre(0.1, 0.55, 1.95, 0.68, SAULE, seed=41, n_boules=8, densite=420, pen=0.05, fourche=0.45, ecorce='#6b5a42')
    m = Masse(42)
    for k in range(210):
        a = m.rnd.uniform(0, math.tau)
        d = m.rnd.uniform(0.35, 0.8)
        p = Vector((0.12 + math.cos(a) * d, 0.57 + math.sin(a) * d, 1.55 - 0.45 * d + m.rnd.uniform(-0.08, 0.05)))
        L = p.z - m.rnd.uniform(0.12, 0.65)
        nr = Vector((math.cos(a), math.sin(a), 0.35)).normalized()
        nb = int(L / 0.028)
        for i in range(nb):
            t = i / nb
            q = p + Vector((math.cos(a) * 0.2 * math.sin(t * 1.5), math.sin(a) * 0.2 * math.sin(t * 1.5), -t * L)) + m.alea() * 0.014
            if max(abs(q.x), abs(q.y)) > LIMITE:
                continue
            m.feuille(q, nr + m.alea() * 0.5, 0.02, m.teinte(SAULE, 0.85 - 0.55 * t + m.rnd.uniform(-0.2, 0.2)), nr, 4, 1.7)
    m.objet('lianes')
    mare(-0.15, -0.72, 1.0, 0.52, seed=43)
    nenuphars([(-0.7, -0.75), (-0.55, -0.62), (-0.62, -0.92), (0.2, -0.95), (0.33, -0.85), (0.25, -0.75), (-0.2, -0.45), (0.45, -0.62)], 44)
    m = Masse(45)
    for k in range(46):  # roseaux
        x, y = m.rnd.choice([(-1.12, -0.5), (0.86, -0.95)])
        s = m.tige(Vector((x + m.rnd.uniform(-0.13, 0.13), y + m.rnd.uniform(-0.13, 0.13), 0)), m.rnd.uniform(0.2, 0.38), m.teinte(VERT, 0.6), 0.008, 0.05)
        if k % 4 == 0:
            m.branche([s - Vector((0, 0, 0.05)), s + Vector((0, 0, 0.03))], 0.012, 0.012, lin('#6b4426'), 6)
    m.objet('roseaux')


# ---------- Propositions : champs et jardins ----------
def v_glycine():
    """Pergola couverte de glycine."""
    bois = mat('#8a5f40', 0.85)
    dalle(1.7, 1.25, mat_paves(), 0.012, 0.03, 0, 0.25)
    X, Y = (-0.8, 0.0, 0.8), (-0.27, 0.77)
    for x in X:
        for y in Y:
            pave((0.085, 0.085, 1.2), (x, y, 0.6), bois)
            pave((0.13, 0.13, 0.06), (x, y, 0.03), mat('#b5ae9f', 0.95))
    for y in Y:
        pave((1.95, 0.07, 0.09), (0, y, 1.22), bois)
    for k in range(9):
        pave((0.05, 1.4, 0.06), (-0.88 + k * 0.22, 0.25, 1.29), bois)
    m = Masse(51)
    ec = lin('#6b5140')
    for x, y in ((-0.8, 0.77), (0.8, 0.77), (0.8, -0.27)):  # troncs qui s'enroulent aux poteaux
        m.branche([(x + math.cos(t * 1.1) * 0.065, y + math.sin(t * 1.1) * 0.065, t * 0.1) for t in range(13)], 0.035, 0.018, ec, 6)
    for i in range(9):
        for j in range(6):
            x, y = -0.94 + i * 0.235 + m.rnd.uniform(-0.07, 0.07), -0.4 + j * 0.26 + m.rnd.uniform(-0.07, 0.07)
            if m.rnd.random() < 0.08:
                continue
            r = m.rnd.uniform(0.17, 0.24)
            m.boule((x, y, 1.35 + m.rnd.uniform(0, 0.05)), (r, r, 0.08), VERT_TENDRE, 170, 0.03, (0, 0.25, 0.3), fleurs=MAUVE, part=0.5)
    for k in range(135):
        bord = m.rnd.random() < 0.6
        x, y = m.rnd.uniform(-1.02, 1.02), m.rnd.uniform(-0.48, 0.98)
        if bord:
            if m.rnd.random() < 0.55:
                y = m.rnd.choice([-0.46, 0.96])
            else:
                x = m.rnd.choice([-1.02, 1.02])
        m.grappe(Vector((x, y, 1.33)), m.rnd.uniform(0.25, 0.45), 0.06, MAUVE, 36, 0.024)
    m.objet('glycine')
    banc(0.0, 0.5, 0)
    suspension(-0.42, -0.36, 0.74)
    cyl(0.005, 0.34, (-0.42, -0.36, 0.88), mat('#3a3f45', 0.5, 0.4), n=5)
    petales(0, 0.1, 1.3, 1.0, 420, MAUVE, 52, 0.016, 0.022)
    chemin([(0.0, -0.36), (-0.15, -0.8), (0.05, -1.15), (0.0, -1.5)], larg=0.34, seed=53)
    for i, (x, y) in enumerate(((-1.1, -0.95), (1.1, -0.95))):
        buisson(x, y, 0.24, VERT, 54 + i, MAUVE, 0.3)


def v_lavande():
    """Rangs de lavande et petite cabane de pierre (borie)."""
    m = Masse(61)
    for i in range(8):
        x = -1.26 + i * 0.36
        for k in range(23):
            y = -1.36 + k * 0.122
            if x > 0.35 and y > 0.35:
                continue
            m.coeur((x, y, 0.03), (0.075, 0.075, 0.05), lin('#6f8f5a') * 0.8, 8, 4)
            for _ in range(46):
                a, d = m.rnd.uniform(0, math.tau), 0.13 * m.rnd.random() ** 0.5
                p = Vector((x + math.cos(a) * d * 0.7, y + math.sin(a) * d * 0.7, 0.05))
                h = m.rnd.uniform(0.1, 0.15) * (1 - d * 3.2)
                s = p + Vector((math.cos(a) * d * 0.7, math.sin(a) * d * 0.7, h))
                u = Vector((0.004, 0.004, 0))
                m.poly([p - u, p + u, s], lin('#86a566'), Vector((0, 0, 1)))
                for j in range(4):
                    e = m.alea(); e.z = 0.2
                    m.feuille(s + Vector((0, 0, j * 0.017)) + e * 0.006, e, 0.0155 - j * 0.0018, m.teinte(MAUVE, 0.3 + j * 0.15 + m.rnd.uniform(-0.1, 0.15)), (Vector((math.cos(a) * 0.5, math.sin(a) * 0.5, 0.8)) + e * 0.3).normalized(), 5)
    m.objet('lavande')
    # borie : assises de pierre sèche en encorbellement
    rnd = random.Random(62)
    cx, cy = 0.88, 0.88
    for j in range(13):
        z = j * 0.062
        r = 0.4 * (1 - (j / 13.5) ** 2.6) + 0.03
        nb = max(4, int(r * 2 * math.pi / 0.13))
        for k in range(nb):
            a = (k + (j % 2) * 0.5) / nb * math.tau
            px, py = math.cos(a), math.sin(a)
            if j < 7 and py < -0.2 and abs(px * r) < 0.105:
                continue  # porte
            pave((0.125, 0.12, 0.057), (cx + px * r, cy + py * r, z + 0.03), mat(rnd.choice(['#d3c5a6', '#c4b594', '#dccfb4', '#b9aa8b']), 0.95), math.degrees(a) + 90 + rnd.uniform(-5, 5))
    pave((0.28, 0.12, 0.06), (cx, cy - 0.37, 0.46), mat('#b9aa8b', 0.95))
    cyl(0.33, 0.6, (cx, cy, 0.0), mat('#4a4036', 1), n=14)
    arbre(0.42, 1.2, 0.95, 0.26, ['#6f8a5c', '#87a070', '#9fb485', '#b3c499', '#c5d3ad'], 63, n_boules=6, taille=0.026, ecorce='#7d6b57')


def v_coquelicots():
    """Prairie sauvage : coquelicots, marguerites, bleuets, et un vieux portillon."""
    ch = [(-0.55, 1.5), (-0.3, 0.9), (0.1, 0.35), (-0.1, -0.35), (0.25, -0.95), (0.15, -1.5)]
    C = courbe(ch)
    pre(-1.43, -1.43, 1.43, 1.43, 1500, [('coquelicot', ['#dc2f22', '#e8432c', '#c9241d'], 6), ('marguerite', ['#f4f1ea'], 3), ('epi', ['#4a66d6', '#6a58c8'], 2), ('marguerite', ['#f3c533'], 1)], 71, (0.1, 0.22),
        lambda x, y: min((Vector((x, y)) - p).length for p in C[::5]) < 0.2 or (abs(y - 0.62) < 0.07) or math.hypot(x - 0.95, y - 1.0) < 0.12)
    chemin(ch, larg=0.26, seed=72)
    bois = mat('#9a7452', 0.9)
    for x in (-1.4, -0.95, -0.5, 0.35, 0.8, 1.25):  # clôture en rondins
        cyl(0.028, 0.32, (x, 0.62, 0), bois, n=7)
    for a, b in ((-1.45, -0.5), (0.35, 1.45)):
        for z in (0.13, 0.25):
            cyl(0.018, b - a, ((a + b) / 2, 0.62, z), bois, n=6, rot=(0, math.radians(90), 0))
    arbre(0.95, 1.0, 1.25, 0.42, VERT, 73, n_boules=8, taille=0.04)
    rocaille([(-1.1, -0.9, 0.13)], 74)


def rosier_arche(m, cx, cy, larg, haut, pal, axe='x'):
    pts = []
    for k in range(25):
        t = k / 24
        if t < 0.3:
            p = (-larg / 2, haut * 0.68 * t / 0.3)
        elif t > 0.7:
            p = (larg / 2, haut * 0.68 * (1 - t) / 0.3)
        else:
            a = math.pi * (1 - (t - 0.3) / 0.4)
            p = (math.cos(a) * larg / 2, haut * 0.68 + math.sin(a) * haut * 0.32)
        pts.append(p)
    for off in (-0.09, 0.09):
        P = [Vector((cx + u, cy + off, z)) for u, z in pts]
        m.branche(P, 0.014, 0.014, lin('#f2efe8'), 6)
    for u, z in pts[1:-1]:
        m.branche([(cx + u, cy - 0.09, z), (cx + u, cy + 0.09, z)], 0.007, 0.007, lin('#f2efe8'), 5)
        m.boule((cx + u + m.rnd.uniform(-0.03, 0.03), cy + m.rnd.uniform(-0.04, 0.04), z + 0.02), (0.085, 0.13, 0.085), VERT, 110, 0.026, (cx, cy, haut * 0.5))
        for _ in range(4):
            d = m.alea()
            rose(m, Vector((cx + u, cy, z + 0.02)) + Vector((d.x * 0.09, d.y * 0.14, abs(d.z) * 0.09)), d + Vector((0, 0, 0.4)), 0.036, pal)


def rose(m, p, d, r, pal):
    """Rose : trois couronnes de pétales, plus sombres au cœur."""
    d = d.normalized()
    ref = Vector((0, 0, 1)) if abs(d.z) < 0.9 else Vector((1, 0, 0))
    u = d.cross(ref).normalized(); w = d.cross(u)
    for cour, nb, t in ((1.0, 6, 0.85), (0.6, 5, 0.6), (0.25, 3, 0.3)):
        for k in range(nb):
            a = k / nb * math.tau + cour * 3
            e = u * math.cos(a) + w * math.sin(a)
            m.feuille(p + e * r * 0.55 * cour + d * r * (1.1 - cour) * 0.6, d + e * 0.4, r * 0.5, m.teinte(pal, t + m.rnd.uniform(-0.1, 0.1)), (d + e * 0.5).normalized(), 6)


def v_roseraie():
    """Allée sous deux arches de roses, massifs taillés de chaque côté."""
    dalle(0.62, 3.0, mat_paves(), 0.012, 0.03)
    m = Masse(81)
    RR = ['#a3152f', '#c2213c', '#d8405a', '#e8657a', '#f08d9c']
    BL = ['#d8bfa8', '#ecd9c4', '#f4e9dc', '#f8f1e8', '#fbf7f0']
    PE = ['#d9704a', '#ea8f66', '#f3ab84', '#f8c3a3', '#fbd7bf']
    rosier_arche(m, 0, 0.85, 0.86, 1.35, ROSE)
    rosier_arche(m, 0, -0.55, 0.86, 1.35, RR)
    for i, (cx, cy, pal) in enumerate(((-0.95, 0.85, RR), (0.95, 0.85, BL), (-0.95, -0.55, PE), (0.95, -0.55, ROSE))):
        for k in range(9):  # rosiers en massif
            x, y = cx + (k % 3 - 1) * 0.24, cy + (k // 3 - 1) * 0.3
            m.boule((x, y, 0.13), (0.14, 0.15, 0.12), VERT, 170, 0.026, (x, y, 0))
            for _ in range(11):
                d = m.alea(); d.z = abs(d.z) + 0.25; d.normalize()
                rose(m, Vector((x, y, 0.13)) + Vector((d.x * 0.145, d.y * 0.155, d.z * 0.125)), d, 0.035, pal)
        for a, b in (((-0.42, -0.5), (0.42, -0.5)), ((-0.42, 0.5), (0.42, 0.5)), ((-0.42, -0.5), (-0.42, 0.5)), ((0.42, -0.5), (0.42, 0.5))):  # buis taillé
            n = int(math.dist(a, b) / 0.07)
            for k in range(n + 1):
                t = k / n
                m.boule((cx + a[0] + (b[0] - a[0]) * t, cy + a[1] + (b[1] - a[1]) * t, 0.05), (0.052, 0.052, 0.065), VERT_FONCE, 26, 0.02, (cx, cy, 0), etire=1.2)
    m.objet('roseraie')
    deco('lantern', 0.45, 0.15, s=0.9)
    deco('lantern', -0.45, 0.15, s=0.9)
    petales(0, 0.1, 0.5, 1.4, 160, ROSE, 82, 0.014, 0.02)


# ---------- Propositions : grands décors (2 × 2 cases) ----------
def v_moulin():
    """Champ de tulipes en bandes et moulin à vent."""
    bandes = [['#d92b3a', '#e84a4f'], ['#f4b51e', '#f9cb45'], ['#e56aa0', '#f190b9'], ['#f4efe6', '#ffffff'], ['#7d4fc0', '#9a70d6'], ['#ee6f22', '#f68c3e'], ['#d92b3a', '#e84a4f'], ['#f4b51e', '#f9cb45'], ['#e56aa0', '#f190b9']]
    m = Masse(91)
    mx, my = 1.45, 1.5
    for i, c in enumerate(bandes):
        x = -3.0 + i * 0.62
        for _ in range(560):
            px, py = x + m.rnd.uniform(-0.2, 0.2), m.rnd.uniform(-3.15, 3.15)
            if math.hypot(px - mx, py - my) < 1.15 or (px > 2.55) or (abs(px - mx) < 0.3 and py < my and py > -0.0 and px > 1.1):
                continue
            if abs(py + 0.55) < 0.24:
                continue
            fleur(m, Vector((px, py, 0)), m.rnd.uniform(0.13, 0.19), 'tulipe', c)
    m.objet('tulipes')
    chemin([(3.3, -0.62), (2.2, -0.5), (0.8, -0.6), (-0.8, -0.5), (-2.2, -0.6), (-3.3, -0.55)], larg=0.36, seed=92)
    chemin([(mx, my - 0.8), (mx + 0.05, 0.2), (mx - 0.02, -0.5)], larg=0.34, seed=93)
    # moulin : socle de pierre, corps blanc, calotte de bardeaux, ailes entoilées
    cyl(0.78, 0.4, (mx, my, 0), mat_pierre('SocleM', '#cbb896', '#97866a', (0.2, 0.1)), n=24, r2=0.74, lisse=False)
    cyl(0.92, 0.05, (mx, my, 0.4), mat('#8a5f40', 0.85), n=24, lisse=False)
    for k in range(20):
        a = k / 20 * math.tau
        cyl(0.012, 0.17, (mx + math.cos(a) * 0.89, my + math.sin(a) * 0.89, 0.45), mat('#f4efe6'), n=5)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.89, minor_radius=0.016, major_segments=40, minor_segments=6, location=(mx, my, 0.62))
    _fini(bpy.context.active_object, mat('#f4efe6'))
    cyl(0.68, 1.55, (mx, my, 0.45), mat('#efe6d6', 0.9), n=24, r2=0.44)
    cyl(0.5, 0.08, (mx, my, 2.0), mat('#7a4a30', 0.85), n=24)
    cyl(0.5, 0.46, (mx, my, 2.08), mat('#a5482f', 0.85), n=12, r2=0.06, lisse=False)
    for z, s in ((0.95, 0.95), (1.5, 0.75)):  # fenêtres
        ry = 0.68 - (z - 0.45) / 1.55 * 0.24
        pave((0.24 * s, 0.05, 0.3 * s), (mx - 0.28, my - ry * 0.9, z), mat('#6b4029'), -20)
        nomme(pave((0.17 * s, 0.06, 0.23 * s), (mx - 0.283, my - ry * 0.905, z), mat('#8fc7dd', 0.2), -20), 'vitre-moulin')
    pave((0.34, 0.08, 0.5), (mx, my - 0.77, 0.25), mat('#6b4029', 0.85))
    suspension(mx + 0.32, my - 0.95, 0.62)  # au bout d'une potence, près de la porte
    pave((0.02, 0.3, 0.02), (mx + 0.32, my - 0.83, 0.78), mat('#3a3f45', 0.5, 0.4))
    my2 = my - 0.78
    cyl(0.055, 0.5, (mx, my - 0.6, 1.95), mat('#5a3a2a'), n=10, rot=(math.radians(90), 0, 0))
    sphere(0.085, (mx, my2 - 0.06, 1.95), mat('#c8553d'))
    ch, to = Charpente(), Masse(94)
    for k in range(4):
        a = math.radians(28 + 90 * k)
        d, t = Vector((math.cos(a), 0, math.sin(a))), Vector((-math.sin(a), 0, math.cos(a)))
        c = Vector((mx, my2 - 0.04, 1.95))
        L = 1.38
        ch.poutre(c, c + d * L, 0.045)
        ch.poutre(c + d * 0.3 + t * 0.3, c + d * L + t * 0.3, 0.02)
        ch.poutre(c + d * 0.3 + t * 0.15, c + d * L + t * 0.15, 0.016)
        for j in range(9):
            q = c + d * (0.3 + j * (L - 0.3) / 8)
            ch.poutre(q, q + t * 0.3, 0.018)
        to.poly([c + d * 0.32 + t * 0.02 + Vector((0, 0.012, 0)), c + d * (L - 0.02) + t * 0.02 + Vector((0, 0.012, 0)), c + d * (L - 0.02) + t * 0.29 + Vector((0, 0.012, 0)), c + d * 0.32 + t * 0.29 + Vector((0, 0.012, 0))], lin('#f3e8d2'), Vector((0, -1, 0.3)).normalized())
    ch.objet('ailes', mat('#7a4a30', 0.85))
    to.objet('toiles')
    arbre(2.75, 2.75, 1.5, 0.5, VERT, 95, n_boules=8)
    arbre(2.85, -2.4, 1.3, 0.45, ROSE, 96, n_boules=8, cotes=5, taille=0.04)
    buisson(2.8, 1.2, 0.26, VERT, 97, OR, 0.25)


def pin_nuages(x, y, h, seed=1):
    """Pin de jardin taillé en nuages."""
    m = Masse(seed)
    ec = lin('#6a4836')
    P = [Vector((x, y, -0.01)), Vector((x + 0.12 * h, y, h * 0.25)), Vector((x - 0.05 * h, y + 0.05 * h, h * 0.5)), Vector((x + 0.08 * h, y, h * 0.75)), Vector((x + 0.02 * h, y, h * 0.95))]
    m.branche(P, 0.055 * h, 0.025 * h, ec)
    for dx, dy, z, r in ((0.42, -0.05, 0.42, 0.24), (-0.4, 0.1, 0.55, 0.26), (0.05, -0.38, 0.62, 0.22), (0.34, 0.15, 0.76, 0.21), (-0.18, -0.12, 0.84, 0.2), (0.03, 0.02, 1.0, 0.24)):
        c = Vector((x + dx * h, y + dy * h, z * h))
        m.branche([P[2] if z < 0.7 else P[3], c - Vector((0, 0, 0.04))], 0.025 * h, 0.014 * h, ec, 6)
        m.boule(c, (r * h, r * h, r * h * 0.42), VERT_FONCE, int(1500 * (r * h) ** 2 / 0.06), 0.028, c - Vector((0, 0, 0.1)), etire=2.0)
    return m.objet('pin')


def bambous(x, y, rx, ry, n, seed=1, h=(1.1, 1.8)):
    m = Masse(seed)
    for _ in range(n):
        p = Vector((x + m.rnd.uniform(-rx, rx), y + m.rnd.uniform(-ry, ry), 0))
        H = m.rnd.uniform(*h)
        a = m.rnd.uniform(0, math.tau)
        P = [p + Vector((math.cos(a) * 0.14 * t * t, math.sin(a) * 0.14 * t * t, H * t)) for t in [k / 7 for k in range(8)]]
        c = m.teinte(['#6d9a3c', '#8bb24c', '#a9c763'], m.rnd.random())
        m.branche(P, 0.019, 0.01, c, 6)
        for q in P[1:-1]:
            m.branche([q - Vector((0, 0, 0.007)), q + Vector((0, 0, 0.007))], 0.023, 0.023, c * 0.7, 6)
        for q in P[3:]:
            for _ in range(15):
                d = m.alea(); d.z *= 0.4
                m.feuille(q + d * m.rnd.uniform(0.04, 0.17), Vector((0, 0, 1)) + m.alea() * 0.7, 0.02, m.teinte(VERT_TENDRE, m.rnd.uniform(0.2, 0.9)), (d * 0.5 + Vector((0, 0, 0.8))).normalized(), 4, 2.4)
    return m.objet('bambous')


def v_jardin_japonais():
    global LIMITE
    rouge = mat('#c8372d', 0.6)
    mare(0.1, -0.15, 2.0, 1.25, seed=103, galets=52)
    nenuphars([(-1.3, -0.3), (-1.15, -0.15), (-1.2, -0.5), (-1.0, -0.38), (1.4, 0.2), (1.25, 0.05), (1.5, 0.0), (0.9, -0.95), (1.05, -0.85), (-0.6, 0.65), (-0.75, 0.5)], 104)
    m = Masse(105)  # carpes koï
    for i, (x, y, a) in enumerate(((0.9, 0.35, 0.4), (0.75, 0.1, 1.2), (-0.7, -0.75, 2.6), (1.0, -0.35, 5.1))):
        d = Vector((math.cos(a), math.sin(a), 0)); t = Vector((-d.y, d.x, 0))
        c = Vector((x, y, 0.017))
        coul = lin(['#ee6a22', '#f7f0e4', '#e8402a', '#f39a2c'][i])
        m.poly([c + d * 0.09, c + d * 0.03 + t * 0.03, c - d * 0.07, c + d * 0.03 - t * 0.03], coul, Vector((0, 0, 1)))
        m.poly([c - d * 0.06, c - d * 0.12 + t * 0.035, c - d * 0.12 - t * 0.035], coul, Vector((0, 0, 1)))
    m.objet('koi')
    # pont rouge en arc, au-dessus de la mare
    ch = Charpente()
    def arc(t): return Vector((0.1, -1.75 + 3.2 * t, 0.06 + 0.52 * math.sin(math.pi * t)))
    N = 26
    for i in range(N):
        p = arc((i + 0.5) / N)
        d = (arc((i + 1) / N) - arc(i / N))
        pave((0.62, d.length * 0.9, 0.035), p, mat('#b5523a', 0.75)).rotation_euler = (math.atan2(d.z, d.y), 0, 0)
    for s in (-0.31, 0.31):
        P = [arc(i / 20) + Vector((s, 0, 0)) for i in range(21)]
        ch.polyligne(P, 0.05, 0.07)
        ch.polyligne([p + Vector((0, 0, 0.26)) for p in P], 0.035)
        ch.polyligne([p + Vector((0, 0, 0.14)) for p in P], 0.022)
        for i in range(0, 21, 4):
            ch.poutre(P[i], P[i] + Vector((0, 0, 0.33)), 0.05)
            sphere(0.034, P[i] + Vector((0, 0, 0.35)), mat('#e9c46a', 0.4, 0.6), n=8)
    ch.objet('pont', rouge)
    # portique (torii) au bout du chemin
    for x in (-0.38, 0.58):
        cyl(0.055, 1.12, (x, 2.55, 0), rouge, n=12, r2=0.047)
        cyl(0.075, 0.09, (x, 2.55, 0), mat('#2b2d35'), n=12)
    pave((1.2, 0.07, 0.08), (0.1, 2.55, 0.9), rouge)
    pave((1.42, 0.11, 0.075), (0.1, 2.55, 1.14), rouge)
    pave((1.56, 0.15, 0.045), (0.1, 2.55, 1.2), mat('#2b2d35'))
    chemin([(0.1, 1.5), (0.05, 2.1), (0.1, 2.7), (0.1, 3.3)], larg=0.46, seed=106)
    chemin([(0.1, -1.8), (-0.05, -2.4), (0.1, -2.9), (0.05, -3.3)], larg=0.46, seed=107)
    LIMITE = 3.27
    arbre(-2.05, 1.85, 2.3, 0.95, ROSE, 108, n_boules=11, ecorce='#5a3d35', cotes=5, taille=0.042)
    petales(-1.8, 1.4, 1.5, 1.4, 700, ROSE, 109)
    petales(-0.9, 0.1, 0.8, 0.7, 90, ROSE, 110, 0.02, 0.02)
    arbre(2.2, 1.95, 1.7, 0.78, ROUGE, 111, n_boules=10, taille=0.04, aplati=0.55)
    petales(2.1, 1.7, 1.0, 1.0, 260, ROUGE, 112)
    LIMITE = 1.47
    pin_nuages(-2.3, -1.15, 1.15, 113)
    bambous(2.75, -0.1, 0.32, 0.95, 34, 114, (1.0, 1.65))
    # jardin sec ratissé
    cx, cy = 1.95, -2.2
    pave((1.75, 1.45, 0.02), (cx, cy, 0.008), mat('#e6dcc6', 1))
    for dx, dy, L, W in ((0, 0.73, 1.8, 0.05), (0, -0.73, 1.8, 0.05), (0.88, 0, 0.05, 1.45), (-0.88, 0, 0.05, 1.45)):
        pave((L, W, 0.06), (cx + dx, cy + dy, 0.03), mat('#7a5a42', 0.9))
    P1, P2 = Vector((cx - 0.35, cy + 0.15)), Vector((cx + 0.45, cy - 0.25))
    for P, R in ((P1, (0.27, 0.34, 0.41)), (P2, (0.2, 0.27))):
        for r in R:
            bpy.ops.mesh.primitive_torus_add(major_radius=r, minor_radius=0.011, major_segments=48, minor_segments=5, location=(P.x, P.y, 0.018))
            _fini(bpy.context.active_object, mat('#cfc3a8', 1))
    rat = Charpente()
    for k in range(18):
        y = cy - 0.64 + k * 0.075
        deb = None
        for i in range(61):
            x = cx - 0.82 + i * 1.64 / 60
            libre = (Vector((x, y)) - P1).length > 0.45 and (Vector((x, y)) - P2).length > 0.31
            if libre and deb is None:
                deb = x
            if deb is not None and (not libre or i == 60):
                rat.poutre((deb, y, 0.019), (x, y, 0.019), 0.018, 0.012)
                deb = None
    rat.objet('ratisse', mat('#cfc3a8', 1))
    rocaille([(P1.x, P1.y, 0.2), (P1.x + 0.14, P1.y - 0.1, 0.1), (P2.x, P2.y, 0.14)], 115)
    lanterne_pierre(-0.75, -2.2, 1.4)
    lanterne_pierre(1.05, 2.2, 1.4)
    for i, (x, y, r) in enumerate(((-1.3, -2.55, 0.3), (-2.75, -2.5, 0.28), (-1.75, -2.85, 0.2), (-2.9, 0.4, 0.26), (1.2, 2.85, 0.28), (2.95, 2.9, 0.2))):
        buisson(x, y, r, VERT_FONCE if i % 2 else VERT, 116 + i, ['#d8437c', '#ea6e9b'] if i in (0, 3, 4) else None, 0.3, h=0.85)
    rocaille([(-2.15, -0.3, 0.24), (-2.4, -0.45, 0.14), (2.05, 0.75, 0.2)], 122)


def v_arbre_cabane():
    """Grand chêne, cabane perchée, échelle, balançoire et lampions."""
    global LIMITE
    x, y = 0.1, 0.4
    bois, bois2, fonce = mat('#a8744a', 0.85), mat('#8f5f3b', 0.85), mat('#6b4029', 0.85)
    m = Masse(131)
    ec = lin('#6a4a34')
    m.branche([(x, y, -0.02), (x, y, 0.15), (x + 0.03, y, 0.8), (x - 0.02, y + 0.05, 1.6), (x, y + 0.1, 2.5)], 0.34, 0.2, ec, 14)
    for k in range(8):
        a = k / 8 * math.tau + 0.2
        c, s = math.cos(a), math.sin(a)
        m.branche([(x + c * 0.72, y + s * 0.72, -0.03), (x + c * 0.42, y + s * 0.42, 0.06), (x + c * 0.22, y + s * 0.22, 0.42)], 0.04, 0.12, ec, 7)
    centre = Vector((x, y + 0.2, 2.6))
    B = [((0, 0.1, 3.45), 0.85)]
    for k in range(8):
        a = k / 8 * math.tau + 0.3
        arr = 0.45 if math.sin(a) < -0.3 else 0  # dégage la vue sur la cabane côté façade
        B.append(((math.cos(a) * 1.3, math.sin(a) * 1.25 + 0.25 + arr, 2.55 + arr * 0.9), 0.72 - arr * 0.3))
    for k in range(5):
        a = k / 5 * math.tau
        B.append(((math.cos(a) * 0.75, math.sin(a) * 0.75 + 0.2, 3.1), 0.68))
    for (bx, by, bz), r in B:
        c = Vector((x + bx, y + by, bz))
        m.branche([(x, y + 0.08, 1.9), Vector((x, y, 2.0)).lerp(c, 0.55) - Vector((0, 0, 0.12)), c], 0.13, 0.05, ec, 8)
        m.boule(c, (r, r, r * 0.72), VERT, int(2500 * r * r), 0.055, centre - Vector((0, 0, 0.6)), fleurs=VERT_TENDRE, part=0.15)
    m.objet('chene')
    # plateforme et cabane, à l'avant du tronc
    zc, cy = 1.12, y - 0.62
    for k in range(13):
        pave((0.135, 1.5, 0.045), (x - 0.87 + k * 0.145, y - 0.35, zc), bois if k % 2 else bois2)
    for dx, dy in ((-0.8, -1.0), (0.8, -1.0), (-0.8, 0.3), (0.8, 0.3)):
        c = Charpente(); c.poutre((x + dx * 0.25, y + dy * 0.3, 0.45), (x + dx, y + dy, zc - 0.02), 0.075); c.objet('jambe', fonce)
    W, D, H = 1.05, 0.72, 0.62
    for k in range(6):  # bardage horizontal
        z = zc + 0.075 + k * 0.103
        pave((W, D, 0.098), (x + 0.1, cy + 0.12, z), mat(['#c98d57', '#bd8250'][k % 2], 0.85))
    fy = cy + 0.12 - D / 2
    pave((0.26, 0.03, 0.44), (x - 0.13, fy - 0.01, zc + 0.24), mat('#4f7f6b', 0.7))
    sphere(0.017, (x - 0.05, fy - 0.035, zc + 0.23), mat('#e9c46a', 0.4, 0.6), n=8)
    for (wx, wy, rz) in ((x + 0.38, fy, 0), (x + 0.1 - W / 2, cy + 0.12, 90)):
        pave((0.25, 0.03, 0.25), (wx, wy, zc + 0.36), mat('#f7eedd'), rz)
        nomme(pave((0.19, 0.04, 0.19), (wx, wy, zc + 0.36), mat('#ffd98a', 0.4, 0, 0.7), rz), 'vitre-cabane')
        pave((0.02, 0.045, 0.2), (wx, wy, zc + 0.36), mat('#f7eedd'), rz)
    t = Masse(132)  # toit à deux pans + pignons
    zt, e = zc + H + 0.07, 0.14
    A = lambda dx, dy, z: Vector((x + 0.1 + dx, cy + 0.12 + dy, z))
    for s in (-1, 1):
        n = Vector((0, s * 0.6, 0.8))
        for r in range(6):
            a, b = r / 6, (r + 1) / 6 + 0.03
            yy = lambda q: s * (D / 2 + e) * (1 - q)
            zz = lambda q: zt - 0.06 + 0.46 * q
            for k in range(11):
                w = (W + 2 * e) / 11
                x0 = -W / 2 - e + k * w
                t.poly([A(x0, yy(a), zz(a) + 0.02), A(x0 + w, yy(a), zz(a) + 0.02), A(x0 + w, yy(b), zz(b)), A(x0, yy(b), zz(b))], lin(t.rnd.choice(['#b5482f', '#a83f2a', '#c25638'])), n)
    for s in (-1, 1):
        t.poly([A(s * W / 2, -D / 2, zt - 0.02), A(s * W / 2, D / 2, zt - 0.02), A(s * W / 2, 0, zt + 0.38)], lin('#bd8250'), Vector((s, 0, 0)))
    t.objet('toit')
    g = Charpente()  # garde-corps
    xa, xb, ya, yb = x - 0.93, x + 0.93, y - 1.08, y + 0.38
    for a, b in (((xa, ya), (x - 0.75, ya)), ((x - 0.42, ya), (xb, ya)), ((xa, ya), (xa, yb)), ((xb, ya), (xb, yb))):
        for z in (0.16, 0.3):
            g.poutre((*a, zc + z), (*b, zc + z), 0.03)
        nb = max(1, round(math.dist(a, b) / 0.24))
        for k in range(nb + 1):
            u = k / nb
            px, py = a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u
            g.poutre((px, py, zc), (px, py, zc + 0.32), 0.035)
    g.objet('garde-corps', bois2)
    e_ = Charpente()  # échelle
    for dx in (-0.73, -0.44):
        e_.poutre((x + dx, y - 1.5, 0), (x + dx, y - 1.06, zc + 0.12), 0.035)
    for k in range(9):
        u = (k + 0.7) / 9.6
        e_.poutre((x - 0.73, y - 1.5 + 0.44 * u, (zc + 0.12) * u), (x - 0.44, y - 1.5 + 0.44 * u, (zc + 0.12) * u), 0.028)
    e_.objet('echelle', fonce)
    b = Charpente()  # balançoire accrochée à une grosse branche
    sx, sy = x + 1.55, y + 0.05
    for d in (-0.16, 0.16):
        b.poutre((sx, sy + d, 0.36), (sx - 0.05, sy + d, 2.35), 0.012)
    b.objet('cordes', mat('#d8c49a', 0.9))
    pave((0.16, 0.42, 0.03), (sx, sy, 0.35), bois)
    lamp = [(xa, ya, zc + 0.6), (x - 0.45, ya - 0.05, zc + 0.44), (x, ya, zc + 0.56), (x + 0.45, ya - 0.05, zc + 0.44), (xb, ya, zc + 0.6)]
    lp = Charpente(); lp.polyligne([Vector(p) for p in lamp], 0.008); lp.objet('fil', fonce)
    for px in (xa, xb):
        cyl(0.018, 0.36, (px, ya, zc + 0.28), bois2, n=6)
    guirlande(lamp, 16)
    suspension(xb, ya, zc + 0.66)
    # au sol : souches, champignons, fougères, fleurs
    LIMITE = 3.27
    pre(-3.1, -3.1, 3.1, 3.1, 420, [('marguerite', ['#ffffff'], 3), ('epi', ['#8b6fd6', '#6d7fe0'], 2), ('coquelicot', ['#f0a52c'], 1)], 133, (0.09, 0.17), lambda u, v: math.hypot(u - x, v - y) < 1.5 or abs(u + 0.45) < 0.4 and v < 0, herbe=True)
    chemin([(x - 0.58, y - 1.6), (-0.65, -1.9), (-0.35, -2.5), (-0.45, -3.3)], larg=0.42, seed=134)
    LIMITE = 1.47
    for i, (u, v) in enumerate(((1.6, -1.9), (2.0, -1.55), (2.1, -2.15))):
        cyl(0.17, 0.18, (u, v, 0), mat('#6a4a34', 0.95), n=12)
        cyl(0.145, 0.006, (u, v, 0.18), mat('#d9b583', 0.9), n=12)
    c = Masse(135)
    for u, v in ((-0.75, 1.35), (0.95, -0.55), (-1.0, -0.35), (2.35, -1.8), (-2.2, 1.9)):
        for _ in range(4):
            p = Vector((u + c.rnd.uniform(-0.14, 0.14), v + c.rnd.uniform(-0.14, 0.14), 0))
            h = c.rnd.uniform(0.06, 0.13)
            c.branche([p, p + Vector((0, 0, h))], 0.016, 0.013, lin('#f4ead6'), 7)
            c.coeur(p + Vector((0, 0, h)), (0.05, 0.05, 0.035), lin('#d23a2c'), 10, 6)
            for _ in range(7):
                d = c.alea(); d.z = abs(d.z) + 0.3; d.normalize()
                c.feuille(p + Vector((0, 0, h)) + Vector((d.x * 0.051, d.y * 0.051, d.z * 0.036)), d, 0.008, lin('#ffffff'), d, 6)
    c.objet('champignons')
    for i, (u, v, r) in enumerate(((-2.5, 2.4, 0.34), (2.5, 2.3, 0.36), (-2.6, -1.1, 0.3), (2.7, 0.2, 0.26), (-1.7, 2.75, 0.24))):
        buisson(u, v, r, VERT_FONCE if i % 2 else VERT, 140 + i, [ROSE, None, MAUVE, OR, None][i], 0.28)
    rocaille([(-2.2, -2.3, 0.26), (-1.95, -2.5, 0.14), (1.3, 2.6, 0.2)], 150)


CATALOGUE = {
    'cerisier': (v_cerisier, 1, 2.6, True, 'herbe'),
    'magnolia': (v_magnolia, 1, 2.6, True, 'herbe'),
    'cytise': (v_cytise, 1, 2.6, True, 'herbe'),
    'erable': (v_erable, 1, 2.6, True, 'herbe'),
    'saule': (v_saule, 1, 2.6, True, 'herbe'),
    'glycine': (v_glycine, 1, 2.6, True, 'herbe'),
    'lavande': (v_lavande, 1, 2.6, True, 'herbe'),
    'coquelicots': (v_coquelicots, 1, 2.6, True, 'herbe'),
    'roseraie': (v_roseraie, 1, 2.6, True, 'herbe'),
    'moulin': (v_moulin, 2, 4.4, True, 'herbe'),
    'jardin-japonais': (v_jardin_japonais, 2, 4.4, True, 'herbe'),
    'arbre-cabane': (v_arbre_cabane, 2, 4.4, True, 'herbe'),
}

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
sens = ['g', 'd']
if '--sens' in argv:
    i = argv.index('--sens')
    sens = [argv[i + 1]]
    argv = argv[:i] + argv[i + 2:]
out = os.path.abspath(argv[0] if argv else os.path.join(ICI_V, 'out', 'vegetation'))
os.makedirs(out, exist_ok=True)
for bid in (argv[1:] or list(CATALOGUE)):
    for s in sens:
        try:
            rendre(bid, s, out)
        except Exception as e:
            import traceback
            traceback.print_exc()
            print(f'[atelier] ERREUR {bid}-{s} : {e}')
