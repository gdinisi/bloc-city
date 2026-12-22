// Atelier ville — propositions de décors de volcan : planche avec les noms + île volcanique (avec falaises et bout de prairie), jour et nuit (hors appli).
//   node atelier-ville/volcan-apercu.mjs planche | jour | nuit   → apercu/volcan-planche.jpg, volcan-ile-jour.jpg, volcan-ile-nuit.jpg
import sharp from 'sharp'
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const HERE = path.dirname(fileURLToPath(import.meta.url))
const SORTIE = path.join(HERE, 'apercu')
const NOMS = [
  ['geyser', 'Geyser', 'Commun'], ['orgues-basalte', 'Orgues de basalte', 'Commun'], ['mare-lave', 'Mare de lave', 'Commun'],
  ['arbres-braise', 'Arbres de braise', 'Commun'], ['source-chaude', 'Source chaude', 'Rare'], ['forge-volcan', 'Forge du volcan', 'Rare'],
  ['nid-dragon', 'Nid de dragon', 'Rare'], ['station-volcan', 'Station des vulcanologues', 'Rare'], ['cascade-lave', 'Cascade de lave', 'Épique'],
  ['temple-feu', 'Temple du feu', 'Épique'], ['dragon', 'Dragon et son trésor · 2×2', 'Épique'], ['grand-volcan', 'Grand volcan · 2×2', 'Légendaire'],
]
const COUL = { Commun: '#a9b4c4', Rare: '#6aa9ff', Épique: '#c08cf5', Légendaire: '#f7b565' }

async function planche() {
  const DIR = path.join(HERE, 'out', 'volcan'), C = 520, H = 500, cols = 3
  const comps = await Promise.all(NOMS.map(async ([id, nom, rar], i) => {
    const x = (i % cols) * C, y = Math.floor(i / cols) * H
    const img = await sharp(path.join(DIR, `${id}-d.png`)).trim().resize(C - 40, H - 105, { fit: 'contain', position: 'bottom', background: '#00000000' }).png().toBuffer()
    const txt = Buffer.from(`<svg width="${C}" height="70" font-family="Segoe UI, sans-serif" text-anchor="middle"><text x="${C / 2}" y="26" font-size="24" font-weight="700" fill="#fff">${i + 1}. ${nom}</text><text x="${C / 2}" y="50" font-size="17" font-weight="600" fill="${COUL[rar]}">${rar}</text></svg>`)
    const carte = Buffer.from(`<svg width="${C}" height="${H}"><rect x="8" y="8" width="${C - 16}" height="${H - 88}" rx="18" fill="#8d7d79"/></svg>`)
    return [{ input: carte, left: x, top: y }, { input: img, left: x + 20, top: y + 16 }, { input: txt, left: x, top: y + H - 72 }]
  }))
  await sharp({ create: { width: C * cols, height: H * Math.ceil(NOMS.length / cols), channels: 4, background: '#17191d' } }).composite(comps.flat()).flatten().jpeg({ quality: 90 }).toFile(path.join(SORTIE, 'volcan-planche.jpg'))
}

