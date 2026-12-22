// Morceaux d'image « raccord » : ce qui change entre le rendu normal d'un bâtiment (chemin terminé avant le bord)
// et son rendu -rac (chemin prolongé jusqu'au bord), découpé autour de chaque sortie de chemin.
import sharp from 'sharp'
import fs from 'node:fs'

const PX_CASE_HD = 900

/** Découpe les raccords d'un rendu ; renvoie leur case, leur direction et leur place (unités de la carte) */
export async function raccords({ png, rac, meta, k, sortie, empreinte, seuil = 14 }) {
  const res = []
  const cote = 3 * meta.taille + 0.6 * (meta.taille - 1)
  const u = (cote / (3 * meta.taille)) * meta.ppu // une « unité de case » en px source
  const { width, height } = await sharp(png).metadata()
  for (const [i, s] of (meta.sorties ?? []).entries()) {
    const left = Math.max(0, Math.round(s.px[0] - 0.42 * u)), top = Math.max(0, Math.round(s.px[1] - 0.28 * u))
    const w = Math.min(width - left, Math.round(0.84 * u)), h = Math.min(height - top, Math.round(0.56 * u))
    const zone = (f) => sharp(f).extract({ left, top, width: w, height: h }).ensureAlpha().raw().toBuffer()
    const [a, b] = await Promise.all([zone(png), zone(rac)])
    const masque = Buffer.alloc(w * h)
    let n = 0
    for (let p = 0; p < w * h; p++) {
      const q = p * 4
      const e = Math.max(...[0, 1, 2].map((c) => Math.abs(a[q + c] * a[q + 3] - b[q + c] * b[q + 3]) / 255), Math.abs(a[q + 3] - b[q + 3]))
      if (e > seuil) { masque[p] = 255; n++ }
    }
    const e = { c: s.case, d: s.dir, x: +((left - meta.ox) * k).toFixed(2), y: +((top - meta.oy) * k).toFixed(2), w: +(w * k).toFixed(2), h: +(h * k).toFixed(2), v: '' }
    if (n > 40) {
      // masque élargi et adouci : le morceau se fond dans l'image de dessous
      const doux = await sharp(masque, { raw: { width: w, height: h, channels: 1 } }).blur(2).linear(5, 0).blur(0.8).extractChannel(0).raw().toBuffer()
      for (let p = 0; p < w * h; p++) b[p * 4 + 3] = Math.round((b[p * 4 + 3] * doux[p]) / 255)
      const f = `${sortie}-${i}.webp`
      const r = Math.min(1, PX_CASE_HD / (3 * Math.SQRT2 * u))
      await sharp(b, { raw: { width: w, height: h, channels: 4 } }).resize(Math.round(w * r)).webp({ quality: 85, alphaQuality: 95 }).toFile(f)
      e.v = empreinte(f)
    }
    res.push(e)
  }
  return res
}

/** Traite une liste par petits groupes en parallèle */
export async function parGroupes(liste, n, f) {
  const file = [...liste]
  await Promise.all(Array.from({ length: n }, async () => { while (file.length) await f(file.shift()) }))
}
