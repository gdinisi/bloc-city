// Atelier ville — mode nuit : prépare les rendus de nuit pour l'aperçu dans l'appli (local, pas encore publié).
// node atelier-ville/nuit-appli.mjs            tout, puis écrit sprites-nuit.ts
// node atelier-ville/nuit-appli.mjs <id>…      convertit seulement ces bâtiments (à lancer en parallèle), sans écrire la table
//   out-nuit/batiments/<id>-<g|d>.png      → public/img/ville-nuit/<id>-<g|d>.webp (+ hd/)
//   out-nuit/batiments/<id>-<g|d>-vol.png  → silhouette des volumes (masque de la lumière des voisins)
//   out-nuit/batiments/<id>-<g|d>-lum.png  → couche de lumière (posée en mode écran)
//   out-nuit/sols/<sol>.png                → public/img/ville-nuit/sol/<sol>.webp (+ hd/)
//   + src/city/sprites-nuit.ts : images de nuit disponibles et cadrage des couches de lumière
import sharp from 'sharp'
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import crypto from 'node:crypto'
import { parGroupes, raccords } from './raccords.mjs'

const empreinte = (...fichiers) => {
  const h = crypto.createHash('md5')
  for (const f of fichiers) if (fs.existsSync(f)) h.update(fs.readFileSync(f))
  return h.digest('hex').slice(0, 8)
}

// image déjà exportée depuis ce rendu : on ne la réencode pas
const aJour = (source, sortie) => fs.existsSync(sortie) && fs.statSync(sortie).mtimeMs >= fs.statSync(source).mtimeMs

const HERE = path.dirname(fileURLToPath(import.meta.url))
const SRC = path.join(HERE, 'out-nuit', 'batiments')
const SRC_SOLS = path.join(HERE, 'out-nuit', 'sols')
const PUB = path.join(HERE, '..', 'public', 'img', 'ville-nuit')
for (const d of ['', 'hd', 'raccord', 'sol', 'sol/hd']) fs.mkdirSync(path.join(PUB, d), { recursive: true })
const TW = 40, ROUTE = 0.6, PX_CASE = 300, PX_CASE_HD = 900

