"""
Atelier ville — propositions de décors de désert (hors appli tant qu'ils ne sont pas choisis).

  blender -b -P atelier-ville/desert.py -- atelier-ville/out/batiments [id ...] [--sens g|d|g2|d2]
  (nuit : ATELIER_NUIT=1 et atelier-ville/out-nuit/batiments)

Mêmes caméra, soleil et outils que hiver.py. Le sable vient de l'appli (sol « sable ») : les scènes n'ajoutent que
ses reliefs (dunes), faits de la même matière et fondus dans le sol.
"""
import os, ast
ICI_D = os.path.dirname(os.path.abspath(__file__))
_fh = os.path.join(ICI_D, 'hiver.py')
__file__ = _fh
exec(compile(open(_fh, encoding='utf8').read().split('\nCATALOGUE = {')[0], _fh, 'exec'))
# matière du sable de l'appli : reprise telle quelle de sols.py
_src = open(os.path.join(ICI_D, 'sols.py'), encoding='utf8').read()
for _n in ast.parse(_src).body:
    if isinstance(_n, ast.FunctionDef) and _n.name in ('plage_d', 'melange', 'math_n', '_images_sol', 'textures_sol', 'mat_theme'):
        exec(compile(ast.Module([_n], []), 'sols.py', 'exec'))

CACTUS = ['#2c5a3c', '#3d7348', '#558c52', '#79a862']
PALME = ['#3c5f2a', '#527a33', '#6f9540', '#93b357']
DATTE = ['#a84f16', '#d9721f', '#f0a02e']
TERRE = '#c98f5e'
GRES = ['#a9532f', '#c56b3c', '#dd8f56', '#ecb27c']


# ---------- Matières ----------
def mat_fondu(theme):
    """Sol de l'appli (sable, herbe) dont le bord (attribut « fondu ») s'efface."""
    nom = 'Fondu-' + theme
    m = bpy.data.materials.get(nom)
    if not m:
        m = mat_theme(theme).copy(); m.name = nom
        N, L = m.node_tree.nodes, m.node_tree.links
        at = N.new('ShaderNodeAttribute'); at.attribute_name = 'fondu'
        L.new(at.outputs['Fac'], N.get('Principled BSDF').inputs['Alpha'])
    return m


def relief(fn, vide=None, seed=1, theme='sable'):
    """Dunes (ou herbe d'une oasis) fondues dans le sol ; à appeler après chemin()."""
    global mat_neige_fondue
    mat_neige_fondue = lambda: mat_fondu(theme)
    return neige(fn, vide, seed=seed)


def mat_bruitee(nom, c1, c2, ech=6.0, force=0.35, rough=0.95):
    """Enduit irrégulier : deux teintes mêlées et léger relief."""
    m = bpy.data.materials.get(nom)
    if m:
        return m
    m = bpy.data.materials.new(nom)
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    b = N.get('Principled BSDF'); b.inputs['Roughness'].default_value = rough; b.inputs['Specular IOR Level'].default_value = 0.15
    geo = N.new('ShaderNodeNewGeometry')
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = ech; nz.inputs['Detail'].default_value = 6
    L.new(geo.outputs['Position'], nz.inputs['Vector'])
    r = N.new('ShaderNodeValToRGB')
    r.color_ramp.elements[0].position = 0.32; r.color_ramp.elements[0].color = (*lin(c1), 1)
    r.color_ramp.elements[1].position = 0.68; r.color_ramp.elements[1].color = (*lin(c2), 1)
    L.new(nz.outputs['Fac'], r.inputs['Fac']); L.new(r.outputs['Color'], b.inputs['Base Color'])
    bump = N.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = force; bump.inputs['Distance'].default_value = 0.02
    L.new(nz.outputs['Fac'], bump.inputs['Height']); L.new(bump.outputs['Normal'], b.inputs['Normal'])
    return m


def mat_adobe(c=TERRE):
    k = hex_rgb(c)
    h = lambda q: '#' + ''.join(f'{int(max(0, min(255, v * 255 * q))):02x}' for v in k)
    return mat_bruitee('Adobe' + c, h(0.9), h(1.05))


def mat_gres():
    """Grès en strates : bandes horizontales ocre, orange et crème, un peu ondulées."""
    m = bpy.data.materials.get('GresStrates')
    if m:
        return m
    m = bpy.data.materials.new('GresStrates')
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    b = N.get('Principled BSDF'); b.inputs['Roughness'].default_value = 0.95; b.inputs['Specular IOR Level'].default_value = 0.1
    geo = N.new('ShaderNodeNewGeometry')
    mp = N.new('ShaderNodeVectorMath'); mp.operation = 'MULTIPLY'; mp.inputs[1].default_value = (0.35, 0.35, 5.0)
    L.new(geo.outputs['Position'], mp.inputs[0])
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.6; nz.inputs['Detail'].default_value = 5; nz.inputs['Roughness'].default_value = 0.6
    L.new(mp.outputs[0], nz.inputs['Vector'])
    r = N.new('ShaderNodeValToRGB')
    e = r.color_ramp.elements
    e[0].position = 0.30; e[0].color = (*lin(GRES[0]), 1)
    e[1].position = 0.72; e[1].color = (*lin(GRES[3]), 1)
    for p, c in ((0.42, GRES[1]), (0.5, GRES[2]), (0.55, GRES[1]), (0.62, GRES[2])):
        q = e.new(p); q.color = (*lin(c), 1)
    L.new(nz.outputs['Fac'], r.inputs['Fac']); L.new(r.outputs['Color'], b.inputs['Base Color'])
    n2 = N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 11; n2.inputs['Detail'].default_value = 6
    L.new(geo.outputs['Position'], n2.inputs['Vector'])
    s = N.new('ShaderNodeMath'); s.operation = 'MULTIPLY_ADD'; s.inputs[1].default_value = 1.6; L.new(nz.outputs['Fac'], s.inputs[0]); L.new(n2.outputs['Fac'], s.inputs[2])
    bump = N.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = 0.6; bump.inputs['Distance'].default_value = 0.03
    L.new(s.outputs[0], bump.inputs['Height']); L.new(bump.outputs['Normal'], b.inputs['Normal'])
    return m


def mat_couleurs(nom, rough=0.75, lueur=0.0, bump=0.0):
    """Couleur lue sur les sommets ; `lueur` : luit la nuit (toile du ballon)."""
    m = bpy.data.materials.get(nom)
    if m:
        return m
    m = mat_sommets().copy(); m.name = nom
    N, L = m.node_tree.nodes, m.node_tree.links
    b = N.get('Principled BSDF'); b.inputs['Roughness'].default_value = rough
    if NUIT and lueur:
        a = next(n for n in N if n.type == 'ATTRIBUTE')
        L.new(a.outputs['Color'], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = lueur
    if bump:
        for l in list(b.inputs['Normal'].links):
            L.remove(l)
        geo = N.new('ShaderNodeNewGeometry'); nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 12
        L.new(geo.outputs['Position'], nz.inputs['Vector'])
        bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = 0.012
        L.new(nz.outputs['Fac'], bp.inputs['Height']); L.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m


# ---------- Formes ----------
def nappe(P, nu, nv, coul, m=None, vers=None, nom='toile', matiere=None):
    """Surface P(u, v) (u, v dans 0..1), couleur coul(u, v) ; normales vers le haut, ou en s'éloignant de `vers`."""
    seul = m is None
    m = m or Masse(1)
    G = [[Vector(P(i / nu, j / nv)) for j in range(nv + 1)] for i in range(nu + 1)]
    Nn = []
    for i in range(nu + 1):
        r = []
        for j in range(nv + 1):
            a = G[min(i + 1, nu)][j] - G[max(i - 1, 0)][j]
            b = G[i][min(j + 1, nv)] - G[i][max(j - 1, 0)]
            n = a.cross(b)
            n = n.normalized() if n.length > 1e-9 else Vector((0, 0, 1))
            ref = (G[i][j] - Vector(vers)) if vers is not None else Vector((0, 0, 1))
            r.append(-n if n.dot(ref) < 0 else n)
        Nn.append(r)
    for i in range(nu):
        for j in range(nv):
            idx = ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))
            c = coul((i + 0.5) / nu, (j + 0.5) / nv)
            m.poly([G[a][b] for a, b in idx], lin(c) if isinstance(c, str) else np.array(c), [Nn[a][b] for a, b in idx])
    if seul:
        o = m.objet(nom)
        if matiere:
            o.data.materials.clear(); o.data.materials.append(matiere)
        return o


def tournage(profil, m, pos=(0, 0, 0), n=24, nom='tour', lisse=True, plein=True):
    """Forme de révolution : profil [(rayon, hauteur)…]."""
    x, y, z = pos
    v = [(x + math.cos(k / n * math.tau) * r, y + math.sin(k / n * math.tau) * r, z + h) for r, h in profil for k in range(n)]
    f = [(j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k) for j in range(len(profil) - 1) for k in range(n)]
    if plein:
        f += [tuple(range(n - 1, -1, -1)), tuple((len(profil) - 1) * n + k for k in range(n))]
    return maille(v, f, m, nom, lisse)


def courbe3(pts, pas=0.04):
    P = [Vector(p) for p in pts]
    P = [P[0] * 2 - P[1]] + P + [P[-1] * 2 - P[-2]]
    out = []
    for i in range(1, len(P) - 2):
        a, b, c, d = P[i - 1:i + 3]
        n = max(2, int((c - b).length / pas))
        for j in range(n):
            t = j / n
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return out + [P[-2]]


def bloc_terre(w, d, h, x, y, z=0.0, c=TERRE, fruit=0.95, arr=0.035, rz=0.0):
    """Volume en terre crue : murs légèrement inclinés, arêtes adoucies."""
    a, b = w / 2, d / 2
    v = [(sx * a * k, sy * b * k, zz) for k, zz in ((1, 0), (fruit, h)) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    o = maille(v, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mat_adobe(c), 'terre', True)
    q = o.modifiers.new('bord', 'BEVEL'); q.width = arr; q.segments = 4; q.harden_normals = True
    o.location = (x, y, z); o.rotation_euler = (0, 0, math.radians(rz))
    return o


def contour_arc(w, h, forme='plein', n=14):
    """Contour (u, z) d'une ouverture, du pied gauche au pied droit : plein cintre, ogive ou outrepassé."""
    a = w / 2
    if forme == 'droit':
        return [(-a, 0), (-a, h), (a, h), (a, 0)]
    if forme == 'ogive':
        zs = h - a * 1.35
        g = [(-a + a * (1 - math.cos(t)) , zs + a * 1.35 * math.sin(t) ** 0.85) for t in [k / n * math.pi / 2 for k in range(n + 1)]]
        return [(-a, 0)] + g + [(-u, z) for u, z in g[-2::-1]] + [(a, 0)]
    if forme == 'outre':  # fer à cheval
        R = a * 1.16
        zs = h - R
        t0 = math.acos(a / R)
        return [(-a, 0)] + [(-math.cos(t) * R, zs + math.sin(t) * R) for t in [-t0 + k / (2 * n) * (math.pi + 2 * t0) for k in range(2 * n + 1)]] + [(a, 0)]
    zs = h - a
    return [(-a, 0)] + [(-math.cos(k / (2 * n) * math.pi) * a, zs + math.sin(k / (2 * n) * math.pi) * a) for k in range(2 * n + 1)] + [(a, 0)]


def ouverture(x, y, z, w, h, rz=0.0, forme='plein', fond=None, cadre=None, larg=0.035, ep=0.03, nom='baie'):
    """Porte ou fenêtre sur un mur tourné vers -y (avant rotation rz) : fond et encadrement en relief."""
    C = contour_arc(w, h, forme)
    zc = h * 0.45
    k = 1 + 2 * larg / w
    E = [(u * k, zz if zz <= 0 else zz + larg * (1 if zz > h * 0.6 else 0)) for u, zz in C]
    n = len(C)
    o = [nomme(maille([(u, -0.004, zz) for u, zz in C], [tuple(range(n))], fond or mat('#3a2718', 0.9), nom), nom)]
    if cadre:
        v = [(u, -ep, zz) for u, zz in C] + [(u, -ep, zz) for u, zz in E] + [(u, 0.01, zz) for u, zz in C] + [(u, 0.01, zz) for u, zz in E]
        f = []
        for i in range(n - 1):
            f += [(i, i + 1, n + i + 1, n + i), (2 * n + i, 2 * n + i + 1, i + 1, i), (n + i, n + i + 1, 3 * n + i + 1, 3 * n + i)]
        o.append(maille(v, f, cadre, 'cadre'))
    return groupe(o, x, y, z, rz)


VITRE = lambda: mat('#e9b765', 0.5, 0, 0.35)
# grandes baies : lueur douce la nuit (les « vitre… » sont réservées aux petites fenêtres, trop fortes en grand)
LUEUR = lambda jour=None: mat('#d98a3a', 0.6, 0, 0.75) if NUIT else (mat(jour, 0.9) if jour else VITRE())


def moucharabieh(x, y, z, w, h, rz=0.0, forme='ogive', cadre=None):
    """Fenêtre à claire-voie : fond lumineux derrière un treillis de bois."""
    o = ouverture(x, y, z, w, h, rz, forme, VITRE(), cadre or mat('#7a4a2c', 0.8), 0.022, 0.025, 'vitre-moucharabieh')
    C = contour_arc(w, h, forme)
    c = Charpente()
    def haut(u):
        b = 0
        for (a, z0), (d, z1) in zip(C, C[1:]):
            if min(a, d) <= u <= max(a, d) and a != d:
                b = max(b, z0 + (z1 - z0) * (u - a) / (d - a))
        return b
    for k in range(1, 5):
        u = -w / 2 + w * k / 5
        c.poutre((u, -0.012, 0), (u, -0.012, haut(u)), 0.008)
    for k in range(1, 6):
        zz = h * 0.72 * k / 6
        c.poutre((-w / 2, -0.012, zz), (w / 2, -0.012, zz), 0.008)
    return o + groupe([c.objet('claire-voie', mat('#6b4028', 0.8))], x, y, z, rz)


# ---------- Plantes ----------
def tube_cactus(m, pts, r, cotes=11, pal=CACTUS, epines=True):
    """Tige côtelée au bout arrondi."""
    P = courbe3(pts, 0.03)
    s = [0.0]
    for a, b in zip(P, P[1:]):
        s.append(s[-1] + (b - a).length)
    # bout arrondi : anneaux resserrés sur le dernier rayon
    fin = P[-1]; dfin = (P[-1] - P[-2]).normalized()
    prof = [(p, r * (0.86 + 0.14 * min(1, q / (r * 3)))) for p, q in zip(P, s)]
    prof += [(fin + dfin * r * math.sin(t), r * max(0.02, math.cos(t))) for t in (0.3, 0.6, 0.9, 1.15, 1.38, 1.55)]
    u = None
    an = []
    for i, (p, q) in enumerate(prof):
        d = (prof[min(i + 1, len(prof) - 1)][0] - prof[max(i - 1, 0)][0]).normalized()
        if u is None:
            u = d.cross(Vector((0.3, 1, 0))).normalized()
        u = (u - d * u.dot(d)).normalized()
        w = d.cross(u)
        an.append([(p + (u * math.cos(k * math.pi / cotes) + w * math.sin(k * math.pi / cotes)) * q * (1 if k % 2 == 0 else 0.76), u * math.cos(k * math.pi / cotes) + w * math.sin(k * math.pi / cotes)) for k in range(2 * cotes)])
    t_ = len(an) - 1
    for i in range(t_):
        for k in range(2 * cotes):
            k2 = (k + 1) % (2 * cotes)
            q = [an[i][k], an[i][k2], an[i + 1][k2], an[i + 1][k]]
            g = (q[1][0] - q[0][0]).cross(q[3][0] - q[0][0])
            g = g.normalized() if g.length > 1e-9 else q[0][1]
            if g.dot(q[0][1]) < 0:
                g = -g
            c = m.teinte(pal, 0.42 + 0.3 * i / t_ + m.rnd.uniform(-0.05, 0.05))
            m.poly([a[0] for a in q], c, [(g * 0.62 + a[1] * 0.38).normalized() for a in q])
        if epines and i % 2 == 0:
            for k in range(0, 2 * cotes, 2):
                p, d = an[i][k]
                m.feuille(p + d * 0.004, d + m.alea() * 0.5, max(0.006, r * 0.085), lin('#efe3bd'), d, 3)


def fleurette(m, p, d, r, pal):
    d = Vector(d).normalized()
    for k in range(8):
        a = k / 8 * math.tau
        ref = Vector((1, 0, 0)) if abs(d.x) < 0.8 else Vector((0, 1, 0))
        u = d.cross(ref).normalized(); w = d.cross(u)
        e = u * math.cos(a) + w * math.sin(a)
        m.feuille(Vector(p) + e * r * 0.6 + d * r * 0.25, d + e * -0.5, r * 0.5, m.teinte(pal, 0.4 + 0.5 * m.rnd.random()), (d + e * 0.3).normalized(), 5)
    m.bouton(Vector(p) + d * r * 0.35, r * 0.28, lin('#f6cf4a'))


def saguaro(x, y, h, r, bras, seed=1, fleurs=True):
    """Grand cactus ; bras = [(azimut, hauteur du départ, écart, hauteur du bout)…] en proportion de h."""
    m = Masse(seed)
    b = Vector((x, y, -0.02))
    tube_cactus(m, [b, b + Vector((0, 0, h * 0.5)), b + Vector((0.01, 0, h - r))], r, 13)
    bouts = [(b + Vector((0.01, 0, h)), r)]
    for az, z0, e, z1 in bras:
        a = math.radians(az)
        d = Vector((math.cos(a), math.sin(a), 0))
        q = r * 0.68
        tube_cactus(m, [b + Vector((0, 0, h * z0)) + d * r * 0.4, b + Vector((0, 0, h * (z0 + 0.015))) + d * e * h * 0.62, b + Vector((0, 0, h * (z0 + 0.075))) + d * e * h * 0.97, b + Vector((0, 0, h * (z0 + 0.17))) + d * e * h * 1.03, b + Vector((0, 0, h * z1 - q)) + d * e * h], q, 10)
        bouts.append((b + Vector((0, 0, h * z1)) + d * e * h, q))
    if fleurs:
        for p, q in bouts:
            for k in range(6):
                a = k / 6 * math.tau + m.rnd.random()
                e = Vector((math.cos(a), math.sin(a), 0))
                fleurette(m, p + e * q * 0.5 - Vector((0, 0, q * 0.12)), e * 0.6 + Vector((0, 0, 1)), q * 0.36, ['#f0a3bd', '#f7dfe4', '#fff6ee'])
    return m.objet('cactus')


def boule_cactus(x, y, r, seed=1, pal=CACTUS, fl=('#d6336c', '#f06595', '#f783ac')):
    """Coussin de belle-mère : sphère côtelée, couronne de fleurs."""
    m = Masse(seed)
    n, nc = 9, 16
    def pt(k, j):
        b = (-0.2 + 1.2 * j / n) * math.pi / 2
        q = r * (1 if k % 2 == 0 else 0.84) * (1 - 0.06 * max(0, math.sin(b)) ** 6)
        a = k * math.pi / nc
        d = Vector((math.cos(a) * math.cos(b), math.sin(a) * math.cos(b), math.sin(b)))
        return Vector((x, y, r * 0.72)) + Vector((d.x * q, d.y * q, d.z * q * 0.92)), d
    for j in range(n):
        for k in range(2 * nc):
            q = [pt(k, j), pt(k + 1, j), pt(k + 1, j + 1), pt(k, j + 1)]
            g = (q[1][0] - q[0][0]).cross(q[3][0] - q[0][0])
            g = g.normalized() if g.length > 1e-9 else q[0][1]
            g = -g if g.dot(q[0][1]) < 0 else g
            m.poly([a[0] for a in q], m.teinte(pal, 0.3 + 0.5 * j / n), [(g * 0.6 + a[1] * 0.4).normalized() for a in q])
            if k % 2 == 0:
                for e in range(3):
                    p, d = pt(k, j + e / 3)
                    m.feuille(p + d * 0.005, d + m.alea() * 0.6, r * 0.05, lin('#f0dfa0'), d, 3)
    for k in range(9):
        a = k / 9 * math.tau
        fleurette(m, (x + math.cos(a) * r * 0.36, y + math.sin(a) * r * 0.36, r * 1.54), (math.cos(a) * 0.5, math.sin(a) * 0.5, 1), r * 0.17, list(fl))
    return m.objet('cactus')


def figuier(x, y, h, seed=1):
    """Figuier de Barbarie : raquettes empilées, fruits rouges au bord."""
    m = Masse(seed)
    rnd = m.rnd
    def raquette(p, d, az, r, niv):
        d = d.normalized()
        lat = Vector((math.cos(az), math.sin(az), 0)); lat = (lat - d * lat.dot(d)).normalized()
        nr = d.cross(lat)
        c = p + d * r * 1.05
        n = 16
        bord = [c + (lat * math.cos(k / n * math.tau) * 0.78 * (1 + 0.12 * math.sin(k / n * math.tau)) + d * math.sin(k / n * math.tau) * 1.12) * r for k in range(n)]
        col = m.teinte(['#3f7a4c', '#5c9a5a', '#83b56c'], 0.25 + 0.22 * niv + rnd.uniform(0, 0.2))
        for s in (-1, 1):
            som = c + nr * s * r * 0.17
            mid = [c + (q - c) * 0.72 + nr * s * r * 0.13 for q in bord]
            for k in range(n):
                k2 = (k + 1) % n
                e1, e2 = (bord[k] - c).normalized(), (bord[k2] - c).normalized()
                m.poly([mid[k], mid[k2], som], col, [(nr * s + e1 * 0.25).normalized(), (nr * s + e2 * 0.25).normalized(), nr * s])
                m.poly([bord[k], bord[k2], mid[k2], mid[k]], col * 0.95, [(nr * s * 0.5 + e1).normalized(), (nr * s * 0.5 + e2).normalized(), (nr * s + e2 * 0.25).normalized(), (nr * s + e1 * 0.25).normalized()])
            for _ in range(9):
                a, q = rnd.uniform(0, math.tau), rnd.uniform(0.1, 0.8)
                m.feuille(c + (lat * math.cos(a) * 0.72 + d * math.sin(a)) * r * q + nr * s * r * 0.17, nr * s + m.alea() * 0.4, r * 0.05, lin('#f3e8c4'), nr * s, 3)
        if niv < 2:
            for a in ([0.55, -0.6] if niv else [0.75, 0.0, -0.8]):
                if niv and rnd.random() < 0.2:
                    continue
                raquette(c + (d * math.cos(a) * 1.05 + lat * math.sin(a) * 0.8) * r, d * math.cos(a) + lat * math.sin(a) + Vector((0, 0, 0.35)), az + rnd.uniform(-0.9, 0.9), r * rnd.uniform(0.72, 0.86), niv + 1)
        else:
            for k in (3, 4, 5):
                if rnd.random() < 0.75:
                    q = bord[k]
                    m.coeur(q + (q - c).normalized() * r * 0.13, (r * 0.12, r * 0.12, r * 0.17), lin(rnd.choice(['#c2255c', '#d9480f', '#e03131'])), 8, 5)
    for k in range(3):
        a = k / 3 * math.pi + seed
        raquette(Vector((x + math.cos(a) * h * 0.13, y + math.sin(a) * h * 0.13, -0.03)), Vector((math.cos(a) * 0.35, math.sin(a) * 0.35, 1)), a + 0.4, h * 0.19, 0)
    return m.objet('figuier')


def agave(x, y, r, seed=1, pal=('#3f7468', '#5f9684', '#8db8a2')):
    m = Masse(seed)
    for k in range(26):
        t = k / 26
        a = k * 2.39996
        el = math.radians(12 + 68 * t)
        L = r * (1.0 - 0.35 * t) * m.rnd.uniform(0.92, 1.08)
        d = Vector((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el)))
        lat = Vector((-math.sin(a), math.cos(a), 0))
        nr = lat.cross(d) * -1
        nr = nr if nr.z > 0 else -nr
        b = Vector((x, y, 0.02 + 0.05 * t)); w = r * 0.105
        q1, q2 = b + d * L * 0.45 + nr * r * -0.03, b + d * L - Vector((0, 0, 0.0))
        c = m.teinte(list(pal), 0.2 + 0.6 * t)
        m.poly([b - lat * w * 0.6, q1 - lat * w, q1], c, (nr - lat * 0.5).normalized()); m.poly([b - lat * w * 0.6, q1, b], c, (nr - lat * 0.5).normalized())
        m.poly([b + lat * w * 0.6, b, q1], c * 0.9, (nr + lat * 0.5).normalized()); m.poly([b + lat * w * 0.6, q1, q1 + lat * w], c * 0.9, (nr + lat * 0.5).normalized())
        m.poly([q1 - lat * w, q2, q1], c, (nr - lat * 0.5).normalized()); m.poly([q1, q2, q1 + lat * w], c * 0.9, (nr + lat * 0.5).normalized())
        m.bouton(q2, r * 0.014, lin('#5b3a26'))
    return m.objet('agave')


