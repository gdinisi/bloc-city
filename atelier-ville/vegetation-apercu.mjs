// Atelier ville — propositions de végétation : planche avec les noms + aperçu sur une île (hors appli).
//   node atelier-ville/vegetation-apercu.mjs   → apercu/vegetation-planche.jpg, apercu/vegetation-ile.jpg
import sharp from 'sharp'
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const HERE = path.dirname(fileURLToPath(import.meta.url))
const OUT = path.join(HERE, 'out'), VEG = path.join(OUT, 'vegetation'), SORTIE = path.join(HERE, 'apercu')
const NOMS = [
  ['cerisier', 'Cerisier en fleurs', 'Rare'], ['magnolia', 'Magnolia', 'Rare'], ['cytise', "Pluie d'or", 'Commun'],
  ['erable', 'Érable rouge', 'Commun'], ['saule', 'Saule pleureur', 'Rare'], ['glycine', 'Pergola de glycine', 'Rare'],
  ['lavande', 'Champ de lavande', 'Commun'], ['coquelicots', 'Prairie de coquelicots', 'Commun'], ['roseraie', 'Roseraie', 'Rare'],
  ['moulin', 'Moulin aux tulipes · 2×2', 'Épique'], ['jardin-japonais', 'Jardin japonais · 2×2', 'Légendaire'], ['arbre-cabane', "Cabane dans l'arbre · 2×2", 'Épique'],
]
const COUL = { Commun: '#a9b4c4', Rare: '#6aa9ff', Épique: '#c08cf5', Légendaire: '#f7b565' }

async function planche() {
  const C = 520, H = 500, cols = 3
  const comps = await Promise.all(NOMS.map(async ([id, nom, rar], i) => {
    const x = (i % cols) * C, y = Math.floor(i / cols) * H
    const img = await sharp(path.join(VEG, `${id}-d.png`)).trim().resize(C - 30, H - 90, { fit: 'contain', position: 'bottom', background: '#00000000' }).png().toBuffer()
    const txt = Buffer.from(`<svg width="${C}" height="70" font-family="Segoe UI, sans-serif" text-anchor="middle"><text x="${C / 2}" y="26" font-size="24" font-weight="700" fill="#fff">${i + 1}. ${nom}</text><text x="${C / 2}" y="50" font-size="17" font-weight="600" fill="${COUL[rar]}">${rar}</text></svg>`)
    return [{ input: img, left: x + 15, top: y + 15 }, { input: txt, left: x, top: y + H - 68 }]
  }))
  await sharp({ create: { width: C * cols, height: H * Math.ceil(NOMS.length / cols), channels: 4, background: '#17191d' } }).composite(comps.flat()).flatten().jpeg({ quality: 90 }).toFile(path.join(SORTIE, 'vegetation-planche.jpg'))
}

async function ile() {
  const TW = 40, TH = 20, PX = 7
  const terrain = []
  for (let x = 0; x < 7; x++) for (let y = 0; y < 6; y++) if (!(x === 6 && y === 0) && !(x === 0 && y === 5)) terrain.push([x, y])
  const bats = [
    ['jardin-japonais', 0, 0], ['maison-jaune', 2, 0], ['magnolia', 3, 0], ['moulin', 4, 0], ['glycine', 2, 1], ['boulangerie', 3, 1],
    ['maison-rose', 0, 2], ['cerisier', 1, 2], ['fontaine', 2, 2], ['cytise', 3, 2], ['villa', 4, 2], ['roseraie', 5, 2], ['erable', 6, 1], ['maison-bleue', 6, 2],
    ['lavande', 0, 3], ['cafe', 1, 3], ['saule', 2, 3], ['chalet', 3, 3], ['arbre-cabane', 4, 3], ['cerisier', 6, 3],
    ['erable', 0, 4], ['coquelicots', 1, 4], ['maison-jaune', 2, 4], ['cerisier', 3, 4], ['coquelicots', 6, 4],
    ['cytise', 1, 5], ['lavande', 2, 5], ['refuge', 3, 5], ['roseraie', 4, 5], ['maison-rose', 5, 5], ['magnolia', 6, 5],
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
    rivages.push([x, y, `rivage-${b.join('')}`])
  }
  const proj = (x, y) => [((x - y) * TW) / 2, ((x + y) * TH) / 2]
  const P = [...terrain, ...rivages].map(([x, y]) => proj(x, y))
  const minX = Math.min(...P.map((p) => p[0])) - TW * 0.7, maxX = Math.max(...P.map((p) => p[0])) + TW * 0.7
  const minY = Math.min(...P.map((p) => p[1])) - 30, maxY = Math.max(...P.map((p) => p[1])) + TH
  const W = Math.round((maxX - minX) * PX), H = Math.round((maxY - minY) * PX)
  const cache = new Map()
  const sprite = (dir, nom, sol) => {
    const cle = dir + nom
    if (!cache.has(cle)) cache.set(cle, (async () => {
      const m = JSON.parse(fs.readFileSync(path.join(dir, `${nom}.json`), 'utf8'))
      const n = sol ? 1 : m.taille
      const r = ((n * TW) / ((3 * n + (sol ? 0 : 0.6 * (n - 1))) * Math.SQRT2 * m.ppu)) * PX
      const f = path.join(dir, `${nom}.png`), { width } = await sharp(f).metadata()
      return { buf: await sharp(f).resize(Math.round(width * r)).png().toBuffer(), ox: m.ox * r, oy: m.oy * r, n }
    })())
    return cache.get(cle)
  }
  const SOLS = path.join(OUT, 'sols')
  const mm = JSON.parse(fs.readFileSync(path.join(SOLS, 'mer-motif.json'), 'utf8')), L = 3 * Math.SQRT2 * mm.ppu
  const cell = await sharp(path.join(SOLS, 'mer-motif.png')).extract({ left: Math.round(mm.ox - L / 2), top: Math.round(mm.oy - L / 4), width: Math.round(L), height: Math.round(L / 2) }).resize(TW * PX, TH * PX).png().toBuffer()
  const elts = []
  for (const [x, y, nom] of rivages) elts.push([x + y, SOLS, nom, x, y, true])
  for (const [x, y] of terrain) elts.push([x + y, SOLS, (x * 7 + y * 13) % 3 === 0 ? 'herbe-1' : 'herbe-0', x, y, true])
  for (const [id, x, y] of bats) {
    const dir = fs.existsSync(path.join(VEG, `${id}-d.png`)) ? VEG : path.join(OUT, 'batiments')
    const s = await sprite(dir, `${id}-d`)
    elts.push([x + y + 2 * (s.n - 1) + 0.0005, dir, `${id}-d`, x + (s.n - 1) / 2, y + (s.n - 1) / 2, false])
  }
  elts.sort((a, b) => a[0] - b[0])
  const couches = await Promise.all(elts.map(async ([, dir, nom, x, y, sol]) => {
    const s = await sprite(dir, nom, sol), [cx, cy] = proj(x, y)
    return { input: s.buf, left: Math.round((cx - minX) * PX - s.ox), top: Math.round((cy - minY) * PX - s.oy) }
  }))
  const img = await sharp({ create: { width: W, height: H, channels: 4, background: '#1d5f8c' } }).composite([{ input: cell, tile: true, left: Math.round(-minX * PX) % (TW * PX), top: Math.round(-minY * PX) % (TH * PX) }, ...couches]).png().toBuffer()
  await sharp(img).flatten().jpeg({ quality: 90 }).toFile(path.join(SORTIE, 'vegetation-ile.jpg'))
  console.log(W, H)
}
await Promise.all([planche(), ile()])
