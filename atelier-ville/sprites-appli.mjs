// Atelier ville — prépare les rendus Blender pour l'appli.
// node atelier-ville/sprites-appli.mjs
//   out/batiments/<id>-<g|d>.png  →  public/img/ville/<id>-<g|d>.webp      (carte, résolution normale)
//                                    public/img/ville/hd/<id>-<g|d>.webp   (carte zoomée de près)
//                                    public/img/ville/mini/<id>-<g|d>.webp (vignettes, rognées)
//   out/sols/<sol>.png               →  public/img/ville/sol/<sol>.webp (+ hd/) : sols des cases et rues pavées
//   + src/city/sprites.ts : taille et origine de chaque image, en unités de la carte SVG
// Une case (3 unités Blender) = TW de large sur la carte ; un bâtiment de n cases occupe exactement n cases.
import sharp from 'sharp'
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import crypto from 'node:crypto'
import { parGroupes, raccords } from './raccords.mjs'

// version courte d'une image (empreinte du rendu source) : ajoutée à l'URL (?v=…), elle force le
// téléphone à retélécharger une image modifiée malgré le cache de l'appli (CacheFirst)
const empreinte = (...fichiers) => {
  const h = crypto.createHash('md5')
  for (const f of fichiers) h.update(fs.readFileSync(f))
  return h.digest('hex').slice(0, 8)
}

// image déjà exportée depuis ce rendu : on ne la réencode pas
const aJour = (source, sortie) => fs.existsSync(sortie) && fs.statSync(sortie).mtimeMs >= fs.statSync(source).mtimeMs

const HERE = path.dirname(fileURLToPath(import.meta.url))
const SRC = path.join(HERE, 'out', 'batiments')
const SRC_SOLS = path.join(HERE, 'out', 'sols')
const PUB = path.join(HERE, '..', 'public', 'img', 'ville')
for (const d of ['', 'hd', 'mini', 'raccord', 'sol', 'sol/hd']) fs.mkdirSync(path.join(PUB, d), { recursive: true })

const TW = 40 // largeur d'une case dans la carte SVG
const ROUTE = 0.6
const PX_CASE = 300 // largeur (px) du losange d'une case : image normale
const PX_CASE_HD = 900 // … image haute définition
const MINI = 192

