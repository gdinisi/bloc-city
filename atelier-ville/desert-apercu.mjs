// Atelier ville — propositions de décors de désert : planche avec les noms + île de sable, jour et nuit (hors appli).
//   node atelier-ville/desert-apercu.mjs planche | jour | nuit   → apercu/desert-planche.jpg, desert-ile-jour.jpg, desert-ile-nuit.jpg
import sharp from 'sharp'
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const HERE = path.dirname(fileURLToPath(import.meta.url))
const SORTIE = path.join(HERE, 'apercu')
const NOMS = [
  ['cactus', 'Jardin de cactus', 'Commun'], ['palmeraie', 'Palmeraie', 'Commun'], ['tente-berbere', 'Tente berbère', 'Commun'],
  ['puits', 'Puits du désert', 'Commun'], ['maison-terre', 'Maison de terre', 'Rare'], ['caravane', 'Caravane', 'Rare'],
  ['souk', 'Souk aux épices', 'Rare'], ['tours-gres', 'Tours de grès', 'Rare'], ['montgolfiere', 'Montgolfière', 'Épique'],
  ['temple-sables', 'Temple ensablé', 'Épique'], ['oasis', 'Oasis · 2×2', 'Épique'], ['palais-sables', 'Palais des sables · 2×2', 'Légendaire'],
]
const COUL = { Commun: '#a9b4c4', Rare: '#6aa9ff', Épique: '#c08cf5', Légendaire: '#f7b565' }

async function planche() {
  const DIR = path.join(HERE, 'out', 'desert'), C = 520, H = 500, cols = 3
  const comps = await Promise.all(NOMS.map(async ([id, nom, rar], i) => {
    const x = (i % cols) * C, y = Math.floor(i / cols) * H
    const img = await sharp(path.join(DIR, `${id}-d.png`)).trim().resize(C - 40, H - 105, { fit: 'contain', position: 'bottom', background: '#00000000' }).png().toBuffer()
    const txt = Buffer.from(`<svg width="${C}" height="70" font-family="Segoe UI, sans-serif" text-anchor="middle"><text x="${C / 2}" y="26" font-size="24" font-weight="700" fill="#fff">${i + 1}. ${nom}</text><text x="${C / 2}" y="50" font-size="17" font-weight="600" fill="${COUL[rar]}">${rar}</text></svg>`)
    const carte = Buffer.from(`<svg width="${C}" height="${H}"><rect x="8" y="8" width="${C - 16}" height="${H - 88}" rx="18" fill="#e9c48f"/></svg>`)
    return [{ input: carte, left: x, top: y }, { input: img, left: x + 20, top: y + 16 }, { input: txt, left: x, top: y + H - 72 }]
  }))
  await sharp({ create: { width: C * cols, height: H * Math.ceil(NOMS.length / cols), channels: 4, background: '#17191d' } }).composite(comps.flat()).flatten().jpeg({ quality: 90 }).toFile(path.join(SORTIE, 'desert-planche.jpg'))
}