const seuls = process.argv.slice(2)
const bats = {}
const lum = {}
const racc = {}
await parGroupes(fs.readdirSync(SRC).filter((f) => /-[gd]2?\.png$/.test(f) && (!seuls.length || seuls.includes(f.replace(/-[gd]2?\.png$/, '')))), 6, async (f) => {
  const nom = f.replace(/\.png$/, '')
  const meta = JSON.parse(fs.readFileSync(path.join(SRC, `${nom}.json`), 'utf8'))
  const n = meta.taille
  const losange = (3 * n + ROUTE * (n - 1)) * Math.SQRT2 * meta.ppu
  const k = (n * TW) / losange
  for (const [suffixe, fichier] of [['', f], ['-vol', `${nom}-vol.png`], ['-lum', `${nom}-lum.png`]]) {
    const src = path.join(SRC, fichier)
    if (!fs.existsSync(src)) continue
    const { width, height } = await sharp(src).metadata()
    // la couche de lumière est rendue en demi-définition : sa propre échelle
    const m = suffixe === '-lum' ? JSON.parse(fs.readFileSync(path.join(SRC, `${nom}-lum.json`), 'utf8')) : meta
    const ech = meta.ppu / m.ppu, kk = k * ech
    for (const [dir, px] of [['', PX_CASE], ['hd', PX_CASE_HD]]) {
      if (aJour(src, path.join(PUB, dir, `${nom}${suffixe}.webp`))) continue
      const r = Math.min(1, ((px * n) / losange) * ech)
      await sharp(src).resize(Math.round(width * r)).webp({ quality: 82, alphaQuality: 90 }).toFile(path.join(PUB, dir, `${nom}${suffixe}.webp`))
    }
    if (suffixe === '-lum') {
      lum[nom] = { w: +(width * kk).toFixed(2), h: +(height * kk).toFixed(2), ox: +(m.ox * kk).toFixed(2), oy: +(m.oy * kk).toFixed(2), v: empreinte(src) }
    }
  }
  bats[nom] = empreinte(path.join(SRC, f), path.join(SRC, `${nom}-vol.png`))
  if (meta.sorties?.length) {
    const l = await raccords({ png: path.join(SRC, f), rac: path.join(SRC, `${nom}-rac.png`), meta, k, sortie: path.join(PUB, 'raccord', nom), empreinte, seuil: 6 })
    l.forEach((r, i) => { if (r.v) racc[`${nom}-${i}`] = r.v })
  }
})
if (seuls.length) process.exit(0)
const sols = {}
for (const f of fs.readdirSync(SRC_SOLS).filter((f) => f.endsWith('.png'))) {
  const nom = f.replace(/\.png$/, '')
  const meta = JSON.parse(fs.readFileSync(path.join(SRC_SOLS, `${nom}.json`), 'utf8'))
  const L = 3 * Math.SQRT2 * meta.ppu
  const { width } = await sharp(path.join(SRC_SOLS, f)).metadata()
  if (nom === 'mer-motif') {
    const buf = await sharp(path.join(SRC_SOLS, f)).extract({ left: Math.round(meta.ox - L / 2), top: Math.round(meta.oy - L / 4), width: Math.round(L), height: Math.round(L / 2) }).png().toBuffer()
    for (const [dir, px] of [['sol', PX_CASE], ['sol/hd', PX_CASE_HD]])
      await sharp(buf).resize(Math.round(Math.min(L, px)), Math.round(Math.min(L, px) / 2)).webp({ quality: 85 }).toFile(path.join(PUB, dir, 'mer-motif.webp'))
  } else {
    for (const [dir, px] of [['sol', PX_CASE], ['sol/hd', PX_CASE_HD]]) {
      if (aJour(path.join(SRC_SOLS, f), path.join(PUB, dir, `${nom}.webp`))) continue
      const r = Math.min(1, px / L)
      await sharp(path.join(SRC_SOLS, f)).resize(Math.round(width * r)).webp({ quality: 82, alphaQuality: 90 }).toFile(path.join(PUB, dir, `${nom}.webp`))
    }
  }
  sols[nom] = empreinte(path.join(SRC_SOLS, f))
}
const ts = `// Généré par atelier-ville/nuit-appli.mjs — ne pas modifier à la main.
import type { Sprite } from './sprites'

/** Bâtiments (id-sens) et sols disponibles de nuit, avec la version de leur image ;
 * les autres gardent leur image de jour */
export const NUIT_BATS: Record<string, string> = ${JSON.stringify(Object.fromEntries(Object.entries(bats).sort()), null, 2)}
export const NUIT_SOLS: Record<string, string> = ${JSON.stringify(Object.fromEntries(Object.entries(sols).sort()), null, 2)}
/** Cadrage des couches de lumière (unités de la carte SVG, origine = centre de l'emprise) */
export const NUIT_LUM: Record<string, Sprite> = ${JSON.stringify(Object.fromEntries(Object.entries(lum).sort(([a], [b]) => (a < b ? -1 : 1))), null, 2)}
/** Raccords de chemin de nuit (clé « id-sens-numéro ») : version de l'image */
export const NUIT_RACCORDS: Record<string, string> = ${JSON.stringify(Object.fromEntries(Object.entries(racc).sort(([a], [b]) => (a < b ? -1 : 1))), null, 2)}
`
fs.writeFileSync(path.join(HERE, '..', 'src', 'city', 'sprites-nuit.ts'), ts)
console.log(`${Object.keys(bats).length} bâtiments de nuit, ${Object.keys(lum).length} couches de lumière, ${Object.keys(sols).length} sols`)