def dattier(x, y, h, L=0.75, seed=1, dattes=True, penche=0.08, az=None, z=0.0, n=20):
    """Palmier dattier : stipe à écailles courbe, grandes palmes aux folioles fines, régimes de dattes."""
    m = Masse(seed)
    rnd = m.rnd
    a0 = math.radians(az) if az is not None else rnd.uniform(0, math.tau)
    axe = Vector((math.cos(a0), math.sin(a0), 0))
    P = [Vector((x, y, z - 0.02)) + axe * penche * h * (k / 16) ** 1.8 + Vector((0, 0, h * k / 16)) for k in range(17)]
    r0 = 0.045 + 0.022 * h
    ec = lin('#8a6844')
    m.branche([P[0], P[0] + Vector((0, 0, 0.05))], r0 * 1.7, r0 * 1.15, ec * 0.85, 10)
    for a, b in zip(P, P[1:]):  # écailles : cônes emboîtés
        m.branche([a, a.lerp(b, 0.62), b], r0 * 0.8, r0 * 1.12, ec * rnd.uniform(0.82, 1.12), 10)
    top = P[-1]
    m.coeur(top, (r0 * 1.3, r0 * 1.3, r0 * 1.7), lin('#7c6a3a'), 10, 6)
    def palme(a, el, l, vieux):
        dh = Vector((math.cos(a), math.sin(a), 0))
        chute = l * (0.62 + 0.25 * (1 - el))
        f = lambda t: top + (dh * math.cos(el) + Vector((0, 0, math.sin(el)))) * l * t - Vector((0, 0, chute * t ** 2.1)) + dh * 0.12 * l * t * t
        R = [f(k / 9) for k in range(10)]
        m.branche(R, 0.0105, 0.003, m.teinte(PALME, 0.75) if not vieux else lin('#a98a4c'), 5)
        lat0 = Vector((-math.sin(a), math.cos(a), 0))
        nf = 24
        for k in range(1, nf + 1):
            t = 0.1 + 0.9 * k / nf
            p = f(t); d = (f(min(1, t + 0.03)) - f(t - 0.03)).normalized()
            ll = l * 0.34 * math.sin(math.pi * min(1, 0.16 + 0.80 * t)) ** 0.7
            for s in (-1, 1):
                q = (lat0 * s * 0.85 + d * 0.62 - Vector((0, 0, 0.32 + 0.2 * rnd.random()))).normalized()
                e = d * 0.0105 * (l / 0.75)
                som = p + q * ll * rnd.uniform(0.9, 1.05)
                nr = (Vector((0, 0, 1)) + lat0 * s * 0.45 + dh * 0.25).normalized()
                c = m.teinte(PALME, 0.25 + 0.55 * rnd.random() + 0.2 * (el > 0.6)) if not vieux else m.teinte(['#94733a', '#b4934f', '#c6aa66'], rnd.random())
                mid = p.lerp(som, 0.45)
                m.poly([p - e, mid - e * 1.2, som, mid + e * 1.2, p + e], c, nr)
    for k in range(n):
        t = k / (n - 1)
        palme(k * 2.39996 + rnd.uniform(-0.15, 0.15), math.radians(80 - 88 * t ** 0.85), L * rnd.uniform(0.9, 1.05) * (0.8 + 0.2 * math.sin(math.pi * min(1, t + 0.15))), False)
    for k in range(4):
        palme(k * 1.7 + 0.6, math.radians(-28 - 14 * rnd.random()), L * 0.62, True)
    if dattes:
        for k in range(5):
            a = k / 5 * math.tau + a0
            dh = Vector((math.cos(a), math.sin(a), 0))
            b = top + dh * L * 0.27 - Vector((0, 0, L * 0.2))
            m.branche([top, top + dh * L * 0.2 + Vector((0, 0, 0.02)), b], 0.011, 0.007, lin('#d9a13c'), 5)
            for _ in range(34):
                q = m.alea()
                m.bouton(b + Vector((q.x * 0.075 * L, q.y * 0.075 * L, -L * 0.1 + q.z * L * 0.13)), 0.026 * L, m.teinte(DATTE, rnd.random()), 1.35)
    return m.objet('dattier')


def touffes_seches(pts, seed=1, h=0.16, pal=('#8f8a4a', '#b3a35a', '#cdbb74')):
    m = Masse(seed)
    for x, y in pts:
        for _ in range(16):
            m.tige(Vector((x + m.rnd.uniform(-0.025, 0.025), y + m.rnd.uniform(-0.025, 0.025), 0)), h * m.rnd.uniform(0.5, 1.1), m.teinte(list(pal), m.rnd.random()), 0.0065, h * 0.5 * m.rnd.random())
    return m.objet('touffes')


def pierre(x, y, s, seed=1, z=0.0, plat=0.7):
    """Bloc de grès aux strates visibles."""
    o = rocher((x, y, z), (s, s * 0.82, s * plat), seed=seed, sub=3, rugo=0.05)
    for v in o.data.vertices:
        v.co *= 1 + 0.3 * bruit.noise(v.co * 1.3 + Vector((seed * 2.3, 0, 0)))
    o.data.materials.clear(); o.data.materials.append(mat_gres())
    return o


# ---------- Habitants ----------
def dromadaire(x, y, rz=0.0, s=0.62, z=0.0, tapis_=('#b8323a', '#e8b04a', '#2c6e8f'), charge=True, assis=False, seed=1, peau='#c79763', cavalier=None):
    """Dromadaire tourné vers +x avant rotation, tapis de selle rayé à pompons."""
    m = Masse(seed)
    c, f, cl = lin(peau), lin(peau) * 0.78, lin('#e6c79a')
    dz = -0.36 if assis else 0.0
    V = lambda a, b, h: Vector((a, b, h + dz))
    m.coeur(V(0, 0, 0.57), (0.25, 0.118, 0.13), c, 16, 9)
    m.coeur(V(0.17, 0, 0.575), (0.115, 0.108, 0.135), c, 14, 8)
    m.coeur(V(-0.18, 0, 0.565), (0.115, 0.105, 0.125), c, 14, 8)
    m.coeur(V(-0.02, 0, 0.715), (0.125, 0.08, 0.135), c * 0.93, 14, 9)
    m.coeur(V(-0.03, 0, 0.8), (0.062, 0.05, 0.065), f, 10, 6)
    if assis:
        for px in (0.17, -0.16):
            for sy in (-1, 1):
                m.branche([(px, sy * 0.09, 0.14), (px + 0.09, sy * 0.115, 0.045), (px - 0.05, sy * 0.115, 0.03)], 0.042, 0.026, f, 8)
                m.coeur((px + 0.1, sy * 0.115, 0.045), (0.034, 0.03, 0.034), f, 8, 6)
    else:
        for px, pas_ in ((0.185, 0.035), (-0.195, -0.03)):
            for sy in (-1, 1):
                a = pas_ * sy
                m.branche([(px, sy * 0.062, 0.55), (px + 0.005, sy * 0.066, 0.4), (px + a * 0.6, sy * 0.066, 0.29)], 0.056, 0.027, c, 9)
                m.coeur((px + a * 0.6, sy * 0.066, 0.29), (0.03, 0.028, 0.032), c * 0.95, 8, 6)
                m.branche([(px + a * 0.6, sy * 0.066, 0.29), (px + a, sy * 0.066, 0.12), (px + a * 1.2, sy * 0.066, 0.02)], 0.024, 0.019, f, 8)
                m.coeur((px + a * 1.2 + 0.012, sy * 0.066, 0.016), (0.036, 0.029, 0.018), f * 0.85, 9, 5)
    K = courbe3([V(0.22, 0, 0.6), V(0.31, 0, 0.555), V(0.4, 0, 0.62), V(0.435, 0, 0.74), V(0.45, 0, 0.84)], 0.03)
    n = len(K)
    for i in range(n - 1):
        r = 0.078 * (1 - i / n) + 0.038 * i / n
        m.branche([K[i], K[i + 1]], r, r * 0.985, c, 11)
    m.coeur(V(0.485, 0, 0.865), (0.072, 0.041, 0.042), c, 12, 8)
    m.coeur(V(0.548, 0, 0.845), (0.043, 0.032, 0.03), cl, 10, 7)
    m.coeur(V(0.578, 0, 0.853), (0.009, 0.02, 0.008), lin('#5a3b2a'), 8, 5)
    for sy in (-1, 1):
        m.feuille(V(0.44, sy * 0.042, 0.905), Vector((0.5, sy * 0.4, 0.3)), 0.021, f, None, 6)
        m.coeur(V(0.505, sy * 0.036, 0.884), (0.0095, 0.007, 0.0095), lin('#1d130e'), 7, 5)
    m.branche([V(-0.285, 0, 0.6), V(-0.32, 0, 0.5), V(-0.315, 0, 0.38)], 0.015, 0.01, f, 6)
    m.coeur(V(-0.315, 0, 0.36), (0.018, 0.018, 0.032), lin('#4b3020'), 7, 5)
    # tapis de selle : épouse la bosse, rayures, bord à pompons
    def P(u, v):
        X = (u - 0.5) * 0.3 - 0.02
        a = (v - 0.5) * 2 * math.radians(112)
        b = math.exp(-((X + 0.02) / 0.115) ** 2)
        y_ = 0.137 * math.sin(max(-1.57, min(1.57, a)))
        zz = 0.575 + 0.142 * math.cos(min(1.57, abs(a))) + 0.15 * b * max(0, math.cos(min(1.57, abs(a)))) ** 1.6 - max(0, abs(a) - 1.57) * 0.16
        return V(X, y_, zz)
    ray = lambda u, v: tapis_[1] if min(u, 1 - u) < 0.09 or min(v, 1 - v) < 0.05 else tapis_[[0, 2, 0, 1, 0, 2, 0][int(abs(v - 0.5) * 2 * 6.99)]] if abs((u * 7) % 1 - 0.5) > 0.16 or int(abs(v - 0.5) * 14) % 2 else tapis_[1]
    nappe(P, 14, 40, ray, m, vers=V(0, 0, 0.45))
    for k in range(9):
        for v in (0, 1):
            p = P(k / 8, v)
            m.coeur(p - Vector((0, 0, 0.013)), (0.009, 0.009, 0.013), lin(tapis_[(k + 1) % 3]), 6, 4)
    # licol
    lic = lin(tapis_[0])
    for q in (0.535, 0.462):
        an = [V(q, math.cos(t) * 0.0405, 0.857 + math.sin(t) * 0.042) for t in [k / 10 * math.tau for k in range(11)]]
        m.branche(an, 0.0055, 0.0055, lic, 5)
    o = [m.objet('dromadaire')]
    if charge:
        for sy in (-1, 1):
            q = sphere(0.085, V(-0.02, sy * 0.175, 0.56), mat('#a9743f' if sy > 0 else '#8d6b45', 0.95), (1.15, 0.62, 1.0), 14); o.append(q)
            t = cyl(0.03, 0.03, V(-0.02, sy * 0.175, 0.645), mat('#e8d5ae', 0.9), n=10); o.append(t)
        for k, cc in enumerate(('#2c6e8f', '#e8b04a', '#b8323a')):
            t = cyl(0.034, 0.27, V(-0.1 + 0.075 * k, 0, 0.885 - 0.012 * abs(k - 1)), mat(cc, 0.9), n=12, rot=(math.radians(90), 0, 0)); o.append(t)
    if cavalier:
        o += nomade(-0.02, 0, *cavalier, s=0.5, z=0.8 + dz, assis=True)
    return groupe(o, x, y, z, rz, s)