const ids = [...new Set(fs.readdirSync(SRC).filter((f) => /-[gd]2?\.png$/.test(f)).map((f) => f.replace(/-[gd]2?\.png$/, '')))].sort()
const table = {}
const SENS = ['g', 'd', 'g2', 'd2']
const racc = {}
let poids = 0
await parGroupes(ids, 6, async (id) => {
  for (const sens of SENS) {
    const fichier = path.join(SRC, `${id}-${sens}.png`)
    const meta = JSON.parse(fs.readFileSync(path.join(SRC, `${id}-${sens}.json`), 'utf8'))
    const { width, height } = await sharp(fichier).metadata()
    const n = meta.taille
    const cote = 3 * n + ROUTE * (n - 1)
    const losange = cote * Math.SQRT2 * meta.ppu // largeur du losange de l'emprise, en px source
    const k = (n * TW) / losange // unités SVG par px source : l'emprise occupe exactement n cases côte à côte
    if (sens === 'd') table[id] = { w: +(width * k).toFixed(2), h: +(height * k).toFixed(2), ox: +(meta.ox * k).toFixed(2), oy: +(meta.oy * k).toFixed(2), v: empreinte(...SENS.map((s) => path.join(SRC, `${id}-${s}.png`))) }
    const rac = path.join(SRC, `${id}-${sens}-rac.png`)
    if (meta.sorties?.length) racc[`${id}-${sens}`] = await raccords({ png: fichier, rac, meta, k, sortie: path.join(PUB, 'raccord', `${id}-${sens}`), empreinte })
    for (const [dir, px] of [['', PX_CASE], ['hd', PX_CASE_HD]]) {
      const r = Math.min(1, (px * n) / losange)
      const sortie = path.join(PUB, dir, `${id}-${sens}.webp`)
      if (!aJour(fichier, sortie)) await sharp(fichier).resize(Math.round(width * r)).webp({ quality: 80, alphaQuality: 90, effort: 5 }).toFile(sortie)
      poids += dir === '' ? fs.statSync(sortie).size : 0
    }
    if (aJour(fichier, path.join(PUB, 'mini', `${id}-${sens}.webp`))) continue
    await sharp(await sharp(fichier).trim({ threshold: 1 }).png().toBuffer())
      .resize(MINI, MINI, { fit: 'contain', background: { r: 0, g: 0, b: 0, alpha: 0 } })
      .webp({ quality: 82, alphaQuality: 90 })
      .toFile(path.join(PUB, 'mini', `${id}-${sens}.webp`))
  }
})
const trie = (o) => Object.fromEntries(Object.entries(o).sort(([a], [b]) => (a < b ? -1 : 1)))
// Sols et rues
const sols = {}
for (const f of fs.readdirSync(SRC_SOLS).filter((f) => f.endsWith('.png'))) {
  const nom = f.replace(/\.png$/, '')
  const meta = JSON.parse(fs.readFileSync(path.join(SRC_SOLS, `${nom}.json`), 'utf8'))
  const { width, height } = await sharp(path.join(SRC_SOLS, f)).metadata()
  if (nom === 'mer-motif') {
    // cellule exacte (TW × TH) d'une texture périodique : répétée en motif sous toute la carte
    const L = 3 * Math.SQRT2 * meta.ppu, Hc = L / 2
    const cell = sharp(path.join(SRC_SOLS, f)).extract({ left: Math.round(meta.ox - L / 2), top: Math.round(meta.oy - Hc / 2), width: Math.round(L), height: Math.round(Hc) })
    const buf = await cell.png().toBuffer()
    for (const [dir, px] of [['sol', PX_CASE], ['sol/hd', PX_CASE_HD]])
      await sharp(buf).resize(Math.round(Math.min(L, px)), Math.round(Math.min(L, px) / 2)).webp({ quality: 85 }).toFile(path.join(PUB, dir, 'mer-motif.webp'))
    sols[nom] = { w: TW, h: TW / 2, ox: TW / 2, oy: TW / 4, v: empreinte(path.join(SRC_SOLS, f)) }
    continue
  }
  const k = TW / (3 * Math.SQRT2 * meta.ppu)
  sols[nom] = { w: +(width * k).toFixed(2), h: +(height * k).toFixed(2), ox: +(meta.ox * k).toFixed(2), oy: +(meta.oy * k).toFixed(2), v: empreinte(path.join(SRC_SOLS, f)) }
  for (const [dir, px] of [['sol', PX_CASE], ['sol/hd', PX_CASE_HD]]) {
    if (aJour(path.join(SRC_SOLS, f), path.join(PUB, dir, `${nom}.webp`))) continue
    const r = Math.min(1, px / (3 * Math.SQRT2 * meta.ppu))
    await sharp(path.join(SRC_SOLS, f)).resize(Math.round(width * r)).webp({ quality: 82, alphaQuality: 90, effort: 5 }).toFile(path.join(PUB, dir, `${nom}.webp`))
  }
}
const ts = `// Généré par atelier-ville/sprites-appli.mjs — ne pas modifier à la main.
// Rendus Blender des bâtiments : taille (w, h) et origine (ox, oy = centre de l'emprise au sol)
// en unités de la carte SVG (une case = ${TW} de large). Images : public/img/ville/<id>-<g|d>.webp
// (sens : d = façade en bas à droite, par défaut ; g2 = haut droite ; d2 = haut gauche ; g = bas gauche).
export interface Sprite {
  w: number
  h: number
  ox: number
  oy: number
  /** version de l'image (à mettre dans l'URL pour contourner le cache) */
  v: string
}

export const SPRITES: Record<string, Sprite> = ${JSON.stringify(trie(table), null, 2)}

/** Sortie de chemin d'un bâtiment (clé « id-sens ») : case de l'emprise (c), direction du voisin (d), et morceau
 * d'image qui prolonge le chemin jusqu'au bord (place par rapport au centre ; v vide = caché derrière le bâtiment) */
export interface Raccord {
  c: [number, number]
  d: [number, number]
  x: number
  y: number
  w: number
  h: number
  v: string
}

export const RACCORDS: Record<string, Raccord[]> = {
${Object.entries(trie(racc)).map(([n, l]) => `  '${n}': ${JSON.stringify(l)},`).join('\n')}
}

/** Sols des cases (herbe, eau…) et rues pavées entre les cases (route-x, route-y, carrefour) */
export const SOLS: Record<string, Sprite> = ${JSON.stringify(sols, null, 2)}
`
fs.writeFileSync(path.join(HERE, '..', 'src', 'city', 'sprites.ts'), ts)
console.log(`${ids.length} bâtiments, images normales : ${(poids / 1e6).toFixed(2)} Mo`)