async function ile(nuit) {
  const OUT = path.join(HERE, nuit ? 'out-nuit' : 'out'), SOLS = path.join(OUT, 'sols')
  const TW = 40, TH = 20, PX = 7
  const terrain = []
  for (let x = 0; x < 7; x++) for (let y = 0; y < 6; y++) if (!(x === 6 && y === 0) && !(x === 0 && y === 5) && !(x === 6 && y === 5)) terrain.push([x, y])
  const bats = [
    ['palais-sables', 0, 0], ['montgolfiere', 2, 0], ['tours-gres', 3, 0], ['palmeraie', 4, 0], ['cactus', 5, 0],
    ['maison-terre', 2, 1], ['souk', 3, 1], ['oasis', 4, 1], ['maison-terre', 6, 1],
    ['palmeraie', 0, 2], ['puits', 1, 2], ['souk', 2, 2], ['caravane', 3, 2], ['cactus', 6, 2],
    ['temple-sables', 0, 3], ['caravane', 1, 3], ['maison-terre', 2, 3], ['tente-berbere', 4, 3], ['montgolfiere', 5, 3],
    ['tours-gres', 0, 4], ['tente-berbere', 1, 4], ['palmeraie', 3, 4], ['puits', 4, 4], ['temple-sables', 6, 4],
    ['cactus', 2, 5], ['caravane', 4, 5],
  ]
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
  const minY = Math.min(...P.map((p) => p[1])) - 34, maxY = Math.max(...P.map((p) => p[1])) + TH
  const W = Math.round((maxX - minX) * PX), H = Math.round((maxY - minY) * PX)
  const cache = new Map()
  const sprite = (dir, nom, sol, fichier = nom) => {
    const cle = dir + fichier
    if (!cache.has(cle)) cache.set(cle, (async () => {
      const m = JSON.parse(fs.readFileSync(path.join(dir, `${nom}.json`), 'utf8'))
      const n = sol ? 1 : m.taille
      const r = ((n * TW) / ((3 * n + (sol ? 0 : 0.6 * (n - 1))) * Math.SQRT2 * m.ppu)) * PX * (sol && !nom.startsWith('rivage') ? 1.014 : 1)
      const f = path.join(dir, `${fichier}.png`), { width } = await sharp(f).metadata()
      const { data, info } = await sharp(f).resize(Math.round(width * r)).ensureAlpha().raw().toBuffer({ resolveWithObject: true })
      return { data, w: info.width, h: info.height, ox: m.ox * r, oy: m.oy * r, n }
    })())
    return cache.get(cle)
  }
  // toile en virgule flottante : couleur, puis lumière de nuit (effacée par la silhouette de ce qui passe devant)
  const img = new Float32Array(W * H * 3), lum = new Float32Array(W * H * 3)
  const parcourir = (s, x, y, f) => {
    const [cx, cy] = proj(x, y), l = Math.round((cx - minX) * PX - s.ox), t = Math.round((cy - minY) * PX - s.oy)
    for (let j = Math.max(0, -t); j < s.h && j + t < H; j++) for (let i = Math.max(0, -l); i < s.w && i + l < W; i++) f((j * s.w + i) * 4, ((j + t) * W + i + l) * 3)
  }
  const poser = (s, x, y) => parcourir(s, x, y, (a, b) => {
    const k = s.data[a + 3] / 255
    if (k) for (let c = 0; c < 3; c++) img[b + c] = img[b + c] * (1 - k) + s.data[a + c] * k
  })
  const mm = JSON.parse(fs.readFileSync(path.join(SOLS, 'mer-motif.json'), 'utf8')), L = 3 * Math.SQRT2 * mm.ppu
  const cw = TW * PX, ch = TH * PX
  const mer = await sharp(path.join(SOLS, 'mer-motif.png')).extract({ left: Math.round(mm.ox - L / 2), top: Math.round(mm.oy - L / 4), width: Math.round(L), height: Math.round(L / 2) }).resize(cw, ch).removeAlpha().raw().toBuffer()
  const dx = Math.round(-minX * PX), dy = Math.round(-minY * PX)
  for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) {
    const a = ((((j - dy) % ch) + ch) % ch * cw + (((i - dx) % cw) + cw) % cw) * 3, b = (j * W + i) * 3
    img[b] = mer[a]; img[b + 1] = mer[a + 1]; img[b + 2] = mer[a + 2]
  }
  const parRang = (a, b) => a[0] + a[1] - b[0] - b[1]
  for (const [x, y, m] of rivages.sort(parRang)) { poser(await sprite(SOLS, `rivage-${m}`, true), x, y); poser(await sprite(SOLS, `bord-sable-${m}`, true), x, y) }
  for (const [x, y] of terrain.sort(parRang)) poser(await sprite(SOLS, `sable-${(((x * 73856093) ^ (y * 19349663)) >>> 3) % 4}`, true), x, y)
  const DIR = path.join(OUT, 'desert')
  const ord = await Promise.all(bats.map(async ([id, x, y]) => { const s = await sprite(DIR, `${id}-d`); return [x + y + (s.n - 1), id, x + (s.n - 1) / 2, y + (s.n - 1) / 2, s] }))
  for (const [, id, x, y, s] of ord.sort((a, b) => a[0] - b[0])) {
    poser(s, x, y)
    if (!nuit) continue
    const vol = await sprite(DIR, `${id}-d`, false, `${id}-d-vol`)
    parcourir(vol, x, y, (a, b) => { const q = 1 - vol.data[a + 3] / 255; if (q < 1) for (let c = 0; c < 3; c++) lum[b + c] *= q })
    const l = await sprite(DIR, `${id}-d-lum`)
    parcourir(l, x, y, (a, b) => { const k = l.data[a + 3] / 255; if (k) for (let c = 0; c < 3; c++) lum[b + c] = Math.min(255, lum[b + c] + l.data[a + c] * k) })
  }
  const res = Buffer.alloc(W * H * 3)
  for (let i = 0; i < res.length; i++) res[i] = 255 - ((255 - img[i]) * (255 - lum[i])) / 255
  await sharp(res, { raw: { width: W, height: H, channels: 3 } }).jpeg({ quality: 90 }).toFile(path.join(SORTIE, `desert-ile-${nuit ? 'nuit' : 'jour'}.jpg`))
  console.log(W, H)
}
const quoi = process.argv[2]
if (quoi === 'planche') await planche()
else await ile(quoi === 'nuit')