def nomade(x, y, robe='#2b5fa3', turban='#f2ead8', s=0.36, z=0.0, rz=0.0, assis=False, ceinture=None):
    """Habitant du désert : longue robe, turban ; tourné vers -y."""
    H = 0.42 if assis else 0.78
    o = [cyl(0.2 if assis else 0.17, H, (0, 0, 0), mat(robe, 0.85), n=14, r2=0.082)]
    if ceinture:
        o.append(cyl(0.128, 0.05, (0, 0, H * 0.5), mat(ceinture, 0.8), n=14, r2=0.122))
    o.append(sphere(0.092, (0, -0.005, H + 0.085), mat('#b97d50', 0.6), n=14))
    o.append(sphere(0.108, (0, 0.012, H + 0.128), mat(turban, 0.9), (1, 1, 0.66), 14))
    bpy.ops.mesh.primitive_torus_add(major_radius=0.084, minor_radius=0.032, major_segments=16, minor_segments=8, location=(0, 0.008, H + 0.112))
    o.append(_fini(bpy.context.active_object, mat(turban, 0.9), True))
    o.append(pave((0.07, 0.03, 0.17), (0.03, 0.1, H + 0.02), mat(turban, 0.9)))
    c = Charpente()
    for k in (-1, 1):
        c.poutre((k * 0.085, 0, H - 0.05), (k * 0.135, -0.05, H - 0.32), 0.05)
    o.append(c.objet('bras', mat(robe, 0.85)))
    for k in (-1, 1):
        o.append(sphere(0.027, (k * 0.137, -0.052, H - 0.335), mat('#b97d50', 0.6), n=8))
    return groupe(o, x, y, z, rz, s)


def fennec(x, y, rz=0.0, s=1.0, seed=1, assis=False):
    """Petit renard des sables aux grandes oreilles, tourné vers +x."""
    m = Masse(seed)
    c, cl = lin('#dba768'), lin('#f6e6cb')
    if assis:
        m.coeur((0, 0, 0.085), (0.06, 0.05, 0.085), c, 12, 8); m.coeur((0.03, 0, 0.09), (0.04, 0.036, 0.065), cl, 10, 7)
        for sy in (-1, 1):
            m.branche([(0.045, sy * 0.022, 0.1), (0.055, sy * 0.022, 0)], 0.013, 0.01, c, 6)
        t = Vector((0.045, 0, 0.2))
    else:
        m.coeur((0, 0, 0.105), (0.095, 0.045, 0.045), c, 12, 8)
        for px in (0.06, -0.06):
            for sy in (-1, 1):
                m.branche([(px, sy * 0.025, 0.1), (px + 0.005, sy * 0.025, 0)], 0.014, 0.009, c * 0.9, 6)
        t = Vector((0.115, 0, 0.17))
    m.coeur(t, (0.042, 0.042, 0.036), c, 12, 8)
    m.coeur(t + Vector((0.035, 0, -0.01)), (0.03, 0.019, 0.015), cl, 9, 6)
    m.coeur(t + Vector((0.064, 0, -0.006)), (0.007, 0.007, 0.007), lin('#231815'), 6, 4)
    for sy in (-1, 1):
        m.coeur(t + Vector((0.032, sy * 0.021, 0.01)), (0.006, 0.006, 0.0075), lin('#1d130e'), 6, 4)
        b = t + Vector((-0.004, sy * 0.022, 0.024))
        som = b + Vector((-0.012, sy * 0.045, 0.105))
        for q, cc, d in ((0.024, c, 0.0), (0.015, lin('#efc7a6'), 0.004)):
            e = Vector((0.0, 1, 0)) * q
            m.poly([b - e + Vector((d, 0, 0)), b.lerp(som, 0.5) - e * 1.15 + Vector((d, 0, 0)), som.lerp(b, 0 if d == 0 else 0.15) + Vector((d, 0, 0)), b.lerp(som, 0.5) + e * 1.15 + Vector((d, 0, 0)), b + e + Vector((d, 0, 0))], cc, Vector((0.9, sy * 0.2, 0.4)).normalized())
    q0 = Vector((-0.05, 0, 0.03)) if assis else Vector((-0.09, 0, 0.11))
    K = [q0, q0 + Vector((-0.06, 0.02, -0.005)), q0 + Vector((-0.11, 0.05, 0.02))]
    m.branche(K, 0.015, 0.027, c, 8); m.coeur(K[2] + Vector((-0.015, 0.012, 0.007)), (0.034, 0.029, 0.027), lin('#6a4527'), 9, 6)
    return groupe([m.objet('fennec')], x, y, 0, rz, s)


# ---------- Objets ----------
def tapis(x, y, w, d, rz=0.0, cols=('#a3262f', '#e9c27a', '#1f4e6b'), z=0.012, seed=1, retombe=0.0):
    """Tapis tissé : bordure, losanges, franges."""
    nu, nv = 30, max(12, int(30 * d / w))
    def coul(u, v):
        i, j = u * w, v * d
        b = min(i, w - i, j, d - j)
        if b < 0.022: return cols[0]
        if b < 0.04: return cols[1]
        if b < 0.055: return cols[2]
        p = 0.17
        a, e = abs(((i - w / 2) / p + 0.5) % 1 - 0.5) * 2, abs(((j - d / 2) / p + 0.5) % 1 - 0.5) * 2
        q = a + e
        return cols[1] if 0.55 < q < 0.85 else cols[2] if q <= 0.32 else cols[0]
    o = [nappe(lambda u, v: Vector(((u - 0.5) * w, (v - 0.5) * d, 0)), nu, nv, coul, nom='tapis'), pave((w, d, 0.008), (0, 0, -0.0045), mat(cols[0], 0.95))]
    c = Charpente()
    for k in range(int(w / 0.022)):
        for s in (-1, 1):
            c.poutre((-w / 2 + 0.011 + k * 0.022, s * d / 2, -0.004), (-w / 2 + 0.011 + k * 0.022, s * (d / 2 + 0.03), -0.006), 0.007)
    o.append(c.objet('franges', mat('#efe2c4', 0.95)))
    return groupe(o, x, y, z, rz)


def jarre(x, y, h, c='#b5673a', z=0.0, bande='#e9c79a'):
    q = [(0.2, 0), (0.33, 0.12), (0.41, 0.36), (0.38, 0.6), (0.24, 0.8), (0.17, 0.88), (0.19, 0.95), (0.235, 1.0), (0.19, 0.995), (0.14, 0.9)]
    o = [tournage([(r * h, k * h) for r, k in q], mat(c, 0.85), (x, y, z), 20, 'jarre')]
    if bande:
        o.append(tournage([(0.413 * h, 0.4 * h), (0.408 * h, 0.5 * h), (0.38 * h, 0.5 * h), (0.38 * h, 0.4 * h)], mat(bande, 0.9), (x, y, z), 20, 'bande'))
    return o


def panier(x, y, r, contenu, z=0.0, cone=True, seed=1):
    """Panier tressé rempli d'épices (cône) ou de fruits."""
    o = [tournage([(r * 0.8, 0), (r, r * 0.75), (r * 1.04, r * 0.8), (r * 0.93, r * 0.8), (r * 0.9, r * 0.6)], mat('#b98a50', 0.95), (x, y, z), 18, 'panier'),
         tournage([(r * 0.82, r * 0.02), (r * 0.985, r * 0.42), (r * 0.99, r * 0.5), (r * 0.9, r * 0.5)], mat('#8f6332', 0.95), (x, y, z + 0.002), 18, 'tresse')]
    if cone:
        o.append(cyl(r * 0.92, r * 1.05, (x, y, z + r * 0.7), mat(contenu, 1.0), n=20, r2=0.004))
    else:
        rnd = random.Random(seed)
        for k in range(13):
            a, d = rnd.uniform(0, 6.3), rnd.random() ** 0.6 * r * 0.72
            o.append(sphere(r * 0.24, (x + math.cos(a) * d, y + math.sin(a) * d, z + r * (0.9 - 0.25 * d / r)), mat(contenu, 0.6), n=10))
    return o


def lanterne(x, y, z, c='#c98a2b', s=1.0, chaine=0.0):
    """Lanterne marocaine en laiton ajouré (z = bas)."""
    laiton = mat(c, 0.35, 0.6)
    o = [tournage([(0.02 * s, 0), (0.045 * s, 0.012 * s), (0.045 * s, 0.02 * s)], laiton, (x, y, z), 8, 'socle', False),
         nomme(cyl(0.037 * s, 0.075 * s, (x, y, z + 0.02 * s), mat('#ffcf78', 0.5, 0, 1.1), n=8, r2=0.044 * s, lisse=False), 'lantern-maroc'),
         tournage([(0.055 * s, 0.095 * s), (0.045 * s, 0.112 * s), (0.02 * s, 0.14 * s), (0.008 * s, 0.17 * s)], laiton, (x, y, z), 8, 'dome', False)]
    b = Charpente()
    for k in range(8):
        a = (k + 0.5) / 8 * math.tau
        e = Vector((math.cos(a), math.sin(a), 0))
        b.poutre(Vector((x, y, z + 0.018 * s)) + e * 0.0385 * s, Vector((x, y, z + 0.097 * s)) + e * 0.046 * s, 0.006 * s)
    if chaine:
        b.poutre((x, y, z + 0.165 * s), (x, y, z + 0.165 * s + chaine), 0.006)
    o.append(b.objet('cage', laiton))
    return o


def pied_lanterne(x, y, h=0.62, rz=0.0):
    """Potence en bois à lanterne suspendue : le lampadaire du désert."""
    a = math.radians(rz)
    e = Vector((math.cos(a), math.sin(a), 0))
    b = Charpente()
    p = Vector((x, y, 0))
    b.poutre(p, p + Vector((0, 0, h)), 0.034); b.poutre(p + Vector((0, 0, h - 0.03)) - e * 0.03, p + Vector((0, 0, h - 0.01)) + e * 0.17, 0.024); b.poutre(p + Vector((0, 0, h - 0.14)), p + Vector((0, 0, h - 0.03)) + e * 0.1, 0.016)
    b.objet('potence', mat('#7a4f2e', 0.85))
    q = p + e * 0.14
    lanterne(q.x, q.y, h - 0.235, s=1.0, chaine=0.05)
    pierre(x + 0.03, y - 0.02, 0.05, int(x * 50) + 3)


def coussin_sol(x, y, c, c2, s=0.13, z=0.02, rz=0):
    o = boite('coussin', (s, s, s * 0.42), (x, y, z + s * 0.21), c)
    o.data.materials.clear(); o.data.materials.append(mat(c, 0.9))
    b = o.modifiers.new('bord', 'BEVEL'); b.width = s * 0.17; b.segments = 4
    for p in o.data.polygons:
        p.use_smooth = True
    o.rotation_euler = (0, 0, math.radians(rz))
    return [o, sphere(s * 0.07, (x, y, z + s * 0.43), mat(c2, 0.8), n=8)]


def theiere(x, y, z, s=1.0):
    l = mat('#d8b25a', 0.25, 0.75)
    tournage([(0.022 * s, 0), (0.036 * s, 0.018 * s), (0.034 * s, 0.04 * s), (0.016 * s, 0.058 * s), (0.019 * s, 0.062 * s), (0.004 * s, 0.085 * s)], l, (x, y, z), 14, 'theiere')
    b = Charpente(); b.polyligne([Vector((x + 0.03 * s, y, z + 0.022 * s)), Vector((x + 0.052 * s, y, z + 0.04 * s)), Vector((x + 0.06 * s, y, z + 0.062 * s))], 0.009 * s)
    b.polyligne([Vector((x - 0.03 * s, y, z + 0.018 * s)), Vector((x - 0.052 * s, y, z + 0.03 * s)), Vector((x - 0.046 * s, y, z + 0.052 * s)), Vector((x - 0.02 * s, y, z + 0.05 * s))], 0.007 * s); b.objet('anse', l)


def colonne_roche(x, y, rayon, H, seed=1, nth=84, nz=76, sx=1.0, sy=1.0):
    """Tour de grès : rayon(z / H) → strates en saillie, faces creusées par le vent. Renvoie (objet, rayon(angle, z))."""
    def R(a, z):
        c, s = math.cos(a), math.sin(a)
        k = 1 + 0.26 * bruit.noise(Vector((c * 1.1 + seed * 3.1, s * 1.1, z * 0.7))) + 0.12 * bruit.noise(Vector((c * 3.2, s * 3.2 + seed, z * 1.6)))
        st = bruit.noise(Vector((seed * 1.7, 0.25 * c, z * 7.5))) + 0.6 * bruit.noise(Vector((0.3 * s, seed * 2.9, z * 17)))
        return rayon(z / H) * k + 0.055 * max(-0.6, min(0.6, st * 1.9))
    v, f = [], []
    for j in range(nz + 1):
        z = H * j / nz
        for i in range(nth):
            a = i / nth * math.tau
            r = max(0.02, R(a, z))
            v.append((x + math.cos(a) * r * sx, y + math.sin(a) * r * sy, z - 0.02 + (0.05 * bruit.noise(Vector((math.cos(a) * 2, math.sin(a) * 2, seed))) if j == nz else 0)))
    for j in range(nz):
        for i in range(nth):
            q = (j * nth + i, j * nth + (i + 1) % nth, (j + 1) * nth + (i + 1) % nth, (j + 1) * nth + i)
            f += [q[:3], (q[0], q[2], q[3])]
    for e, (k, dz) in enumerate(((0.72, 0.035), (0.38, 0.05))):  # sommet légèrement bombé
        b = len(v)
        for i in range(nth):
            p = v[nz * nth + i]
            v.append((x + (p[0] - x) * k, y + (p[1] - y) * k, p[2] + dz + 0.02 * bruit.noise(Vector((p[0] * 5 * k, p[1] * 5 * k, seed)))))
        a = b - nth
        for i in range(nth):
            f.append((a + i, a + (i + 1) % nth, b + (i + 1) % nth, b + i))
    f.append(tuple(len(v) - nth + i for i in range(nth)))
    return maille(v, f, mat_gres(), 'tour-gres'), (lambda a, z: Vector((x + math.cos(a) * R(a, z) * sx, y + math.sin(a) * R(a, z) * sy, z)))


# ---------- Propositions, une case ----------
def d_cactus():
    chemin([(0.15, -0.6), (0.0, -0.95), (0.08, -1.25), (0.0, -1.5)], larg=0.26, seed=1)
    relief(lambda x, y: 0.1 * math.exp(-((x + 0.15) ** 2 + (y - 0.35) ** 2) / 0.4), seed=1)
    saguaro(-0.12, 0.35, 2.05, 0.155, [(8, 0.36, 0.215, 0.74), (190, 0.47, 0.2, 0.88), (285, 0.29, 0.17, 0.55)], 2)
    saguaro(0.92, 0.92, 1.3, 0.115, [(210, 0.42, 0.2, 0.82), (30, 0.55, 0.17, 0.85)], 3)
    saguaro(-1.05, 0.95, 0.85, 0.095, [(330, 0.42, 0.2, 0.78)], 4)
    figuier(0.88, -0.32, 0.95, 5)
    boule_cactus(-0.78, -0.42, 0.185, 6); boule_cactus(-1.05, -0.28, 0.125, 7, fl=('#f08c00', '#fab005', '#ffd43b')); boule_cactus(-0.82, -0.72, 0.105, 8)
    agave(-1.05, 0.3, 0.33, 9); agave(0.52, -0.98, 0.24, 10)
    for i, (x, y, s) in enumerate(((0.35, 0.95, 0.22), (0.55, 1.08, 0.14), (-0.6, 1.15, 0.17), (1.15, -0.95, 0.15), (-0.45, -1.08, 0.12))):
        pierre(x, y, s, 11 + i)
    touffes_seches([(0.45, 0.2), (-0.55, 0.75), (1.2, 0.35), (-1.2, -0.95), (0.85, -1.15)], 17)
    fennec(0.4, -0.35, 215, 1.35, 18); fennec(-0.4, -0.62, -20, 1.1, 19, True)