async function ile(nuit) {
  const OUT = path.join(HERE, nuit ? 'out-nuit' : 'out'), SOLS = path.join(OUT, 'sols')
  const TW = 40, TH = 20, PX = 7
  const terrain = []
  for (let x = 0; x < 7; x++) for (let y = 0; y < 6; y++) if (!(x === 6 && y === 0) && !(x === 0 && y === 5) && !(x === 6 && y === 5)) terrain.push([x, y])
  const bats = [
    ['grand-volcan', 0, 0], ['cascade-lave', 2, 0], ['orgues-basalte', 3, 0], ['arbres-braise', 2, 1], ['nid-dragon', 3, 1],
    ['temple-feu', 4, 0], ['station-volcan', 5, 0], ['dragon', 4, 1], ['forge-volcan', 6, 1], ['arbres-braise', 6, 2],
    ['mare-lave', 0, 2], ['geyser', 3, 2],
    ['station-volcan', 0, 3], ['forge-volcan', 1, 3], ['temple-feu', 2, 3], ['arbres-braise', 3, 3], ['source-chaude', 4, 3], ['geyser', 5, 3], ['orgues-basalte', 6, 3],
    ['geyser', 0, 4], ['source-chaude', 1, 4], ['nid-dragon', 2, 4], ['cascade-lave', 3, 4], ['mare-lave', 5, 4],
    ['arbres-braise', 1, 5], ['mare-lave', 3, 5],
  ]
  const STEP = 7
  const elev = (x, y) => (x >= 0 && y >= 0 && x <= 3 && y <= 1 ? 2 : 0)
  const HERBE = new Set(['4,5', '5,5', '6,4'])
  const solDe = (x, y) => (HERBE.has(`${x},${y}`) ? 'herbe' : 'volcan')
  const terre = new Set(terrain.map(String))
  const V = [[1, 0], [0, 1], [-1, 0], [0, -1], [1, 1], [-1, 1], [-1, -1], [1, -1]]
  const rivages = [], vus = new Set()
  for (const [lx, ly] of terrain) for (const [dx, dy] of V) {
    const x = lx + dx, y = ly + dy, k = `${x},${y}`
    if (vus.has(k) || terre.has(k)) continue
    vus.add(k)
    const b = V.map(([ax, ay]) => (terre.has(`${x + ax},${y + ay}`) ? '1' : '0'))
    for (const [c, i, j] of [[4, 0, 1], [5, 2, 1], [6, 2, 3], [7, 0, 3]]) if (b[i] === '1' || b[j] === '1') b[c] = '0'
    rivages.push([x, y, b.join('')])
  }
  const proj = (x, y) => [((x - y) * TW) / 2, ((x + y) * TH) / 2]
  const P = [...terrain, ...rivages].map(([x, y]) => proj(x, y))
  const minX = Math.min(...P.map((p) => p[0])) - TW * 0.7, maxX = Math.max(...P.map((p) => p[0])) + TW * 0.7
  const minY = Math.min(...P.map((p) => p[1])) - 52, maxY = Math.max(...P.map((p) => p[1])) + TH
  const W = Math.round((maxX - minX) * PX), H = Math.round((maxY - minY) * PX)
  const cache = new Map()
  const sprite = (dir, nom, sol, fichier = nom) => {
    const cle = dir + fichier
    if (!cache.has(cle)) cache.set(cle, (async () => {
      const m = JSON.parse(fs.readFileSync(path.join(dir, `${nom}.json`), 'utf8'))
      const n = sol ? 1 : m.taille
      const r = ((n * TW) / ((3 * n + (sol ? 0 : 0.6 * (n - 1))) * Math.SQRT2 * m.ppu)) * PX * (/^(volcan|herbe|bord)-/.test(nom) ? 1.014 : 1)
      const f = path.join(dir, `${fichier}.png`), { width } = await sharp(f).metadata()
      const { data, info } = await sharp(f).resize(Math.round(width * r)).ensureAlpha().raw().toBuffer({ resolveWithObject: true })
      return { data, w: info.width, h: info.height, ox: m.ox * r, oy: m.oy * r, n }
    })())
    return cache.get(cle)
  }
  // toile en virgule flottante : couleur, puis lumière de nuit (effacée par la silhouette de ce qui passe devant)
  const img = new Float32Array(W * H * 3), lum = new Float32Array(W * H * 3)
  const parcourir = (s, x, y, f, e = 0) => {
    const [cx, cy0] = proj(x, y), cy = cy0 - e * STEP, l = Math.round((cx - minX) * PX - s.ox), t = Math.round((cy - minY) * PX - s.oy)
    for (let j = Math.max(0, -t); j < s.h && j + t < H; j++) for (let i = Math.max(0, -l); i < s.w && i + l < W; i++) f((j * s.w + i) * 4, ((j + t) * W + i + l) * 3)
  }
  const poser = (s, x, y, e = 0) => parcourir(s, x, y, (a, b) => {
    const k = s.data[a + 3] / 255
    if (k) for (let c = 0; c < 3; c++) img[b + c] = img[b + c] * (1 - k) + s.data[a + c] * k
  }, e)
  const mm = JSON.parse(fs.readFileSync(path.join(SOLS, 'mer-motif.json'), 'utf8')), L = 3 * Math.SQRT2 * mm.ppu
  const cw = TW * PX, ch = TH * PX
  const mer = await sharp(path.join(SOLS, 'mer-motif.png')).extract({ left: Math.round(mm.ox - L / 2), top: Math.round(mm.oy - L / 4), width: Math.round(L), height: Math.round(L / 2) }).resize(cw, ch).removeAlpha().raw().toBuffer()
  const dx = Math.round(-minX * PX), dy = Math.round(-minY * PX)
  for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) {
    const a = ((((j - dy) % ch) + ch) % ch * cw + (((i - dx) % cw) + cw) % cw) * 3, b = (j * W + i) * 3
    img[b] = mer[a]; img[b + 1] = mer[a + 1]; img[b + 2] = mer[a + 2]
  }
  const parRang = (a, b) => a[0] + a[1] - b[0] - b[1]
  const masque = (x, y, ok) => {
    const b = V.map(([ax, ay]) => (ok(x + ax, y + ay) ? '1' : '0'))
    for (const [c, i, j] of [[4, 0, 1], [5, 2, 1], [6, 2, 3], [7, 0, 3]]) if (b[i] === '1' || b[j] === '1') b[c] = '0'
    return b.join('')
  }
  const debord = async (id, x, y) => {
    const m = masque(x, y, (a, b) => terre.has(`${a},${b}`) && elev(a, b) === 0 && solDe(a, b) === id)
    if (m !== '00000000') poser(await sprite(SOLS, `bord-${id}-${m}`, true), x, y)
  }
  const plan = [] // [profondeur, dessin]
  for (const [x, y, m] of rivages.sort(parRang)) { poser(await sprite(SOLS, `rivage-${m}`, true), x, y); await debord('herbe', x, y); await debord('volcan', x, y) }
  for (const [x, y] of terrain.sort(parRang)) {
    const e = elev(x, y), id = solDe(x, y)
    const tuile = await sprite(SOLS, `${id}-${(((x * 73856093) ^ (y * 19349663)) >>> 3) % 4}`, true)
    if (!e) { poser(tuile, x, y); if (id === 'herbe') await debord('volcan', x, y); continue }
    const hD = e - elev(x + 1, y), hG = e - elev(x, y + 1)
    const f = hG && hD ? `c-${hG}-${hD}` : hG ? `g-${hG}` : hD ? `d-${hD}` : ''
    const roche = f && await sprite(SOLS, `falaise-volcan-${f}`, true)
    plan.push([x + y, () => { poser(tuile, x, y, e); if (roche) poser(roche, x, y, e) }])
    for (const [h, c] of [[hG, 'g'], [hD, 'd']]) if (h) { const p = await sprite(SOLS, `pied-volcan-${c}`, true); plan.push([x + y + 1.0002, () => poser(p, x, y, e - h)]) }
  }
  const DIR = path.join(OUT, 'volcan')
  const ord = await Promise.all(bats.map(async ([id, x, y]) => { const s = await sprite(DIR, `${id}-d`); return [x + y + (s.n - 1), id, x + (s.n - 1) / 2, y + (s.n - 1) / 2, s] }))
  for (const [k, id, x, y, s] of ord) {
    const e = elev(Math.floor(x), Math.floor(y))
    const vol = nuit && await sprite(DIR, `${id}-d`, false, `${id}-d-vol`), l = nuit && await sprite(DIR, `${id}-d-lum`)
    plan.push([k + 0.3 + 1, () => {
      poser(s, x, y, e)
      if (!nuit) return
      parcourir(vol, x, y, (a, b) => { const q = 1 - vol.data[a + 3] / 255; if (q < 1) for (let c = 0; c < 3; c++) lum[b + c] *= q }, e)
      parcourir(l, x, y, (a, b) => { const k = l.data[a + 3] / 255; if (k) for (let c = 0; c < 3; c++) lum[b + c] = Math.min(255, lum[b + c] + l.data[a + c] * k) }, e)
    }])
  }
  for (const [, dessin] of plan.sort((a, b) => a[0] - b[0])) dessin()
  const res = Buffer.alloc(W * H * 3)
  for (let i = 0; i < res.length; i++) res[i] = 255 - ((255 - img[i]) * (255 - lum[i])) / 255
  await sharp(res, { raw: { width: W, height: H, channels: 3 } }).jpeg({ quality: 90 }).toFile(path.join(SORTIE, `volcan-ile-${nuit ? 'nuit' : 'jour'}.jpg`))
  console.log(W, H)
}
const quoi = process.argv[2]
if (quoi === 'planche') await planche()
else await ile(quoi === 'nuit')