def d_palmeraie():
    chemin([(0.1, -0.3), (-0.05, -0.75), (0.06, -1.2), (0.0, -1.5)], larg=0.28, seed=21)
    relief(lambda x, y: 0.05 * math.exp(-(((x + 0.1) / 1.0) ** 2 + ((y - 0.45) / 0.65) ** 2) ** 2) - 0.012, seed=3, theme='herbe')
    for i, (x, y, h, L, az) in enumerate(((-0.1, 0.55, 1.95, 0.72, 120), (0.72, 0.72, 1.5, 0.64, 20), (-0.85, 0.75, 1.6, 0.62, 200), (0.95, -0.35, 1.05, 0.52, -30), (-0.98, -0.42, 0.85, 0.48, 210))):
        dattier(x, y, h, L, 22 + i, True, 0.1, az)
    # échelle et cueilleur
    e = Charpente()
    for s in (-0.055, 0.055):
        e.poutre((0.12 + s, 0.12, 0), (-0.02 + s, 0.42, 1.12), 0.02)
    for k in range(8):
        t = (k + 0.6) / 8.4
        e.poutre((0.065 - 0.14 * t, 0.12 + 0.3 * t, 1.12 * t), (0.175 - 0.14 * t, 0.12 + 0.3 * t, 1.12 * t), 0.015)
    e.objet('echelle', mat('#9a6a3c', 0.85))
    nomade(0.02, 0.24, '#e4d9c0', '#b8323a', 0.34, 0.58)
    nomade(-0.42, -0.35, '#2f6f8f', '#f2ead8', 0.36, 0, 60)
    panier(-0.28, -0.52, 0.1, DATTE[1], 0, False, 31); panier(-0.5, -0.62, 0.085, DATTE[2], 0, False, 32); panier(0.42, 0.02, 0.095, DATTE[1], 0, False, 33)
    tapis(-0.55, -0.95, 0.62, 0.42, 8, seed=34); panier(-0.42, -0.95, 0.075, '#d9480f', 0.02, False, 35); jarre(-0.72, -0.92, 0.2, z=0.02)
    touffes_seches([(0.35, 0.6), (-0.45, 0.85), (0.6, 0.35), (-0.6, 0.3), (0.2, 0.95), (-1.05, 0.35), (1.05, 0.25)], 36, 0.15, ('#4f7d34', '#6d9a40', '#97b85a'))
    pied_lanterne(0.55, -1.0, 0.6, 180)
    pierre(1.12, 0.95, 0.15, 37); pierre(1.15, -1.05, 0.12, 38)


def d_tente():
    chemin([(0.0, -0.5), (0.1, -0.95), (0.0, -1.5)], larg=0.3, seed=41)
    relief(lambda x, y: 0.11 * math.exp(-((y - 1.15) / 0.22) ** 2) * doux((1.35 - abs(x)) / 0.4), seed=5)
    W = 1.05
    pieux = [-1.0, -0.36, 0.36, 1.0]
    def toit(u, v):
        x = (u - 0.5) * 2 * W
        # profil : bord avant tenu par des mâts, faîte, puis descente jusqu'au sol derrière
        y = -0.42 + 1.42 * v
        s = 0.62 + 0.42 * math.sin(min(1, v / 0.42) * math.pi / 2) if v < 0.42 else 1.04 - 0.98 * ((v - 0.42) / 0.58) ** 1.25
        d = min(abs(x - p) for p in pieux)
        creux = 0.09 * math.sin(min(1, d / 0.34) * math.pi / 2) ** 2 * (1.25 - v)
        bout = doux((abs(x) - 0.62) / 0.5)
        return Vector((x * (1 + 0.1 * v * bout), y, max(0.02, s - creux - 0.34 * bout * s)))
    BA = ['#33241c', '#e8d8b6', '#33241c', '#a3312f', '#33241c', '#e8d8b6', '#6b4a33']
    def raies(u, v):
        k = u * 21
        return BA[int(k) % 7] if int(k) % 7 != 3 or int(v * 60) % 3 else '#e9b44c'
    nappe(toit, 63, 40, raies, nom='toile-tente')
    m = Masse(42)  # frange du bord avant et des côtés
    for k in range(90):
        p = toit(k / 89, 0)
        m.poly([p + Vector((-0.009, -0.002, 0.002)), p + Vector((0.009, -0.002, 0.002)), p + Vector((0, -0.006, -0.05))], lin(BA[(k // 4) % 7] if (k // 4) % 7 != 3 else '#e9b44c'), Vector((0, -1, 0.2)).normalized())
    m.objet('frange')
    b = Charpente()
    for p in pieux:
        q = toit((p / W + 1) / 2, 0)
        b.poutre((q.x, q.y, 0), (q.x, q.y, q.z + 0.05), 0.026)
        if abs(p) < 0.9:
            q = toit((p / W + 1) / 2, 0.42); b.poutre((q.x, q.y, 0), (q.x, q.y, q.z), 0.028)
    b.objet('mats', mat('#7a4f2e', 0.85))
    c = Charpente()
    for p, dx in ((-1.0, -0.22), (-0.36, -0.06), (0.36, 0.06), (1.0, 0.22)):
        q = toit((p / W + 1) / 2, 0)
        c.poutre(q + Vector((0, 0, 0.03)), (q.x + dx, q.y - 0.42, 0.02), 0.009)
        cyl(0.012, 0.09, (q.x + dx, q.y - 0.42, 0), mat('#7a4f2e', 0.85), n=6)
    c.objet('cordes', mat('#d9c39a', 0.9))
    # intérieur : tapis, coussins, table à thé
    tapis(0.0, 0.05, 1.5, 0.8, 0, seed=43); tapis(0.0, -0.62, 0.62, 0.42, 3, ('#1f5f6b', '#e9c27a', '#a3262f'), 0.016)
    for x, y, a, e, r in ((-0.55, 0.2, '#b8323a', '#e9b44c', 10), (-0.38, 0.3, '#1f5f6b', '#e9c27a', -8), (0.5, 0.25, '#e09f3e', '#a3262f', 15), (0.62, 0.05, '#7a3b69', '#e9c27a', -20), (-0.62, -0.05, '#e09f3e', '#a3262f', 25)):
        coussin_sol(x, y, a, e, 0.17, 0.018, r)
    cyl(0.15, 0.07, (0.02, -0.02, 0.018), mat('#8a5a33', 0.7), n=20); cyl(0.16, 0.012, (0.02, -0.02, 0.088), mat('#d8b25a', 0.3, 0.6), n=24)
    theiere(0.0, 0.0, 0.1, 1.15)
    for k in range(4):
        a = k * 1.1 + 3.4
        cyl(0.011, 0.028, (0.02 + math.cos(a) * 0.1, -0.02 + math.sin(a) * 0.1, 0.1), mat(['#2f9e8f', '#d6336c', '#e9b44c', '#3b6fb5'][k], 0.3), n=8)
    nomade(-0.28, -0.05, '#2b5fa3', '#f2ead8', 0.38, 0.02, 60, True); nomade(0.33, 0.0, '#e8dcc2', '#b8323a', 0.38, 0.02, -60, True)
    lanterne(-0.36, -0.36, 0.42, chaine=0.05); lanterne(0.36, -0.36, 0.42, chaine=0.05)
    # feu de camp
    for k in range(9):
        a = k / 9 * math.tau
        pierre(-0.72 + math.cos(a) * 0.115, -0.92 + math.sin(a) * 0.115, 0.04, 44 + k)
    f = Charpente()
    for k in range(5):
        a = k / 5 * math.tau
        f.poutre((-0.72 + math.cos(a) * 0.09, -0.92 + math.sin(a) * 0.09, 0.015), (-0.72, -0.92, 0.1), 0.02)
    f.objet('buches', mat('#4a2e1e', 0.95))
    nomme(cyl(0.05, 0.15, (-0.72, -0.92, 0.03), mat('#ff8a24', 0.6, 0, 1.6), n=7, r2=0.004, lisse=False), 'lantern-feu')
    dromadaire(0.92, -0.82, 205, 0.68, assis=True, charge=False, seed=54)
    jarre(-1.08, -0.38, 0.25); jarre(-1.18, -0.55, 0.18, '#8f4f30')
    agave(1.18, 1.05, 0.2, 55); touffes_seches([(-1.2, 1.1), (1.2, 0.3), (-1.15, 0.5)], 56)


def d_puits():
    chemin([(0.0, -0.35), (0.1, -0.85), (0.0, -1.5)], larg=0.3, seed=61)
    relief(lambda x, y: 0.09 * math.exp(-(((x - 0.75) / 0.6) ** 2 + ((y - 1.0) / 0.3) ** 2)), lambda x, y: math.hypot(x, y - 0.25) - 0.72, seed=7)
    pav = mat_pierre('DallesPuits', '#d9bd8c', '#a3835a', (0.17, 0.09))
    cyl(0.7, 0.035, (0, 0.25, 0), mat_bruitee('SolPuits', '#c9a878', '#dfc496', 9), n=40)
    # margelle : rangs de pierres posées une à une
    M = Maconnerie(); rnd = random.Random(62)
    for r in range(4):
        n = 15
        for k in range(n):
            a = (k + 0.5 * (r % 2)) / n * math.tau
            M.bloc((math.cos(a) * 0.36, 0.25 + math.sin(a) * 0.36, 0.035 + 0.085 * (r + 0.5)), a + math.pi / 2, 0.138 + rnd.uniform(-0.006, 0.006), 0.12 + rnd.uniform(0, 0.02), 0.078)
    M.objet('margelle', mat_bruitee('PierrePuits', '#c39a68', '#e3c493', 5, 0.5))
    cyl(0.305, 0.25, (0, 0.25, 0.03), mat('#3a2a1c', 1), n=24)
    tournage([(0.3, 0.3), (0.31, 0.37), (0.46, 0.37), (0.46, 0.415), (0.3, 0.415), (0.3, 0.2)], mat_bruitee('Chapeau', '#d8b88a', '#ecd2a6', 7), (0, 0.25, 0), 32, 'couronne', False, False)
    cyl(0.305, 0.004, (0, 0.25, 0.335), mat_eau(), n=24)
    # portique, treuil et toit de palmes
    b = Charpente()
    for s in (-1, 1):
        b.poutre((s * 0.5, 0.25, 0), (s * 0.44, 0.25, 1.12), 0.06)
        b.poutre((s * 0.47, 0.25, 0.75), (s * 0.3, 0.25, 0.98), 0.03)
        for t in (-1, 1):
            b.poutre((s * 0.45, 0.25, 0.92), (s * 0.45, 0.25 + t * 0.36, 0.97), 0.03)
    b.poutre((-0.62, 0.25, 1.12), (0.62, 0.25, 1.12), 0.05)
    b.objet('portique', mat('#7a4f2e', 0.85))
    cyl(0.05, 0.8, (0, 0.25, 0.68), mat('#9a6a3c', 0.85), n=12, rot=(0, math.radians(90), 0))
    q = Charpente(); q.polyligne([Vector((0.47, 0.25, 0.68)), Vector((0.56, 0.25, 0.68)), Vector((0.56, 0.17, 0.78)), Vector((0.66, 0.17, 0.78))], 0.022); q.objet('manivelle', mat('#4a4038', 0.5, 0.4))
    r = Masse(63)
    for k in range(7):
        an = [Vector((-0.075 + 0.025 * k, 0.25 + math.cos(t) * 0.057, 0.68 + math.sin(t) * 0.057)) for t in [i / 12 * math.tau for i in range(13)]]
        r.branche(an, 0.012, 0.012, lin('#cdb283'), 5)
    r.branche([(0.02, 0.19, 0.68), (0.02, 0.19, 0.54)], 0.009, 0.009, lin('#cdb283'), 6); r.objet('corde')
    tournage([(0.055, 0.42), (0.075, 0.54), (0.062, 0.54), (0.05, 0.44)], mat('#9a6a3c', 0.8), (0.02, 0.19, 0), 14, 'seau')
    m = Masse(64)
    for s in (-1, 1):
        for rang in range(6):
            for k in range(56):
                t = rang / 6
                x = -0.62 + 1.24 * (k + m.rnd.random()) / 56
                p = Vector((x, 0.25 + s * (0.03 + 0.4 * t), 1.2 - 0.3 * t))
                d = Vector((m.rnd.uniform(-0.14, 0.14), s * 0.8, -0.62)).normalized()
                e = Vector((0.013, 0, 0))
                L = 0.17 * m.rnd.uniform(0.85, 1.25)
                m.poly([p - e, p + e, p + d * L + e * 0.3, p + d * L - e * 0.3], m.teinte(['#94713a', '#b8954f', '#d3b56e'], m.rnd.random()), Vector((0, s * 0.6, 0.8)))
    m.branche([(-0.64, 0.25, 1.205), (0.64, 0.25, 1.205)], 0.035, 0.035, lin('#a5803f'), 8); m.objet('palmes')
    # abreuvoir et dromadaire
    for dx, dy, w, d in ((0, -0.11, 0.6, 0.05), (0, 0.11, 0.6, 0.05), (-0.29, 0, 0.05, 0.22), (0.29, 0, 0.05, 0.22)):
        pave((d, w, 0.15), (0.72 + dy, -0.35 + dx, 0.075), pav)
    forme_plane([(0.63, -0.62), (0.81, -0.62), (0.81, -0.08), (0.63, -0.08)], 0.115, mat_eau(), 'eau-abreuvoir')
    dromadaire(1.08, 0.35, -112, 0.72, seed=65)
    nomade(-0.52, -0.22, '#8f2f4a', '#e9b44c', 0.38, 0.0, 130); nomade(-0.85, -0.78, '#2b5fa3', '#f2ead8', 0.38, 0, 20)
    jarre(-0.62, 0.0, 0.26, z=0.03); jarre(-0.78, 0.12, 0.2, '#8f4f30', 0.0); jarre(-0.62, -0.72, 0.22, '#c67d4c')
    dattier(-0.98, 0.92, 1.5, 0.58, 66, True, 0.1, 150)
    boule_cactus(1.12, -1.05, 0.11, 67); pierre(-1.15, 0.25, 0.13, 68); pierre(0.3, 1.2, 0.16, 69); agave(0.68, 1.15, 0.2, 70)
    touffes_seches([(-1.2, -0.3), (0.45, -1.1), (1.2, 0.95)], 71)


def d_maison():
    chemin([(-0.22, -0.28), (-0.1, -0.75), (0.05, -1.15), (0.0, -1.5)], larg=0.3, seed=81)
    relief(lambda x, y: 0.08 * math.exp(-((y - 1.28) / 0.16) ** 2) * doux((1.38 - abs(x)) / 0.3), seed=9)
    A, B = '#cf9563', '#d9a573'
    bloc_terre(1.35, 1.0, 0.8, -0.1, 0.42, c=A); bloc_terre(0.72, 0.72, 0.66, -0.36, 0.5, 0.78, c=B)
    bloc_terre(0.62, 0.72, 0.58, 0.82, 0.55, c=B)
    ter = mat_bruitee('Terrasse', '#b98757', '#cf9f6c', 7)
    for x, y, w, d, z, c in ((-0.1, 0.42, 1.3, 0.96, 0.8, A), (-0.36, 0.5, 0.69, 0.69, 1.44, B), (0.82, 0.55, 0.59, 0.69, 0.58, B)):  # acrotères
        e = 0.075
        for sx, sy, ww, dd in ((0, -1, w, e), (0, 1, w, e), (-1, 0, e, d), (1, 0, e, d)):
            bloc_terre(ww, dd, 0.1, x + sx * (w - e) / 2 * 0.96, y + sy * (d - e) / 2 * 0.96, z - 0.02, c=c, arr=0.025)
        for sx in (-1, 1):  # cornes d'angle
            for sy in (-1, 1):
                tournage([(0.055, 0), (0.05, 0.09), (0.03, 0.15), (0.005, 0.185)], mat_adobe(c), (x + sx * (w - e) / 2 * 0.95, y + sy * (d - e) / 2 * 0.95, z + 0.05), 10, 'corne')
    # poutres apparentes
    for x0, x1, y, z, n in ((-0.68, 0.3, -0.09, 0.67, 6), (-0.62, -0.1, 0.13, 1.32, 4), (0.6, 1.04, 0.18, 0.47, 3)):
        for k in range(n):
            cyl(0.021, 0.17, (x0 + (x1 - x0) * k / (n - 1), y - 0.02, z), mat('#6b4327', 0.9), n=8, rot=(math.radians(90), 0, 0))
    for y0, y1, x, z, n in ((0.08, 0.78, -0.79, 0.67, 5), (0.28, 0.74, -0.73, 1.32, 3)):
        for k in range(n):
            cyl(0.021, 0.15, (x, y0 + (y1 - y0) * k / (n - 1), z), mat('#6b4327', 0.9), n=8, rot=(0, math.radians(90), 0))
    blanc = mat('#f0e2c8', 0.9)
    # porte bleue cloutée, fenêtres à claire-voie
    fy = 0.42 - 0.5 * 0.985
    ouverture(-0.22, fy - 0.008, 0.02, 0.27, 0.5, 0, 'outre', mat('#1f6f8b', 0.6), blanc, 0.045, 0.035)
    c = Charpente(); c.poutre((-0.22, fy - 0.016, 0.02), (-0.22, fy - 0.016, 0.5), 0.008); c.objet('fente', mat('#12475a'))
    for sx in (-1, 1):
        for k in range(4):
            sphere(0.008, (-0.22 + sx * 0.055, fy - 0.018, 0.1 + 0.09 * k), mat('#d8b25a', 0.3, 0.7), n=6)
    moucharabieh(0.28, fy - 0.004, 0.27, 0.17, 0.29); moucharabieh(-0.36, 0.5 - 0.36 * 0.975, 1.0, 0.2, 0.3)
    moucharabieh(-0.1 - 0.675 * 0.975, 0.5, 0.28, 0.17, 0.28, -90); moucharabieh(-0.36 - 0.36 * 0.975, 0.5, 1.0, 0.18, 0.28, -90)
    moucharabieh(0.82 + 0.31 * 0.98, 0.55, 0.17, 0.16, 0.26, 90); moucharabieh(-0.36 + 0.36 * 0.975, 0.5, 1.0, 0.18, 0.28, 90)
    moucharabieh(-0.3, 0.42 + 0.5 * 0.975, 0.28, 0.17, 0.28, 180); moucharabieh(0.25, 0.42 + 0.5 * 0.975, 0.28, 0.17, 0.28, 180); moucharabieh(-0.36, 0.5 + 0.36 * 0.975, 1.0, 0.18, 0.28, 180)
    # dôme sur l'aile
    tournage([(0.24, 0), (0.24, 0.05), (0.22, 0.13), (0.165, 0.22), (0.085, 0.285), (0.0, 0.305)], mat_bruitee('Chaux', '#e7d7ba', '#f3e8d2', 6, 0.2), (0.82, 0.55, 0.57), 28, 'dome'); sphere(0.024, (0.82, 0.55, 0.89), mat('#e2ab3a', 0.3, 0.7), n=10)
    # escalier extérieur vers la terrasse
    for k in range(8):
        bloc_terre(0.082, 0.25, 0.1 * (k + 1), 1.2 - 0.08 * k, 0.06, c=B, fruit=1.0, arr=0.01)
    # auvent rayé sur la terrasse
    def voile(u, v):
        return Vector((0.02 + 0.52 * u, 0.12 + 0.62 * v, 1.36 - 0.07 * math.sin(u * math.pi) - 0.05 * math.sin(v * math.pi)))
    nappe(voile, 20, 12, lambda u, v: '#f2e6cc' if int(u * 10) % 2 else '#c0452f', nom='voile')
    b = Charpente()
    for x, y in ((0.03, 0.13), (0.53, 0.13), (0.03, 0.73), (0.53, 0.73)):
        b.poutre((x, y, 0.78), (x, y, 1.38), 0.02)
    b.objet('mats', mat('#7a4f2e', 0.85))
    tapis(0.28, 0.42, 0.38, 0.4, 0, z=0.815); coussin_sol(0.2, 0.52, '#e09f3e', '#a3262f', 0.12, 0.82); coussin_sol(0.38, 0.52, '#1f5f6b', '#e9c27a', 0.12, 0.82); theiere(0.28, 0.36, 0.82)
    # tapis suspendu, jarres, banc de terre
    nappe(lambda u, v: Vector((0.42 + 0.0 * u + 0.2 * u, fy - 0.03 - 0.012 * math.sin(v * 3.1), 0.86 - 0.42 * v)), 14, 26, lambda u, v: ['#a3262f', '#e9c27a', '#1f4e6b', '#e9c27a', '#a3262f'][int(v * 14) % 5] if min(u, 1 - u) > 0.1 else '#5a1f2a', vers=(0.5, 1, 0.6), nom='tapis-mur')
    jarre(-0.58, -0.22, 0.27); jarre(-0.74, -0.12, 0.2, '#8f4f30'); jarre(0.1, -0.2, 0.17, '#c67d4c')
    lanterne(-0.46, fy - 0.06, 0.42, chaine=0.04)
    figuier(-1.12, -0.5, 0.62, 82); dattier(-1.05, 1.02, 1.55, 0.55, 83, True, 0.08, 160)
    agave(0.6, -0.92, 0.22, 84); boule_cactus(0.92, -0.8, 0.105, 85); pierre(1.18, -0.92, 0.12, 86)
    nomade(0.35, -0.68, '#e8dcc2', '#2b5fa3', 0.36, 0, 20); fennec(-0.62, -0.88, 20, 1.1, 87, True)
    touffes_seches([(-1.2, 0.35), (1.25, 0.05), (-0.95, -1.12)], 88)


def d_caravane():
    chemin([(0.55, -0.85), (0.15, -1.15), (0.0, -1.5)], larg=0.24, seed=101)
    # grande dune à crête vive, dos doux d'un côté et versant raide de l'autre
    def dune(x, y):
        cr = 0.72 + 0.2 * math.sin(x * 1.7 + 0.5)
        h = 0.5 * doux((1.42 - abs(x)) / 0.9)
        d = y - cr
        return h * (doux(1 + d / 0.75) if d < 0 else doux(1 - d / 0.42)) * (0.75 + 0.25 * math.cos(x * 1.1))
    relief(lambda x, y: dune(x, y) + 0.035 * math.exp(-((y + 0.75 - 0.12 * math.sin(x * 3)) / 0.16) ** 2), seed=11)
    TA = [('#b8323a', '#e8b04a', '#2c6e8f'), ('#1f6f6b', '#f0c86a', '#a3262f'), ('#d9731f', '#f2e2bd', '#5b2a57')]
    P = [(-0.98, 0.12, 6), (-0.2, 0.0, -4), (0.6, -0.12, -12)]
    for k, (x, y, rz) in enumerate(P):
        dromadaire(x, y, rz, 0.92, 0.0, TA[k], charge=k != 1, seed=102 + k, peau=['#c79763', '#d6aa74', '#b98553'][k], cavalier=('#2b5fa3', '#f2ead8') if k == 1 else None)
    nomade(1.2, -0.42, '#1f3f73', '#2b5fa3', 0.44, 0, 75)
    c = Charpente()
    def corde(a, b):
        a, b = Vector(a), Vector(b)
        c.polyligne([a.lerp(b, i / 10) - Vector((0, 0, 0.07 * math.sin(i / 10 * math.pi))) for i in range(11)], 0.0095)
    corde((-0.45, 0.17, 0.76), (-0.46, -0.0, 0.5)); corde((0.34, -0.04, 0.76), (0.32, -0.08, 0.5)); corde((1.1, -0.24, 0.76), (1.17, -0.4, 0.22))
    c.objet('longe', mat('#5b3626', 0.85))
    dattier(1.1, 1.12, 1.25, 0.5, 106, True, 0.08, 20); agave(-0.7, -1.08, 0.2, 107); boule_cactus(1.12, -1.12, 0.11, 108)
    pierre(-1.22, -1.1, 0.13, 109)
    touffes_seches([(-0.35, -0.92), (0.75, -1.2), (-1.25, -0.35), (1.25, 0.05)], 111)
    pied_lanterne(-0.45, -1.18, 0.55, 0)


def d_souk():
    chemin([(0.0, -0.35), (0.0, -0.9), (0.0, -1.5)], larg=0.42, seed=121)
    A = '#d3a06c'
    # mur du fond percé de trois arcs
    bloc_terre(2.5, 0.26, 0.98, 0, 1.12, c=A)
    for x, coul in ((-0.8, '#1f6f8b'), (0.0, None), (0.8, '#1f6f8b')):
        if coul:
            ouverture(x, 0.99, 0.0, 0.36, 0.66, 0, 'outre', mat(coul, 0.6), mat('#f0e2c8', 0.9), 0.045, 0.03)
        else:
            ouverture(x, 0.99, 0.0, 0.46, 0.76, 0, 'outre', nomme_mat_porche(), mat('#f0e2c8', 0.9), 0.05, 0.03, 'baie-porche')
        ouverture(-x, 1.25, 0.0, 0.4, 0.68, 180, 'outre', mat('#6b4327', 0.9), mat('#f0e2c8', 0.9), 0.045, 0.03)
    for k in range(11):  # merlons à gradins
        x = -1.15 + 0.23 * k
        bloc_terre(0.15, 0.2, 0.09, x, 1.12, 0.97, c=A, fruit=1.0, arr=0.012); bloc_terre(0.075, 0.2, 0.06, x, 1.12, 1.055, c=A, fruit=1.0, arr=0.01)
    # voiles d'ombrage tendus au-dessus de l'allée
    bois = mat('#7a4f2e', 0.85)
    COUL = [('#c0452f', '#f2e6cc'), ('#e09f3e', '#f7ecd2'), ('#1f6f6b', '#f2e6cc')]
    def voile(A_, B_, C_, D_, c1, c2, n=9):
        A_, B_, C_, D_ = map(Vector, (A_, B_, C_, D_))
        def P(u, v):
            return A_.lerp(B_, u).lerp(D_.lerp(C_, u), v) - Vector((0, 0, 0.16 * math.sin(u * math.pi) * (0.5 + 0.5 * math.sin(v * math.pi)) + 0.07 * math.sin(v * math.pi)))
        nappe(P, 27, 14, lambda u, v: c1 if int(u * n) % 2 == 0 else c2, nom='voile')
    voile((-1.2, 0.18, 1.2), (-0.1, 0.12, 1.32), (-0.1, 0.98, 1.0), (-1.2, 0.98, 1.0), *COUL[0])
    voile((0.1, 0.12, 1.32), (1.2, 0.18, 1.2), (1.2, 0.98, 1.0), (0.1, 0.98, 1.0), *COUL[1])
    b = Charpente()
    for x, y, h in ((-1.2, 0.18, 1.22), (-0.1, 0.12, 1.34), (0.1, 0.12, 1.34), (1.2, 0.18, 1.22)):
        b.poutre((x, y, 0), (x, y, h), 0.034)
    b.objet('mats', bois)
    # étal d'épices
    def etal(x, y, w, d, h, rz):
        o = [pave((w, d, 0.03), (0, 0, h), mat('#9a6a3c', 0.85)), pave((w * 0.96, 0.02, h * 0.55), (0, -d / 2 + 0.02, h * 0.66), mat('#a3262f', 0.9))]
        c = Charpente()
        for sx in (-1, 1):
            for sy in (-1, 1):
                c.poutre((sx * (w / 2 - 0.03), sy * (d / 2 - 0.03), 0), (sx * (w / 2 - 0.03), sy * (d / 2 - 0.03), h), 0.035)
        o.append(c.objet('treteau', bois))
        for k in range(int(w / 0.06)):
            o.append(maille([(-w * 0.48 + k * 0.06, -d / 2 + 0.006, h * 0.4), (-w * 0.48 + k * 0.06 + 0.055, -d / 2 + 0.006, h * 0.4), (-w * 0.48 + k * 0.06 + 0.0275, -d / 2 + 0.006, h * 0.27)], [(0, 1, 2)], mat('#e9b44c', 0.9), 'feston'))
        return groupe(o, x, y, 0, rz)
    etal(-0.72, 0.12, 0.92, 0.44, 0.26, 0); etal(0.74, 0.12, 0.92, 0.44, 0.26, 0)
    EP_ = ['#d9480f', '#e8a317', '#8f2d1c', '#c2255c', '#6a7f2a', '#c9762b', '#f1c232', '#7a3b1e']
    for k in range(8):
        panier(-1.08 + 0.24 * (k % 4), 0.02 + 0.2 * (k // 4), 0.092, EP_[k], 0.275, True)
    for k, (x, y, h, c) in enumerate(((0.4, 0.2, 0.2, '#b5673a'), (0.56, 0.22, 0.24, '#1f6f8b'), (0.72, 0.2, 0.19, '#d9a13c'), (0.9, 0.22, 0.23, '#8f3f2c'), (1.06, 0.2, 0.19, '#2f7d6b'), (0.45, 0.0, 0.13, '#d9a13c'), (0.62, 0.0, 0.14, '#8f3f2c'), (0.8, -0.01, 0.13, '#1f6f8b'), (0.98, 0.0, 0.14, '#b5673a'))):
        jarre(x, y, h, c, 0.275, '#f0dcb0')
    nomade(-0.72, 0.52, '#1f3f73', '#f2ead8', 0.46, 0, 0); nomade(0.72, 0.52, '#e8dcc2', '#b8323a', 0.46, 0, 0)
    nomade(-0.35, -0.42, '#8f2f4a', '#e9b44c', 0.42, 0, 200); nomade(0.32, -0.3, '#d98b2b', '#f2ead8', 0.42, 0, 150); nomade(0.5, -0.72, '#2f7d6b', '#e8dcc2', 0.42, 0, -40)
    # au sol : paniers de fruits, tapis roulés et déployés
    for x, y, r, c, co in ((-1.08, -0.35, 0.12, '#e8590c', False), (-0.82, -0.42, 0.12, '#9bbf3b', False), (-1.12, -0.64, 0.105, '#d6336c', False), (-0.88, -0.7, 0.1, '#f1c232', True)):
        panier(x, y, r, c, 0, co, int(x * -100))
    tapis(0.98, -0.62, 0.5, 0.72, 0, seed=122); tapis(1.0, -0.6, 0.36, 0.5, 6, ('#1f5f6b', '#e9c27a', '#a3262f'), 0.024)
    for k, (dx, dz) in enumerate(((0, 0.05), (0.1, 0.05), (0.05, 0.135))):
        cyl(0.048, 0.5, (0.75 + dx + 0.35, -0.2, dz), mat(['#a3262f', '#1f5f6b', '#e09f3e'][k], 0.9), n=14, rot=(math.radians(90), 0, 0))
    for x, y, z, c, s in ((-0.95, 0.2, 0.78, '#c98a2b', 1.0), (-0.45, 0.16, 0.82, '#b0532b', 1.15), (0.45, 0.16, 0.82, '#2f8f83', 1.15), (0.95, 0.2, 0.78, '#c98a2b', 1.0)):
        lanterne(x, y, z, c, s, 0.14)
    fennec(-0.45, -0.95, -30, 1.1, 123); figuier(-1.18, -1.1, 0.4, 124); jarre(1.18, -1.15, 0.22); jarre(1.02, -1.2, 0.16, '#8f4f30')


def nomme_mat_porche():
    return LUEUR('#5a3a22')


def d_aiguille():
    """Tours de grès à grimper."""
    chemin([(-0.25, -0.62), (0.05, -1.05), (0.0, -1.5)], larg=0.26, seed=141)
    relief(lambda x, y: 0.12 * math.exp(-((math.hypot((x - 0.1) / 1.05, (y - 0.45) / 0.8) - 0.75) / 0.25) ** 2), seed=13)
    def r1(t):
        return 0.62 - 0.17 * doux(t / 0.35) - 0.05 * math.sin(t * 7) + 0.10 * doux((t - 0.72) / 0.1) * (1 - 0.35 * doux((t - 0.93) / 0.07))
    o1, s1 = colonne_roche(-0.2, 0.45, r1, 2.45, 2)
    def r2(t):  # champignon : pied mince, gros chapeau
        return 0.36 - 0.2 * doux(t / 0.45) + 0.24 * doux((t - 0.6) / 0.14) * (1 - 0.4 * doux((t - 0.88) / 0.12))
    o2, s2 = colonne_roche(0.86, 0.62, r2, 1.35, 5, 64, 52)
    o3, s3 = colonne_roche(-1.02, 0.95, lambda t: 0.3 - 0.1 * t, 0.85, 8, 50, 34)
    bpy.context.view_layer.update()
    def surf(x, z, y0=-2.0):  # point de la grande tour vu de face
        ok, loc, nrm, _, ob, _ = _rayon(Vector((x, y0, z)), Vector((0, 1, 0)))
        return loc, nrm
    # voie de prises, relais et cordée
    L = [(-0.3, 0.3), (-0.12, 0.42), (-0.28, 0.58), (-0.1, 0.72), (-0.24, 0.9), (-0.06, 1.02), (-0.2, 1.2), (-0.32, 1.34), (-0.14, 1.48), (-0.26, 1.64), (-0.08, 1.78), (-0.2, 1.95), (-0.3, 2.1), (-0.12, 2.22)]
    prises([surf(x, z)[0] + surf(x, z)[1] * 0.012 for x, z in L], 142, (0.03, 0.045))
    xg, zg = -0.2, 1.22
    p, n = surf(xg, zg + 0.12)
    yg = min(surf(xg, zg + d)[0].y for d in (0, 0.12, 0.25, 0.36)) - 0.055
    personnage((xg, yg, zg), '#2f7d6b', 0, 'grimpe', 0.4); sphere(0.042, (xg, yg, zg + 0.385), mat('#e8590c', 0.4), n=12)
    b = Charpente()
    y2 = [Vector((xg + 0.02, yg - 0.045, zg + 0.18))] + [surf(-0.16, z)[0] + Vector((0, -0.03, 0)) for z in (1.62, 1.85, 2.08, 2.3)]
    b.polyligne(y2, 0.012)
    b.polyligne([Vector((xg + 0.02, yg - 0.045, zg + 0.18)), Vector((0.02, yg - 0.16, 0.72)), Vector((0.12, -0.52, 0.3))], 0.012); b.objet('corde', mat('#e03131', 0.7))
    personnage((0.12, -0.5, 0.0), '#e8a317', 0, 'debout', 0.4); sphere(0.042, (0.12, -0.5, 0.385), mat('#3b6fb5', 0.4), n=12)
    # drapeau au sommet
    zt = max((o1.matrix_world @ q.co).z for q in o1.data.vertices)
    cyl(0.012, 0.34, (-0.2, 0.45, zt - 0.03), mat('#f3ede0', 0.6), n=6)
    nappe(lambda u, v: Vector((-0.2 + 0.2 * u, 0.45 + 0.02 * math.sin(u * 6), zt + 0.3 - 0.12 * v * (1 - 0.5 * u) - 0.03 * u)), 10, 4, lambda u, v: '#e8590c', nom='drapeau')
    # vautour… et bivouac au pied
    for i, (x, y, s) in enumerate(((0.52, -0.1, 0.17), (-0.95, 0.1, 0.2), (-0.78, -0.12, 0.12), (1.15, 0.05, 0.13), (0.35, 1.2, 0.18), (1.2, 1.15, 0.13))):
        pierre(x, y, s, 143 + i)
    pave((0.34, 0.22, 0.06), (0.5, -0.62, 0.03), mat('#2f6fb5', 0.8), 15); cyl(0.05, 0.12, (-0.1, -0.72, 0), mat('#e8590c', 0.8), n=12, r2=0.042)
    saguaro(-1.08, -0.62, 1.0, 0.085, [(-20, 0.4, 0.2, 0.8), (165, 0.5, 0.19, 0.72)], 150); agave(0.98, -0.62, 0.25, 151); boule_cactus(-0.72, -0.95, 0.1, 152)
    touffes_seches([(-1.2, 0.35), (0.75, -1.05), (1.2, -0.25), (-0.35, -1.15)], 153); pied_lanterne(0.42, -1.1, 0.55, 180)


def d_montgolfiere():
    chemin([(0.0, -0.55), (-0.08, -1.0), (0.0, -1.5)], larg=0.28, seed=161)
    relief(lambda x, y: 0.09 * math.exp(-((y - 1.12 - 0.12 * math.sin(2 * x)) / 0.2) ** 2) * doux((1.4 - abs(x)) / 0.5), seed=15)
    cx, cy, zc, R = 0.0, 0.2, 2.15, 0.88
    PAL = ['#c92a2a', '#e8590c', '#f59f00', '#f6d186', '#1f7a8c', '#143d59']
    def prof(v):  # v : 0 bouche → 1 sommet
        t = v * math.pi * 0.86 + math.pi * 0.14
        r = R * math.sin(t) if t > math.pi / 2 else R * (0.17 + 0.83 * doux((t / math.pi - 0.14) / 0.36) ** 0.8)
        z = zc - R * 1.08 * math.cos(t) * (1.18 if t < math.pi / 2 else 0.96)
        return max(0.001, r), z
    N = 24
    def P(u, v):
        a = u * math.tau
        r, z = prof(v)
        bosse = 1 + 0.035 * abs(math.sin(u * N * math.pi)) * math.sin(math.pi * min(1, v + 0.08))
        return Vector((cx + math.cos(a) * r * bosse, cy + math.sin(a) * r * bosse, z))
    def coul(u, v):
        k = int(u * N)
        if v < 0.06: return PAL[5]
        if v > 0.93: return PAL[0]
        dent = 0.055 * (1 - abs(((u * N) % 1) - 0.5) * 2) * (1 if k % 2 else -1)
        q = v + dent
        if 0.44 < q < 0.6: return PAL[3] if 0.49 < q < 0.55 else PAL[4]
        if q >= 0.6: return PAL[0] if k % 2 else PAL[1]
        return PAL[2] if k % 2 else PAL[1]
    nappe(P, N * 14, 170, coul, vers=(cx, cy, zc), nom='ballon', matiere=mat_couleurs('ToileBallon', 0.6, 0.2 if NUIT else 0.55))
    r0, z0 = prof(0)
    # nacelle d'osier
    zb, w = 0.42, 0.36
    osier, fonce = mat_bruitee('Osier', '#8f6332', '#c49a5c', 40, 0.8), mat('#5b3a22', 0.85)
    for s in (-1, 1):
        for q in ((w, 0.03, s * w / 2, 0), (0.03, w, s * w / 2, 1)):
            pave((q[0], q[1], 0.26), (cx + (q[2] if q[3] else 0), cy + (0 if q[3] else q[2]), zb + 0.13), osier)
    pave((w, w, 0.03), (cx, cy, zb + 0.015), osier)
    b = Charpente()
    for z in (0.02, 0.265):
        c4 = [Vector((cx + a * w / 2 * 1.03, cy + d * w / 2 * 1.03, zb + z)) for a, d in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))]
        b.polyligne(c4, 0.045 if z > 0.1 else 0.035)
    b.objet('liston', fonce)
    b = Charpente()
    for a, d in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
        b.poutre((cx + a * w / 2, cy + d * w / 2, zb + 0.26), (cx + a * w * 0.36, cy + d * w * 0.36, zb + 0.62), 0.016)
        for k in range(3):
            t = math.atan2(d, a) + (k - 1) * 0.5
            b.poutre((cx + a * w * 0.36, cy + d * w * 0.36, zb + 0.62), (cx + math.cos(t) * r0, cy + math.sin(t) * r0, z0 + 0.02), 0.007)
    c4 = [Vector((cx + a * w * 0.36, cy + d * w * 0.36, zb + 0.62)) for a, d in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))]
    b.polyligne(c4, 0.02); b.objet('cadre-bruleur', mat('#4a4f57', 0.4, 0.6))
    cyl(0.05, 0.07, (cx, cy, zb + 0.6), mat('#8a9099', 0.3, 0.8), n=12)
    nomme(cyl(0.042, 0.2, (cx, cy, zb + 0.67), mat('#ffa53a', 0.5, 0, 1.8), n=8, r2=0.004, lisse=False), 'lantern-bruleur')
    for k, (a, d) in enumerate(((-0.6, -1), (0.0, -1), (0.6, -1), (-1, 0.1), (1, 0.1), (0.4, 1), (-0.4, 1))):  # sacs de sable
        x, y = cx + a * w / 2 + (0.035 * a if abs(a) == 1 else 0), cy + d * w / 2 + (0.035 * d if abs(d) == 1 else 0)
        sphere(0.026, (x, y, zb + 0.1), mat('#a98a58', 0.95), (0.9, 0.9, 1.5), 10); pave((0.008, 0.008, 0.12), (x, y, zb + 0.19), mat('#e2cfa3', 0.9))
    for x, y, c, t in ((cx - 0.08, cy - 0.05, '#2b5fa3', '#f2ead8'), (cx + 0.09, cy + 0.03, '#d6336c', '#e9b44c')):
        nomade(x, y, c, t, 0.36, zb + 0.03)
    # amarres
    c = Charpente()
    for a, d in ((-1, -0.75), (1, -0.75), (1, 0.9), (-1, 0.9)):
        q = Vector((cx + a * 0.95, cy + d * 0.95, 0.02))
        c.poutre((cx + a * w / 2, cy + d * w / 2, zb + 0.24), q, 0.011)
        cyl(0.016, 0.1, (q.x, q.y, 0), fonce, n=6); pierre(q.x + 0.05, q.y + 0.02, 0.055, int(a * 3 + d * 7) + 20)
    c.objet('amarres', mat('#e2cfa3', 0.9))
    for k in range(3):  # marchepied
        pave((0.24, 0.1, 0.13 * (k + 1)), (cx, cy - 0.47 + 0.1 * k, 0.065 * (k + 1)), mat('#9a6a3c', 0.85))
    pied_lanterne(-0.42, -0.98, 0.58, 0); pied_lanterne(0.42, -0.98, 0.58, 180)
    nomade(0.72, -0.55, '#e8dcc2', '#b8323a', 0.4, 0, -60); nomade(-0.62, -0.62, '#1f6f6b', '#f2ead8', 0.4, 0, 60)
    for x, y, s, rz in ((1.05, 0.35, 0.2, 10), (1.1, 0.12, 0.15, 30)):
        pave((s, s, s * 0.8), (x, y, s * 0.4), mat('#a9743f', 0.85), rz); pave((s * 1.03, s * 0.12, s * 0.82), (x, y, s * 0.41), fonce, rz)
    dattier(-1.12, 0.98, 1.05, 0.46, 163, True, 0.06, 150); boule_cactus(1.15, -1.1, 0.12, 164); agave(-1.12, -1.05, 0.22, 165); pierre(1.05, 1.1, 0.17, 166); touffes_seches([(-1.2, 0.2), (0.85, -1.15), (1.2, 0.75)], 167)


def d_temple():
    """Temple antique à demi ensablé."""
    chemin([(0.0, 0.1), (0.0, -0.5), (0.0, -1.5)], larg=0.34, seed=181)
    def H(x, y):
        a = 0.42 * math.exp(-(((x - 1.05) / 0.42) ** 2 + ((y - 0.75) / 0.55) ** 2))
        b = 0.24 * math.exp(-(((x + 1.12) / 0.3) ** 2 + ((y - 0.15) / 0.55) ** 2))
        return (a + b + 0.16 * math.exp(-((y - 1.32) / 0.14) ** 2)) * doux((1.44 - abs(x)) / 0.2)
    relief(H, seed=17)
    g1, g2 = mat_pierre('PierreTemple', '#dcb67c', '#a8834f', (0.24, 0.115)), mat_bruitee('Enduit-temple', '#cda168', '#e6c48c', 5, 0.4)
    # pylône : deux massifs trapézoïdaux et porte
    def massif(x0, x1, h, y0=0.35, y1=0.78):
        k = 0.09
        v = [(x0, y0, -0.02), (x1, y0, -0.02), (x1, y1, -0.02), (x0, y1, -0.02), (x0 + k, y0 + k * 0.8, h), (x1 - k, y0 + k * 0.8, h), (x1 - k, y1 - k * 0.8, h), (x0 + k, y1 - k * 0.8, h)]
        maille(v, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], g1, 'massif')
        # corniche à gorge, rayée de couleurs
        X0, X1, Y0, Y1 = x0 + k, x1 - k, y0 + k * 0.8, y1 - k * 0.8
        prof_ = [(0, 0), (0.012, 0.03), (0.03, 0.075), (0.06, 0.11), (0.062, 0.14), (0, 0.14)]
        m = Masse(182)
        RC = ['#1f7a8c', '#e8d3a0', '#b5402c', '#e8d3a0']
        for (dx, dy, L, ox, oy) in ((0, -1, X1 - X0, X0, Y0), (0, 1, X1 - X0, X0, Y1), (-1, 0, Y1 - Y0, X0, Y0), (1, 0, Y1 - Y0, X1, Y0)):
            n = max(4, int(L / 0.036))
            for i in range(n):
                for (e0, z0), (e1, z1) in zip(prof_, prof_[1:]):
                    def q(t, e, z):
                        s = L * t
                        ex = e * (2 * t - 1) if True else 0
                        return Vector((ox + s + ex, oy + dy * e, h + z)) if dy else Vector((ox + dx * e, oy + s + ex, h + z))
                    m.poly([q(i / n, e0, z0), q((i + 1) / n, e0, z0), q((i + 1) / n, e1, z1), q(i / n, e1, z1)], lin(RC[i % 4] if z0 < 0.1 else '#e2c48c'), Vector((dx, dy, 0.3 if z1 > z0 else 1)).normalized())
        m.poly([Vector((X0 - 0.06, Y0 - 0.06, h + 0.14)), Vector((X1 + 0.06, Y0 - 0.06, h + 0.14)), Vector((X1 + 0.06, Y1 + 0.06, h + 0.14)), Vector((X0 - 0.06, Y1 + 0.06, h + 0.14))], lin('#d9b67c'), Vector((0, 0, 1)))
        m.objet('corniche')
    massif(-1.12, -0.26, 1.42); massif(0.26, 1.12, 1.18)
    pave((0.62, 0.36, 0.17), (0, 0.565, 0.92), g1); pave((0.68, 0.42, 0.05), (0, 0.565, 1.03), g2)
    for s in (-1, 1):
        pave((0.09, 0.4, 0.86), (s * 0.24, 0.565, 0.42), g2)
    # disque ailé
    cyl(0.055, 0.02, (0, 0.375, 0.93), mat('#e2ab3a', 0.3, 0.7), n=20, rot=(math.radians(90), 0, 0))
    m = Masse(183)
    for s in (-1, 1):
        for r in range(3):
            for k in range(6):
                x = s * (0.06 + 0.032 * k)
                m.poly([Vector((x, 0.378, 0.965 - 0.028 * r)), Vector((x + s * 0.03, 0.378, 0.965 - 0.028 * r)), Vector((x + s * 0.034, 0.378, 0.94 - 0.028 * r)), Vector((x + s * 0.004, 0.378, 0.94 - 0.028 * r))], lin(['#1f7a8c', '#e2ab3a', '#b5402c'][r]) * (0.9 + 0.2 * (k % 2)), Vector((0, -1, 0.2)))
    m.objet('ailes')
    # hiéroglyphes en registres sur les massifs
    rnd = random.Random(184)
    c, d = Charpente(), Charpente()
    for x0, x1, h in ((-1.0, -0.36, 1.32), (0.38, 1.0, 1.08)):
        z = 0.32
        while z < h - 0.1:
            t = z / (h + 0.08)
            y = 0.35 + 0.072 * z / h - 0.006
            u0, u1 = x0 + 0.05 * t, x1 - 0.05 * t
            c.poutre((u0, y, z - 0.055), (u1, y, z - 0.055), 0.008)
            x = u0 + 0.02
            while x < u1 - 0.04:
                k, w_ = rnd.randrange(6), rnd.uniform(0.03, 0.05)
                q = d if rnd.random() < 0.35 else c
                if k == 0: q.poutre((x, y, z - 0.03), (x, y, z + 0.035), 0.012)
                elif k == 1: q.polyligne([Vector((x, y, z)), Vector((x + w_ / 2, y, z + 0.03)), Vector((x + w_, y, z)), Vector((x + w_ / 2, y, z - 0.03)), Vector((x, y, z))], 0.009)
                elif k == 2: q.polyligne([Vector((x + i * w_ / 4, y, z + (0.012 if i % 2 else -0.012))) for i in range(5)], 0.009)
                elif k == 3: q.poutre((x, y, z + 0.015), (x + w_, y, z + 0.015), 0.014); q.poutre((x + w_ * 0.7, y, z + 0.015), (x + w_ * 0.7, y, z - 0.03), 0.01)
                elif k == 4: q.polyligne([Vector((x + w_ / 2 + math.cos(a) * w_ / 2, y, z + math.sin(a) * w_ / 2)) for a in [i / 8 * math.tau for i in range(9)]], 0.009)
                else: q.poutre((x, y, z - 0.03), (x + w_ * 0.6, y, z + 0.03), 0.011); q.poutre((x + w_ * 0.6, y, z + 0.03), (x + w_, y, z), 0.011)
                x += w_ + 0.028
            z += 0.13
    c.objet('glyphes', mat('#8f6334', 0.95)); d.objet('glyphes-couleur', mat('#1f7a8c', 0.8))
    # colonnes papyriformes derrière, une brisée devant
    def colonne(x, y, h, casse=False, r=0.085):
        q = [(r * 1.35, 0), (r * 1.35, 0.045), (r * 0.9, 0.05), (r, 0.12), (r * 0.92, h * 0.55), (r * 0.82, h * 0.86)]
        tournage(q + ([] if casse else [(r * 0.95, h * 0.88), (r * 1.55, h * 0.985), (r * 1.6, h)]), g2, (x, y, 0), 18, 'colonne')
        for zz, cc in ((0.30, '#1f7a8c'), (0.36, '#b5402c'), (0.42, '#e2ab3a')) if not casse else ():
            tournage([(r * 1.0, 0), (r * 1.01, 0.012), (r * 1.0, 0.035), (r * 0.9, 0.035)], mat(cc, 0.8), (x, y, zz * h + h * 0.38), 18, 'anneau')
        if not casse:
            m = Masse(int(x * 50) + 200)
            for k in range(12):
                a = k / 12 * math.tau
                e = Vector((math.cos(a), math.sin(a), 0)); t = Vector((-e.y, e.x, 0)) * r * 0.28
                p0, p1 = Vector((x, y, h * 0.885)) + e * r * 1.02, Vector((x, y, h * 0.98)) + e * r * 1.57
                m.poly([p0 - t * 0.5, p0 + t * 0.5, p1 + t, p1 + e * 0.004, p1 - t], lin('#1f7a8c' if k % 2 else '#b5402c'), (e + Vector((0, 0, -0.3))).normalized())
            m.objet('chapiteau'); pave((r * 2, r * 2, 0.05), (x, y, h + 0.025), g2)
    for x in (-0.62, 0.62):
        colonne(x, 1.05, 0.98)
    pave((1.6, 0.17, 0.1), (0, 1.05, 1.08), g1)
    colonne(-0.72, -0.35, 0.42, True); colonne(0.72, -0.35, 0.68)
    colonne(-0.72, -0.85, 0.7); colonne(0.72, -0.85, 0.3, True)
    q = cyl(0.075, 0.4, (1.05, -0.72, 0.06), g2, n=18, rot=(math.radians(90), 0, math.radians(35)))
    q = cyl(0.075, 0.16, (-1.0, -0.62, 0.06), g2, n=18, rot=(math.radians(90), 0, math.radians(-55)))
    # obélisque et sphinx
    for s in (-1, 1):
        sphinx(s * 0.38, -0.1, 0.36, 0)
    ob = cyl(0.115, 1.32, (-1.08, -0.98, 0.1), g2, n=4, r2=0.078, lisse=False); ob.rotation_euler = (0, 0, math.radians(45)); pave((0.27, 0.27, 0.12), (-1.08, -0.98, 0.06), g1)
    pt = cyl(0.079, 0.13, (-1.08, -0.98, 1.42), mat('#f2c14e', 0.2, 0.9), n=4, r2=0.0, lisse=False); pt.rotation_euler = (0, 0, math.radians(45))
    # flambeaux, explorateurs
    for s in (-1, 1):
        tournage([(0.05, 0), (0.025, 0.05), (0.02, 0.3), (0.065, 0.38), (0.07, 0.4), (0.03, 0.4)], mat('#6b5136', 0.5, 0.4), (s * 0.36, -1.12, 0), 12, 'torchere')
        nomme(cyl(0.045, 0.13, (s * 0.36, -1.12, 0.39), mat('#ff9a2e', 0.5, 0, 1.7), n=7, r2=0.004, lisse=False), 'lantern-torche')
    personnage((0.12, -0.72, 0.012), '#c9a35e', 0, 'debout', 0.4); cyl(0.07, 0.012, (0.12, -0.72, 0.398), mat('#8a6236', 0.9), n=16); cyl(0.036, 0.04, (0.12, -0.72, 0.4), mat('#8a6236', 0.9), n=12, r2=0.03)
    dattier(1.12, 1.12, 1.35, 0.5, 190, True, 0.07, 20); pierre(1.18, -1.15, 0.14, 191); pierre(-0.95, 1.18, 0.15, 192); touffes_seches([(1.2, -0.2), (-1.25, -0.4), (0.95, -1.2)], 193)


# ---------- Propositions, 2 × 2 ----------
def mat_eau_oasis():
    """Eau claire : turquoise pâle au bord, profonde au milieu (couleur des sommets), petites rides."""
    m = mat_couleurs('EauOasis', 0.06, 0.0, 0.2)
    m.node_tree.nodes.get('Principled BSDF').inputs['Specular IOR Level'].default_value = 0.5
    return m


def flamant(x, y, rz=0.0, s=1.0, tete='bas', seed=1):
    """Flamant rose, les pattes dans l'eau, tourné vers +x."""
    m = Masse(seed)
    r, f = lin('#f2919f'), lin('#e2647c')
    m.coeur((0, 0, 0.34), (0.1, 0.058, 0.06), r, 12, 8); m.coeur((-0.07, 0, 0.35), (0.07, 0.045, 0.04), f, 10, 6)
    for sy in (-1, 1):
        m.branche([(0.0, sy * 0.02, 0.3), (0.012, sy * 0.022, 0.16), (0.0, sy * 0.022, 0)], 0.008, 0.007, lin('#d9596e'), 5)
    K = [(0.085, 0, 0.36), (0.15, 0, 0.42), (0.13, 0, 0.52), (0.16, 0, 0.6), (0.21, 0, 0.59)] if tete == 'haut' else [(0.085, 0, 0.36), (0.15, 0, 0.42), (0.21, 0, 0.36), (0.225, 0, 0.2), (0.245, 0, 0.1)]
    K = courbe3(K, 0.02)
    m.branche(K, 0.021, 0.0135, r, 7)
    t = K[-1]; d = (K[-1] - K[-3]).normalized()
    m.coeur(t, (0.026, 0.02, 0.02), r, 9, 6)
    m.branche([t + d * 0.012, t + d * 0.045 - Vector((0, 0, 0.008)), t + d * 0.062 - Vector((0, 0, 0.026))], 0.0125, 0.004, lin('#2b2323'), 6)
    return groupe([m.objet('flamant')], x, y, 0.02, rz, s)


def roseaux(pts, seed=1, h=0.5):
    m = Masse(seed)
    for x, y in pts:
        for _ in range(13):
            p = Vector((x + m.rnd.uniform(-0.09, 0.09), y + m.rnd.uniform(-0.09, 0.09), 0))
            k = h * m.rnd.uniform(0.6, 1.1)
            s = m.tige(p, k, m.teinte(['#4f7d34', '#6d9a40', '#97b85a'], m.rnd.random()), 0.009, k * 0.22)
            if m.rnd.random() < 0.3:
                m.branche([p.lerp(s, 0.72), p.lerp(s, 0.97)], 0.015, 0.013, lin('#7a4a26'), 6)
    return m.objet('roseaux')


def d_oasis():
    """Oasis : bassin turquoise, cascade, palmeraie, bivouac et flamants."""
    chemin([(1.2, -1.75), (1.55, -2.3), (1.65, -3.3)], larg=0.42, seed=201)
    chemin([(-1.35, -1.85), (-1.7, -2.5), (-1.65, -3.3)], larg=0.42, seed=202)
    cx, cy = 0.05, 0.05
    ph = 0.6
    def bord(a):  # rayon du bassin selon l'angle
        return 1.5 * (1 + 0.13 * math.sin(2 * a + ph) + 0.09 * math.sin(3 * a + 1.7) + 0.04 * math.sin(5 * a))
    def dist(x, y):
        dx, dy = (x - cx) / 1.12, (y - cy) / 0.86
        return math.hypot(dx, dy) - bord(math.atan2(dy, dx))
    relief(lambda x, y: 0.055 * math.exp(-((dist(x, y) - 0.3) / 0.42) ** 4) - 0.014, lambda x, y: dist(x, y) + 0.02, seed=21, theme='herbe')
    relief(lambda x, y: 0.42 * math.exp(-(((x - 2.35) / 0.7) ** 2 + ((y - 2.45) / 0.45) ** 2)) + 0.22 * math.exp(-(((x + 2.75) / 0.3) ** 2 + ((y + 0.9) / 0.7) ** 2)), lambda x, y: dist(x, y) - 0.8, seed=22)
    def P(u, v):
        a = u * math.tau
        r = bord(a) * v * 1.03
        return Vector((cx + math.cos(a) * r * 1.12, cy + math.sin(a) * r * 0.86, 0.018))
    TE = ['#1590a8', '#22a5b5', '#3fbdc0', '#7cd6cb', '#c9ead2']
    nuance = Masse(1)
    nappe(P, 110, 26, lambda u, v: [float(k) for k in nuance.teinte(TE, max(0, (v - 0.25) / 0.75) ** 1.6) / 1.0] if False else tuple(np.array(lin(TE[min(3, int(max(0, (v - 0.3) / 0.7) ** 1.5 * 3.999))]) * (1 - (max(0, (v - 0.3) / 0.7) ** 1.5 * 3.999) % 1) + lin(TE[min(4, int(max(0, (v - 0.3) / 0.7) ** 1.5 * 3.999) + 1)]) * ((max(0, (v - 0.3) / 0.7) ** 1.5 * 3.999) % 1))), nom='sol-eau', matiere=mat_eau_oasis())
    # galets sur la rive
    rnd = random.Random(203)
    for k in range(34):
        a = rnd.uniform(0, math.tau)
        r = bord(a) * 1.03
        s = rnd.uniform(0.05, 0.12)
        pierre(cx + math.cos(a) * r * 1.12, cy + math.sin(a) * r * 0.86, s, 210 + k, -0.01, 0.55)
    # rochers et cascade
    colonne_roche(-1.35, 2.1, lambda t: 0.92 - 0.22 * doux(t / 0.8), 1.25, 11, 90, 46, 1.15, 0.8)
    colonne_roche(-2.35, 2.2, lambda t: 0.62 - 0.12 * t, 1.75, 12, 74, 56, 1.0, 0.9)
    colonne_roche(-0.35, 2.45, lambda t: 0.5 - 0.12 * t, 0.75, 13, 64, 30)
    bpy.context.view_layer.update()
    def face(x, z):
        ok, loc, nrm, _, ob, _ = _rayon(Vector((x, -0.2, z)), Vector((0, 1, 0)), maj=False)
        return loc.y if ok else 1.4
    xs = -1.12
    fil = []
    for i in range(24):
        z = 1.22 * (1 - i / 23) + 0.02
        y = min(face(xs + d, max(0.03, z)) for d in (-0.14, -0.07, 0, 0.07, 0.14)) - 0.035
        fil.append((min(y, fil[-1][0] - 0.004) if fil else y, z))
    CE = ['#e9f8f7', '#bfe8ea', '#8fd3dc', '#d8f2f1', '#a9dfe4', '#f4fcfb', '#8fd3dc']
    def chute(u, v):
        k = v * 23
        i = min(22, int(k)); t = k - i
        y = fil[i][0] * (1 - t) + fil[i + 1][0] * t; z = fil[i][1] * (1 - t) + fil[i + 1][1] * t
        l = 0.25 * (1 + 0.4 * v)
        return Vector((xs + (u - 0.5) * 2 * l, y - 0.045 * math.sin(u * math.pi) - 0.012 * math.sin(u * 31 + v * 5), z))
    nappe(chute, 34, 46, lambda u, v: CE[int(u * 20 + 1.5 * math.sin(v * 5 + u * 9)) % 7], vers=(xs, 3, 0.6), nom='cascade', matiere=mat_couleurs('Cascade', 0.2, 0.12))
    def dessus(x, y):
        ok, loc, nrm, _, ob, _ = _rayon(Vector((x, y, 4.0)), Vector((0, 0, -1)), maj=False)
        return loc.z if ok else 1.25
    nappe(lambda u, v: Vector((xs + (u - 0.5) * 0.5 * (1 - 0.45 * v), fil[0][0] + 0.02 + 0.75 * v, max(1.22, dessus(xs + (u - 0.5) * 0.5 * (1 - 0.45 * v), fil[0][0] + 0.06 + 0.75 * v)) + 0.018)), 16, 14, lambda u, v: CE[int(u * 12) % 7], nom='source', matiere=mat_couleurs('Cascade', 0.2, 0.12))
    m = Masse(204)  # écume au pied
    yb = fil[-1][0]
    for _ in range(150):
        a, d = m.rnd.uniform(0, math.tau), m.rnd.random() ** 0.6
        r = 0.055 * (1.2 - d)
        m.coeur((xs + math.cos(a) * d * 0.5, yb - 0.08 + math.sin(a) * d * 0.17, 0.02), (r, r, r * 0.8), lin('#eefaf9'), 7, 4)
    m.objet('ecume')
    # palmeraie
    for i, (x, y, h, L, az) in enumerate(((1.95, 1.55, 2.55, 0.98, 35), (2.6, 0.75, 2.05, 0.86, -10), (1.25, 2.35, 2.2, 0.88, 80), (-2.95, 0.95, 1.5, 0.7, 190), (-2.6, -1.2, 1.55, 0.74, 215), (2.45, -0.75, 1.55, 0.74, -30), (0.35, 2.75, 1.7, 0.76, 95), (2.75, 2.6, 1.6, 0.72, 40), (-2.9, 2.75, 1.4, 0.66, 140))):
        dattier(x, y, h, L, 220 + i, True, 0.13, az)
    # tente ronde et bivouac
    tx, ty = 2.05, -2.05
    T1, T2 = '#f0e0bf', '#b9683a'
    def tente(u, v):
        a = u * math.tau
        r, z = (0.66 * v / 0.5, 1.12 - 0.44 * (v / 0.5) ** 0.75) if v < 0.5 else (0.66 + 0.05 * (v - 0.5) * 2, 0.68 * (1 - (v - 0.5) * 2) + 0.01)
        return Vector((tx + math.cos(a) * r, ty + math.sin(a) * r, z))
    entree = lambda u, v: v > 0.5 and 0.62 < u < 0.76
    m = Masse(205)
    nappe(lambda u, v: tente(u, v), 96, 24, lambda u, v: '#3a2419' if entree(u, v) else ('#e9b44c' if 0.46 < v < 0.52 else T1 if int(u * 24) % 2 else T2), m, vers=(tx, ty, 0.1)); m.objet('tente-ronde')
    for k in range(48):  # lambrequin
        a = (k + 0.5) / 48 * math.tau
        e = Vector((math.cos(a), math.sin(a), 0)); t = Vector((-e.y, e.x, 0)) * 0.043
        p = Vector((tx, ty, 0.69)) + e * 0.675
        maille([p - t, p + t, p + e * 0.015 - Vector((0, 0, 0.085))], [(0, 1, 2), (2, 1, 0)], mat('#e9b44c' if k % 2 else '#1f6f6b', 0.85), 'lambrequin')
    sphere(0.04, (tx, ty, 1.15), mat('#e2ab3a', 0.3, 0.7), n=12)
    pied_lanterne(1.15, -2.55, 0.82, 0); pied_lanterne(-1.15, -2.45, 0.82, 180)
    # ponton et barque
    b = Charpente()
    for k in range(11):
        b.poutre((-1.42 + 0.0, -1.62 + 0.095 * k, 0.12), (-1.0, -1.62 + 0.095 * k, 0.12), 0.078, 0.022)
    for y in (-1.62, -1.15, -0.68):
        for x in (-1.4, -1.02):
            b.poutre((x, y, 0), (x, y, 0.2), 0.036)
    b.objet('ponton', mat_bruitee('Bois', '#8a5a33', '#b07c4a', 14, 0.6))
    def coque(u, v):
        t = (u - 0.5) * 2
        l = 0.17 * (1 - abs(t) ** 2.4)
        a = (v - 0.5) * math.pi
        return Vector((-0.45 + 0.52 * t, -0.72 + math.sin(a) * l, 0.11 - math.cos(a) * 0.09 + 0.09 * abs(t) ** 3))
    nappe(coque, 24, 12, lambda u, v: '#1f6f8b' if min(v, 1 - v) < 0.17 else '#e8d3a0', vers=None, nom='barque')
    for dx in (-0.16, 0.14):
        pave((0.07, 0.27, 0.015), (-0.45 + dx, -0.72, 0.1), mat('#9a6a3c', 0.8))
    # faune et gens
    for i, (x, y, rz, s, t) in enumerate(((0.75, 0.55, 200, 1.15, 'bas'), (1.02, 0.25, 150, 1.25, 'haut'), (0.55, 0.15, -20, 1.05, 'bas'), (0.95, -0.12, 250, 1.1, 'haut'), (-1.0, 0.45, 30, 1.0, 'haut'))):
        flamant(x, y, rz, s, t, 230 + i)
    dromadaire(-0.35, -2.05, 78, 1.0, seed=240); dromadaire(0.42, -2.15, 96, 1.06, seed=241, peau='#d6aa74', tapis_=('#1f6f6b', '#f0c86a', '#a3262f'))
    dromadaire(2.75, -1.35, 190, 1.0, seed=242, assis=True, charge=False)
    nomade(0.05, -2.45, '#2b5fa3', '#f2ead8', 0.5, 0, 160); nomade(1.3, -1.95, '#8f2f4a', '#e9b44c', 0.5, 0, 40); nomade(-1.2, -1.1, '#e8dcc2', '#b8323a', 0.5, 0.13, 180); nomade(-2.0, -1.95, '#1f6f6b', '#f2ead8', 0.5, 0, 30)
    jarre(-2.35, -1.75, 0.32); jarre(-2.55, -1.95, 0.24, '#8f4f30')
    nenuphars([(-0.3, 0.75), (-0.12, 0.88), (-0.5, 0.9), (0.15, -0.72), (0.32, -0.62), (0.1, -0.55), (1.35, 0.75), (1.2, 0.9)], 243, 0.024)
    roseaux([(1.72, 0.55), (1.65, 0.95), (1.25, 1.35), (-1.72, 0.35), (-1.78, 0.0), (0.45, 1.5), (0.75, -1.35), (1.35, -0.95)], 244)
    for i, (x, y, r) in enumerate(((2.05, 0.35, 0.2), (-2.05, -0.85, 0.22), (0.95, 1.85, 0.2), (1.8, -1.05, 0.17))):
        buisson(x, y, r, ['#3f6b34', '#548a3c', '#75a84a', '#9dc862'], 250 + i, ['#e0528a', '#f07fa8', '#f7b3cb'], 0.22)
    saguaro(-2.75, -2.65, 1.0, 0.1, [(20, 0.4, 0.2, 0.8), (190, 0.5, 0.2, 0.86)], 260); figuier(2.85, -2.85, 0.75, 261); agave(-0.6, -2.95, 0.3, 262); boule_cactus(0.65, -2.9, 0.17, 263)
    fennec(-2.3, -2.55, 40, 1.6, 264); touffes_seches([(2.9, 0.0), (-2.95, 1.5), (0.3, -2.75), (2.3, 2.9), (-1.0, -2.95)], 265, 0.22)


def mat_zellige(nom='Zellige', pal=('#0f5e73', '#1c8d9c', '#e9f1ea', '#2aa7a0', '#d9a83c')):
    """Mosaïque : carreaux émaillés de plusieurs bleus, blancs et or."""
    m = bpy.data.materials.get(nom)
    if m:
        return m
    m = bpy.data.materials.new(nom); m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    b = N.get('Principled BSDF'); b.inputs['Roughness'].default_value = 0.3
    geo = N.new('ShaderNodeNewGeometry')
    vo = N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 24; vo.inputs['Randomness'].default_value = 0.0
    L.new(geo.outputs['Position'], vo.inputs['Vector'])
    sep = N.new('ShaderNodeSeparateColor'); L.new(vo.outputs['Color'], sep.inputs[0])
    r = N.new('ShaderNodeValToRGB'); r.color_ramp.interpolation = 'CONSTANT'
    e = r.color_ramp.elements
    e[0].position = 0; e[0].color = (*lin(pal[0]), 1); e[1].position = 0.3; e[1].color = (*lin(pal[1]), 1)
    for p, c in ((0.55, pal[2]), (0.7, pal[3]), (0.92, pal[4])):
        q = e.new(p); q.color = (*lin(c), 1)
    L.new(sep.outputs[0], r.inputs['Fac']); L.new(r.outputs['Color'], b.inputs['Base Color'])
    return m


def coupole(x, y, z, r, c='#1c8d9c', cotes=16, elan=1.25, seed=1, croissant=False):
    """Dôme bulbeux côtelé sur tambour, liserés dorés et flèche d'or."""
    prof_ = [(0.93, 0), (1.0, 0.1), (1.055, 0.26), (1.06, 0.42), (0.99, 0.62), (0.83, 0.82), (0.6, 0.99), (0.36, 1.12), (0.16, 1.24), (0.05, 1.36), (0.02, 1.46)]
    P0 = courbe3([(a, 0, b) for a, b in prof_], 0.05)
    def P(u, v):
        k = v * (len(P0) - 1); i = min(len(P0) - 2, int(k)); q = P0[i].lerp(P0[i + 1], k - i)
        a = u * math.tau
        rr = r * q.x * (1 + 0.045 * abs(math.sin(u * cotes * math.pi)) - 0.02)
        return Vector((x + math.cos(a) * rr, y + math.sin(a) * rr, z + r * q.z * elan * 0.8))
    or_ = '#e0ab3c'
    fon = lambda u, v: or_ if v < 0.035 or 0.115 < v < 0.14 else ('#e9f1ea' if 0.035 <= v < 0.115 and int(u * cotes * 4) % 2 else c)
    nappe(P, cotes * 6, 56, fon, vers=(x, y, z + r * 0.4), nom='coupole', matiere=mat_couleurs('Email', 0.28))
    s = P(0, 1).z
    o = mat('#e8b540', 0.22, 0.85)
    tournage([(0.055 * r, -0.06 * r), (0.03 * r, 0.05 * r), (0.075 * r, 0.12 * r), (0.02 * r, 0.2 * r), (0.05 * r, 0.27 * r), (0.012 * r, 0.33 * r), (0.002, 0.55 * r)], o, (x, y, s), 12, 'fleche')


def merlons(x0, y0, x1, y1, z, c, pas=0.17, l=0.1, h=0.12, ep=0.08):
    """Crénelage à gradins le long d'un mur."""
    a, b = Vector((x0, y0, 0)), Vector((x1, y1, 0))
    n = max(2, round((b - a).length / pas))
    rz = math.atan2(b.y - a.y, b.x - a.x)
    M = Maconnerie()
    for k in range(n):
        p = a.lerp(b, (k + 0.5) / n)
        M.bloc((p.x, p.y, z + h * 0.3), rz, l, ep, h * 0.6); M.bloc((p.x, p.y, z + h * 0.8), rz, l * 0.45, ep, h * 0.4)
    return M.objet('merlons', mat_adobe(c))


def d_palais():
    """Palais des sables : grande coupole, quatre tours, iwan de mosaïque, bassin et jardin."""
    chemin([(-1.65, -2.55), (-1.65, -2.9), (-1.65, -3.3)], larg=0.44, seed=301); chemin([(1.65, -2.55), (1.65, -2.9), (1.65, -3.3)], larg=0.44, seed=302)
    relief(lambda x, y: 0.2 * math.exp(-((y - 3.02) / 0.16) ** 2) * doux((2.9 - abs(x)) / 0.8), lambda x, y: max(abs(x) - 2.72, abs(y - 0.1) - 2.62), seed=31)
    C1, C2, C3 = '#e2bd8a', '#d3a56e', '#edd2a6'
    blanc, or_ = mat('#f5ead2', 0.85), mat('#e8b540', 0.25, 0.8)
    # terrasse et parvis dallé
    dal = mat_pierre('DallesPalais', '#e3cba0', '#bd9d6c', (0.34, 0.34))
    bloc_terre(5.3, 5.1, 0.1, 0, 0.1, c=C2, fruit=0.99, arr=0.03)
    pave((5.12, 4.92, 0.02), (0, 0.1, 0.1), dal)
    zt = 0.11
    z0 = zt
    # corps principal et ailes
    bloc_terre(3.3, 1.7, 1.15, 0, 1.35, z0, C1, 0.985, 0.03)
    bloc_terre(1.9, 1.35, 0.55, 0, 1.4, z0 + 1.13, C3, 0.98, 0.03)
    merlons(-1.63, 0.53, 1.63, 0.53, z0 + 1.14, C1); merlons(-1.63, 2.17, 1.63, 2.17, z0 + 1.14, C1)
    merlons(-1.6, 0.5, -1.6, 2.2, z0 + 1.14, C1); merlons(1.6, 0.5, 1.6, 2.2, z0 + 1.14, C1)
    merlons(-0.93, 0.75, 0.93, 0.75, z0 + 1.67, C3, 0.14, 0.085, 0.1); merlons(-0.93, 2.05, 0.93, 2.05, z0 + 1.67, C3, 0.14, 0.085, 0.1)
    merlons(-0.92, 0.72, -0.92, 2.08, z0 + 1.67, C3, 0.14, 0.085, 0.1); merlons(0.92, 0.72, 0.92, 2.08, z0 + 1.67, C3, 0.14, 0.085, 0.1)
    # tambour ajouré et grande coupole
    cyl(0.62, 0.36, (0, 1.4, z0 + 1.66), mat_adobe(C3), n=40)
    tournage([(0.62, 0), (0.66, 0.015), (0.66, 0.05), (0.62, 0.065)], or_, (0, 1.4, z0 + 1.96), 40, 'liston')
    for k in range(12):
        a = k * 30
        q = math.radians(a - 90)
        moucharabieh(math.cos(q) * 0.622, 1.4 + math.sin(q) * 0.622, z0 + 1.71, 0.13, 0.22, a, 'ogive', blanc)
    coupole(0, 1.4, z0 + 2.02, 0.66, '#1b8a9a', 20, 1.22)
    # iwan : grand portail de mosaïque
    pave((1.24, 0.34, 1.62), (0, 0.42, z0 + 0.81), mat_adobe(C3))
    pave((1.1, 0.02, 1.46), (0, 0.247, z0 + 0.8), mat_zellige()); pave((1.3, 0.38, 0.06), (0, 0.42, z0 + 1.64), or_)
    merlons(-0.62, 0.42, 0.62, 0.42, z0 + 1.67, C3, 0.16, 0.1, 0.12, 0.2)
    ouverture(0, 0.234, z0, 0.74, 1.24, 0, 'ogive', mat('#2a6d7c', 0.6), or_, 0.035, 0.03)
    ouverture(0, 0.226, z0, 0.62, 1.12, 0, 'ogive', mat('#caa06a', 0.8), blanc, 0.03, 0.02)
    ouverture(0, 0.215, z0, 0.34, 0.66, 0, 'outre', mat('#6b3f22', 0.7), or_, 0.03, 0.02)
    for sx in (-1, 1):
        moucharabieh(sx * 0.2, 0.218, z0 + 0.7, 0.1, 0.17, 0, 'ogive', or_)
    # arcades en rez-de-chaussée, fenêtres au-dessus, sur les quatre faces
    for sx in (-1, 1):
        for k in range(3):
            x = sx * (0.82 + 0.31 * k)
            ouverture(x, 0.505 + 0.0, z0, 0.22, 0.52, 0, 'outre', LUEUR() if k == 1 else mat('#5a3a22', 0.9), blanc, 0.03, 0.03, 'baie-arcade' if k == 1 else 'baie')
            moucharabieh(x, 0.512, z0 + 0.7, 0.15, 0.27, 0, 'ogive')
        for k in range(4):
            y = 0.8 + 0.36 * k
            ouverture(sx * 1.645, y, z0, 0.22, 0.52, sx * 90, 'outre', LUEUR() if k % 2 else mat('#5a3a22', 0.9), blanc, 0.03, 0.03, 'baie-arcade' if k % 2 else 'baie')
            moucharabieh(sx * 1.638, y, z0 + 0.7, 0.15, 0.27, sx * 90, 'ogive')
        for k in range(3):
            moucharabieh(sx * 0.942, 1.05 + 0.36 * k, z0 + 1.25, 0.15, 0.27, sx * 90, 'ogive', blanc)
    for k in range(9):
        x = -1.32 + 0.33 * k
        ouverture(x, 2.193, z0, 0.22, 0.52, 180, 'outre', LUEUR() if k % 2 else mat('#5a3a22', 0.9), blanc, 0.03, 0.03, 'baie-arcade' if k % 2 else 'baie'); moucharabieh(x, 2.188, z0 + 0.7, 0.15, 0.27, 180, 'ogive')
    for k in range(5):
        moucharabieh(-0.62 + 0.31 * k, 2.068, z0 + 1.25, 0.15, 0.27, 180, 'ogive', blanc)
    # bandeau de mosaïque
    for y, s in ((0.497, 1), (2.203, 1)):
        for x0, x1 in (((-1.6, -0.63), (0.63, 1.6)) if y < 1 else ((-1.6, 1.6),)):
            pave((x1 - x0, 0.015, 0.075), ((x0 + x1) / 2, y + (0.006 if y < 1 else -0.006), z0 + 1.07), mat_zellige())
    for sx in (-1, 1):
        pave((0.015, 1.6, 0.075), (sx * 1.63, 1.35, z0 + 1.07), mat_zellige())
    # quatre tours
    for x, y, h in ((-2.2, 2.2, 2.55), (2.2, 2.2, 2.55), (-2.2, 0.35, 2.05), (2.2, 0.35, 2.05)):
        bloc_terre(0.62, 0.62, 0.5, x, y, z0, C2, 0.96, 0.025)
        tournage([(0.27, 0.45), (0.225, h * 0.72), (0.23, h * 0.725), (0.33, h * 0.78), (0.33, h * 0.815), (0.2, h * 0.815), (0.19, h)], mat_adobe(C1), (x, y, z0), 28, 'tour')
        for zz in (0.55, h * 0.45, h * 0.7):
            t = 0.27 - 0.045 * (zz - 0.45) / (h * 0.72 - 0.45)
            tournage([(t - 0.02, 0), (t + 0.012, 0.006), (t + 0.012, 0.06), (t - 0.02, 0.066)], mat_zellige(), (x, y, z0 + zz), 28, 'bandeau')
        g = Charpente()  # balcon
        for k in range(20):
            a, b_ = k / 20 * math.tau, (k + 1) / 20 * math.tau
            p, q = Vector((x + math.cos(a) * 0.315, y + math.sin(a) * 0.315, z0 + h * 0.815)), Vector((x + math.cos(b_) * 0.315, y + math.sin(b_) * 0.315, z0 + h * 0.815))
            g.poutre(p, p + Vector((0, 0, 0.11)), 0.014); g.poutre(p + Vector((0, 0, 0.11)), q + Vector((0, 0, 0.11)), 0.02)
        g.objet('balcon', blanc)
        for k in range(4):
            q = math.radians(k * 90 - 90)
            ouverture(x + math.cos(q) * 0.197, y + math.sin(q) * 0.197, z0 + h * 0.83, 0.12, h * 0.13, k * 90, 'ogive', LUEUR(), blanc, 0.02, 0.015, 'baie-tour')
            t = 0.247
            moucharabieh(x + math.cos(q) * t, y + math.sin(q) * t, z0 + h * 0.52, 0.1, 0.2, k * 90, 'ogive', blanc)
        coupole(x, y, z0 + h - 0.005, 0.215, '#1b8a9a' if h > 2.3 else '#d9a032', 12, 1.3)
    # murs latéraux de la cour
    for sx in (-1, 1):
        bloc_terre(0.2, 2.3, 0.5, sx * 2.42, -1.15, z0, C1, 0.97, 0.02); merlons(sx * 2.42, -2.28, sx * 2.42, -0.02, z0 + 0.49, C1, 0.17, 0.1, 0.11, 0.12)
        bloc_terre(0.36, 0.36, 0.72, sx * 2.38, -2.2, z0, C2, 0.94, 0.02); coupole(sx * 2.38, -2.2, z0 + 0.71, 0.17, '#d9a032', 12, 1.15)
    # bassin en longueur, jets d'eau, parterres
    pave((0.86, 1.9, 0.09), (0, -1.15, z0 + 0.045), blanc); pave((0.74, 1.78, 0.012), (0, -1.15, z0 + 0.086), mat_zellige())
    forme_plane([(-0.31, -1.98), (0.31, -1.98), (0.31, -0.32), (-0.31, -0.32)], z0 + 0.0945, mat_couleurs_eau(), 'sol-bassin')
    for y in (-0.6, -1.15, -1.7):
        tournage([(0.05, 0), (0.02, 0.03), (0.02, 0.1), (0.1, 0.14), (0.1, 0.15), (0.03, 0.145)], blanc, (0, y, z0 + 0.09), 16, 'vasque')
        m = Masse(int(y * -100))
        for k in range(8):
            a = k / 8 * math.tau
            e = Vector((math.cos(a), math.sin(a), 0))
            m.branche([Vector((0, y, z0 + 0.24)) + e * 0.115 * t + Vector((0, 0, 0.62 * t * (1 - t) - 0.08 * t)) for t in [i / 8 for i in range(9)]], 0.0085, 0.006, lin('#e6f7f8'), 5)
        m.objet('jet')
    for sx in (-1, 1):
        pave((0.72, 1.7, 0.07), (sx * 1.18, -1.15, z0 + 0.035), blanc); pave((0.64, 1.62, 0.02), (sx * 1.18, -1.15, z0 + 0.068), mat_fondu_plein())
        for i, y in enumerate((-0.62, -1.68)):
            dattier(sx * 1.18, y, 1.25 - 0.12 * i, 0.55, 310 + i + (sx > 0) * 4, True, 0.03, 90 * sx, z0 + 0.06)
        for i, (dx, y) in enumerate(((0, -1.15), (-0.2, -0.42), (0.2, -0.42), (-0.2, -1.88), (0.2, -1.88))):
            buisson(sx * 1.18 + dx, y, 0.125, ['#3f6b34', '#548a3c', '#75a84a', '#9dc862'], 320 + i, ['#d6336c', '#f06595', '#fcc2d7'] if sx > 0 else ['#e8590c', '#fd9a3c', '#ffd08a'], 0.3, z=z0 + 0.07)
    # torchères, habitants, dromadaire richement harnaché
    for x, y in ((-0.62, -2.1), (0.62, -2.1), (-0.62, -0.12), (0.62, -0.12)):
        tournage([(0.07, 0), (0.03, 0.06), (0.025, 0.42), (0.085, 0.52), (0.09, 0.55), (0.04, 0.55)], or_, (x, y, z0), 14, 'torchere')
        nomme(cyl(0.06, 0.17, (x, y, z0 + 0.54), mat('#ff9a2e', 0.5, 0, 1.6), n=8, r2=0.005, lisse=False), 'lantern-torche')
    tapis(0, -0.05, 0.5, 0.44, 0, z=z0 + 0.012, seed=330)
    for x, y, c, t, rz in ((-0.28, -0.12, '#7a1f2b', '#e9b44c', 0), (0.28, -0.12, '#7a1f2b', '#e9b44c', 0), (0.62, -0.95, '#2b5fa3', '#f2ead8', 60), (-0.66, -1.5, '#e8dcc2', '#1f6f6b', -80), (1.95, -0.95, '#8f2f4a', '#f2ead8', -60)):
        nomade(x, y, c, t, 0.46, z0 + 0.01, rz)
    dromadaire(-0.85, -2.78, 12, 0.98, seed=331, tapis_=('#7a1f5a', '#f0c86a', '#1b8a9a')); nomade(0.0, -2.72, '#1f3f73', '#e9b44c', 0.48, 0, 80)
    agave(2.95, -2.9, 0.28, 332); agave(-2.95, -2.95, 0.25, 333); boule_cactus(0.85, -2.95, 0.15, 334); figuier(2.98, 1.2, 0.6, 335); touffes_seches([(-2.98, 0.6), (2.98, -0.6), (0.45, -3.0), (-2.98, -1.4)], 336, 0.2)


def mat_couleurs_eau():
    m = mat_eau('EauBassin'); m.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value = (0.05, 0.42, 0.5, 1)
    return m


def mat_fondu_plein():
    return mat_theme('herbe')


CATALOGUE = {
    'cactus': (d_cactus, 1, 2.6, True, 'herbe'),
    'palmeraie': (d_palmeraie, 1, 2.6, True, 'herbe'),
    'tente-berbere': (d_tente, 1, 2.6, True, 'herbe'),
    'puits': (d_puits, 1, 2.6, True, 'herbe'),
    'maison-terre': (d_maison, 1, 2.6, True, 'herbe'),
    'caravane': (d_caravane, 1, 2.6, True, 'herbe'),
    'souk': (d_souk, 1, 2.6, True, 'herbe'),
    'tours-gres': (d_aiguille, 1, 3.0, True, 'herbe'),
    'montgolfiere': (d_montgolfiere, 1, 3.6, True, 'herbe'),
    'temple-sables': (d_temple, 1, 2.6, True, 'herbe'),
    'oasis': (d_oasis, 2, 4.4, True, 'herbe'),
    'palais-sables': (d_palais, 2, 4.6, True, 'herbe'),
}

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
sens = list(SENS)
if '--sens' in argv:
    i = argv.index('--sens')
    sens = argv[i + 1].split(',')
    argv = argv[:i] + argv[i + 2:]
out = os.path.abspath(argv[0] if argv else os.path.join(ICI_D, 'out', 'desert'))
os.makedirs(out, exist_ok=True)
tout_rendre(argv[1:] or list(CATALOGUE), sens, out)
