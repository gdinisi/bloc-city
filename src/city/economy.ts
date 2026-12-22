import type { Session, SessionType } from '../types'
import type { Building, BuildingCat, Rarity, Sol } from './buildings'
import { BUILDINGS, BY_FRAGMENTS, DROPPABLE, MAX_ELEVATION, RARITIES, buildingById, cityLevel, gridSizeFor, sizeOf } from './buildings'

export type PackKind = 'seance' | 'bonus' | 'coffre' | 'bienvenue'

export interface Pack {
  id: string
  kind: PackKind
  /** Type de séance qui a rapporté le pack (oriente un peu son contenu) */
  sessionType?: SessionType
  createdAt: string
}

export interface Placed {
  uid: string
  id: string
  /** Case du coin arrière (la plus en haut) de l'emprise */
  x: number
  y: number
  /** Quart de tour : façade vers la gauche (vrai) ou la droite (faux) */
  flip: boolean
  /** Demi-tour en plus : le bâtiment est vu de dos */
  dos?: boolean
}

/** Orientation d'un bâtiment, côté de l'écran où regarde sa façade :
 * d = bas droite (par défaut), g2 = haut droite, d2 = haut gauche, g = bas gauche */
export type Sens = 'd' | 'g2' | 'd2' | 'g'
const TOUR: Sens[] = ['d', 'g2', 'd2', 'g']
/** Orientation suivante, un quart de tour plus loin */
export const sensSuivant = (s: Sens): Sens => TOUR[(TOUR.indexOf(s) + 1) % 4]
export const sensDe = (p: Pick<Placed, 'flip' | 'dos'>): Sens => `${p.flip ? 'g' : 'd'}${p.dos ? '2' : ''}` as Sens
const versSens = (s: Sens) => ({ flip: s[0] === 'g', dos: s.length === 2 })

export interface CityState {
  placed: Placed[]
  /** Bâtiments possédés mais pas encore posés */
  inventory: Record<string, number>
  /** Fragments en cours d'assemblage */
  fragments: Record<string, number>
  coins: number
  packs: Pack[]
  lastChestAt: string | null
  /** Séances déjà récompensées par un pack */
  rewarded: string[]
  /** Bâtiments déjà obtenus au moins une fois */
  discovered: string[]
  /** Ancien sol des chemins entre les cases (plus utilisé, gardé pour les vieilles sauvegardes) */
  ground: Record<string, string>
  /** Sol peint case par case, clé "x,y" (sinon : sol apporté par le décor posé, sinon sol de l'île) */
  sols?: Record<string, Sol>
  /** Sol de toute l'île (prairie par défaut) */
  solIle?: Sol
  /** Relief, clé "x,y" -> hauteur (0 à MAX_ELEVATION) */
  elevation: Record<string, number>
  /** Textures débloquées par des quêtes */
  textures: string[]
  /** Quêtes déjà récupérées (clés uniques) */
  claimed: string[]
  /** Rangées ajoutées à l'île (ancienne version, remplacé par `land`) */
  extension?: number
  /** Cases de l'île ("x,y", coordonnées libres, éventuellement négatives) ; absent = île carrée selon le niveau */
  land?: string[]
}

export type Card =
  | { kind: 'building'; id: string; isNew: boolean; coins: number }
  | { kind: 'fragment'; id: string; n: number; have: number; need: number; assembled: boolean; coins: number }

export const CHEST_EVERY_MS = 6 * 60 * 60 * 1000

export const PACK_INFO: Record<PackKind, { label: string; emoji: string; color: string; cards: number; hint: string }> = {
  seance: { label: 'Pack de séance', emoji: '🎁', color: '#ff8a3d', cards: 3, hint: '3 cartes' },
  bonus: { label: 'Pack bonus', emoji: '💎', color: '#9b51e0', cards: 4, hint: '4 cartes dont 1 rare minimum' },
  coffre: { label: 'Coffre du jour', emoji: '🧰', color: '#2f80ed', cards: 1, hint: '1 carte ou des fragments + des pièces' },
  bienvenue: { label: 'Pack de bienvenue', emoji: '🎉', color: '#2ecc71', cards: 3, hint: 'Tes premiers bâtiments' },
}

const uid = () =>
  typeof crypto !== 'undefined' && 'randomUUID' in crypto ? crypto.randomUUID() : `${Date.now()}-${Math.random().toString(36).slice(2)}`

export const newCity = (): CityState => ({
  placed: [],
  inventory: {},
  fragments: {},
  coins: 0,
  packs: [{ id: uid(), kind: 'bienvenue', createdAt: new Date().toISOString() }],
  lastChestAt: null,
  rewarded: [],
  discovered: [],
  ground: {},
  elevation: {},
  textures: [],
  claimed: [],
})

/** Complète une ville sauvegardée avec une ancienne version */
export const migrateCity = (c: Partial<CityState>): CityState => ({ ...newCity(), packs: [], ...c } as CityState)

/** Une séance longue ou intense rapporte un pack bonus */
export const packKindFor = (s: Session): PackKind =>
  s.durationMin >= 90 || s.rpe >= 8 || (s.guided?.level ?? 0) >= 7 ? 'bonus' : 'seance'

/** Ajoute un pack pour chaque séance d'entraînement pas encore récompensée */
export function rewardSessions(city: CityState, sessions: Session[]): CityState {
  const fresh = sessions.filter((s) => s.type !== 'repos' && !city.rewarded.includes(s.id))
  if (!fresh.length) return city
  return {
    ...city,
    rewarded: [...city.rewarded, ...fresh.map((s) => s.id)],
    packs: [...city.packs, ...fresh.map((s) => ({ id: uid(), kind: packKindFor(s), sessionType: s.type, createdAt: new Date().toISOString() }))],
  }
}

export const ownedCount = (city: CityState, id: string) => (city.inventory[id] ?? 0) + city.placed.filter((p) => p.id === id).length

export const population = (city: CityState) => city.placed.reduce((sum, p) => sum + RARITIES[buildingById(p.id)?.rarity ?? 'commun'].pop, 0)

export const levelOf = (city: CityState) => cityLevel(population(city))
/** Nombre maximal de cases de l'île */
export const MAX_CASES = 2500
/** Côté de l'île carrée de départ (selon le niveau) */
export const gridOf = (city: CityState) => Math.min(50, gridSizeFor(levelOf(city)) + (city.extension ?? 0))

/** Cases de l'île : la liste choisie par le joueur, sinon le carré de départ (qui grandit avec le niveau) */
export const landOf = (city: CityState): Set<string> => {
  if (city.land) return new Set(city.land)
  const g = gridOf(city)
  const set = new Set<string>()
  for (let y = 0; y < g; y++) for (let x = 0; x < g; x++) set.add(`${x},${y}`)
  return set
}

const VOISINS: [number, number][] = [[1, 0], [-1, 0], [0, 1], [0, -1]]

/** Emplacements où l'on peut ajouter une case (à côté de l'île) */
export function landCandidates(city: CityState): string[] {
  const land = landOf(city)
  const out = new Set<string>()
  for (const k of land) {
    const [x, y] = k.split(',').map(Number)
    for (const [dx, dy] of VOISINS) {
      const n = `${x + dx},${y + dy}`
      if (!land.has(n)) out.add(n)
    }
  }
  return [...out]
}

/** Ajoute une case à l'île (collée à une case existante) */
export function addCase(city: CityState, x: number, y: number): CityState {
  const land = landOf(city)
  const k = `${x},${y}`
  if (land.has(k) || land.size >= MAX_CASES) return city
  if (!VOISINS.some(([dx, dy]) => land.has(`${x + dx},${y + dy}`))) return city
  return { ...city, land: [...land, k] }
}

/** Enlève une case vide de l'île (jamais la dernière, jamais sous un bâtiment) */
export function removeCase(city: CityState, x: number, y: number): CityState {
  const land = landOf(city)
  const k = `${x},${y}`
  if (!land.has(k) || land.size <= 1 || occupiedTiles(city).has(k)) return city
  land.delete(k)
  const elevation = { ...city.elevation }
  delete elevation[k]
  const sols = { ...city.sols }
  delete sols[k]
  return { ...city, land: [...land], elevation, sols }
}

/** Sol de chaque case : peint par le joueur, sinon apporté par le décor posé dessus, sinon celui de l'île */
export function solsDe(city: CityState): (k: string) => Sol {
  const decors = new Map<string, Sol>()
  for (const p of city.placed) {
    const b = buildingById(p.id)
    if (b?.sol) for (const k of footprint(p.x, p.y, sizeOf(b))) decors.set(k, b.sol)
  }
  return (k) => city.sols?.[k] ?? decors.get(k) ?? city.solIle ?? 'herbe'
}

/** Cases qui vont ensemble : celles du grand bâtiment posé là, sinon la case seule */
function casesLiees(city: CityState, x: number, y: number) {
  const sous = city.placed.find((p) => {
    const s = sizeOf(buildingById(p.id)!)
    return s > 1 && x >= p.x && x < p.x + s && y >= p.y && y < p.y + s
  })
  return sous ? footprint(sous.x, sous.y, sizeOf(buildingById(sous.id)!)) : [`${x},${y}`]
}

/** Peint le sol d'une case (de toute l'emprise, sous un grand bâtiment) */
export function peindreSol(city: CityState, x: number, y: number, sol: Sol): CityState {
  const sols = { ...city.sols }
  for (const k of casesLiees(city, x, y)) sols[k] = sol
  return { ...city, sols }
}

/** Change le sol de toute l'île (les décors qui apportent leur sol le gardent) */
export const peindreIle = (city: CityState, sol: Sol): CityState => ({ ...city, solIle: sol, sols: {} })

export const chestReadyAt = (city: CityState) => (city.lastChestAt ? new Date(city.lastChestAt).getTime() + CHEST_EVERY_MS : 0)

export const fragmentsNeeded = (b: Building) => RARITIES[b.rarity].fragments
export const isFragmented = (b: Building) => BY_FRAGMENTS.includes(b.rarity)

/* ---------- Gains ---------- */

type Mutable = CityState

function giveBuilding(c: Mutable, id: string): Card {
  const b = buildingById(id)!
  if (ownedCount(c, id) >= RARITIES[b.rarity].max) {
    const coins = RARITIES[b.rarity].coins
    c.coins += coins
    return { kind: 'building', id, isNew: false, coins }
  }
  const isNew = !c.discovered.includes(id)
  c.inventory[id] = (c.inventory[id] ?? 0) + 1
  if (isNew) c.discovered.push(id)
  return { kind: 'building', id, isNew, coins: 0 }
}

/** Ajoute des fragments ; le bâtiment s'assemble tout seul quand il y en a assez */
function giveFragments(c: Mutable, id: string, n: number): Card {
  const b = buildingById(id)!
  const need = fragmentsNeeded(b)
  if (ownedCount(c, id) >= RARITIES[b.rarity].max) {
    const coins = Math.round((RARITIES[b.rarity].coins * n) / 2)
    c.coins += coins
    return { kind: 'fragment', id, n, have: need, need, assembled: false, coins }
  }
  let have = (c.fragments[id] ?? 0) + n
  let assembled = false
  if (have >= need) {
    have -= need
    assembled = true
    c.inventory[id] = (c.inventory[id] ?? 0) + 1
    if (!c.discovered.includes(id)) c.discovered.push(id)
  }
  c.fragments[id] = have
  return { kind: 'fragment', id, n, have: assembled ? need : have, need, assembled, coins: 0 }
}

const clone = (city: CityState): Mutable => ({
  ...city,
  inventory: { ...city.inventory },
  fragments: { ...city.fragments },
  discovered: [...city.discovered],
  textures: [...city.textures],
  claimed: [...city.claimed],
  packs: [...city.packs],
})

/** Catégorie favorisée selon le type de séance */
const BIAS: Partial<Record<SessionType, BuildingCat>> = { salle: 'escalade', exterieur: 'escalade', maison: 'parcs' }

function rollRarity(rnd: () => number, minRare: boolean): Rarity {
  const table = (['commun', 'rare', 'epique', 'legendaire'] as Rarity[]).map((r) => [r, RARITIES[r].weight] as const)
  const usable = minRare ? table.filter(([r]) => r !== 'commun') : table
  const total = usable.reduce((s, [, w]) => s + w, 0)
  let x = rnd() * total
  for (const [r, w] of usable) {
    x -= w
    if (x < 0) return r
  }
  return usable[0][0]
}

function pickBuilding(c: CityState, rarity: Rarity, rnd: () => number, bias?: BuildingCat, seen?: Set<string>) {
  let pool = DROPPABLE.filter((b) => b.rarity === rarity)
  // pas deux fois le même bâtiment dans un même pack (s'il y a d'autres choix)
  if (seen) {
    const fresh = pool.filter((b) => !seen.has(b.id))
    if (fresh.length) pool = fresh
  }
  if (bias && rnd() < 0.4) {
    const themed = pool.filter((b) => b.cat === bias)
    if (themed.length) pool = themed
  }
  // on évite les doublons inutiles la plupart du temps
  const notMaxed = pool.filter((b) => ownedCount(c, b.id) < RARITIES[b.rarity].max)
  if (notMaxed.length && rnd() < 0.8) pool = notMaxed
  const b = pool[Math.floor(rnd() * pool.length)]
  seen?.add(b.id)
  return b
}

/** Une carte tirée au hasard : bâtiment entier (commun / rare) ou fragments (épique et plus) */
function drawCard(c: Mutable, rnd: () => number, minRare: boolean, bias: BuildingCat | undefined, seen: Set<string>): Card {
  const rarity = rollRarity(rnd, minRare)
  const b = pickBuilding(c, rarity, rnd, bias, seen)
  if (isFragmented(b)) return giveFragments(c, b.id, rarity === 'epique' && rnd() < 0.4 ? 2 : 1)
  return giveBuilding(c, b.id)
}

function wonderFragment(c: Mutable, rnd: () => number): Card {
  const b = pickBuilding(c, 'merveille', rnd)
  return giveFragments(c, b.id, 1)
}

/** Ouvre un pack : renvoie les cartes et la ville mise à jour */
export function openPack(city: CityState, pack: Pack, rnd: () => number = Math.random): { cards: Card[]; city: CityState; bonusCoins: number } {
  const c = clone(city)
  c.packs = c.packs.filter((p) => p.id !== pack.id)
  const cards: Card[] = []
  let bonusCoins = 0

  if (pack.kind === 'bienvenue') {
    ;['maison-bleue', 'arbre', 'bloc'].forEach((id) => cards.push(giveBuilding(c, id)))
    return { cards, city: c, bonusCoins }
  }

  const bias = pack.sessionType ? BIAS[pack.sessionType] : undefined

  if (pack.kind === 'coffre') {
    const x = rnd()
    if (x < 0.55) cards.push(giveBuilding(c, pickBuilding(c, 'commun', rnd, bias).id))
    else if (x < 0.85) cards.push(giveFragments(c, pickBuilding(c, 'epique', rnd, bias).id, 1))
    else if (x < 0.97) cards.push(giveFragments(c, pickBuilding(c, 'legendaire', rnd, bias).id, 1))
    else cards.push(wonderFragment(c, rnd))
    bonusCoins = 5 + Math.floor(rnd() * 11)
    c.coins += bonusCoins
    c.lastChestAt = new Date().toISOString()
    return { cards, city: c, bonusCoins }
  }

  const n = PACK_INFO[pack.kind].cards
  const seen = new Set<string>()
  for (let i = 0; i < n; i++) cards.push(drawCard(c, rnd, pack.kind === 'bonus' && i === 0, bias, seen))
  // les packs bonus ont une petite chance de contenir un fragment de merveille
  if (pack.kind === 'bonus' && rnd() < 0.2) cards.push(wonderFragment(c, rnd))
  return { cards, city: c, bonusCoins }
}

export const chestPack = (): Pack => ({ id: uid(), kind: 'coffre', createdAt: new Date().toISOString() })

/* ---------- Récompenses de quêtes ---------- */

export interface Reward {
  coins?: number
  pack?: PackKind
  /** Fragments d'un bâtiment précis, ou d'un bâtiment au hasard d'une rareté */
  fragments?: { id?: string; rarity?: Rarity; n: number }
  /** Bâtiment exclusif */
  building?: string
  texture?: string
}

export function applyReward(city: CityState, r: Reward, key: string, rnd: () => number = Math.random): CityState {
  if (city.claimed.includes(key)) return city
  const c = clone(city)
  c.claimed.push(key)
  if (r.coins) c.coins += r.coins
  if (r.pack) c.packs.push({ id: uid(), kind: r.pack, createdAt: new Date().toISOString() })
  if (r.building) giveBuilding(c, r.building)
  if (r.texture && !c.textures.includes(r.texture)) c.textures.push(r.texture)
  if (r.fragments) {
    const id = r.fragments.id ?? pickBuilding(c, r.fragments.rarity ?? 'epique', rnd).id
    giveFragments(c, id, r.fragments.n)
  }
  return c
}

/* ---------- Boutique ---------- */

/** Prix : bâtiment entier (commun / rare) ou un fragment (épique / légendaire). Les merveilles ne se vendent pas. */
export const shopPrice = (b: Building) => (b.source === 'quete' || b.rarity === 'merveille' ? null : RARITIES[b.rarity].price)

export function buy(city: CityState, id: string): CityState | null {
  const b = buildingById(id)
  const price = b ? shopPrice(b) : null
  if (!b || price === null || city.coins < price || ownedCount(city, id) >= RARITIES[b.rarity].max) return null
  const c = clone(city)
  c.coins -= price
  if (isFragmented(b)) giveFragments(c, id, 1)
  else giveBuilding(c, id)
  return c
}

/** Part du prix d'achat rendue quand on revend un bâtiment */
export const TAUX_REVENTE = 0.7

/** Prix d'achat d'un bâtiment entier (épique / légendaire : tous ses fragments) ; null s'il ne s'achète pas */
export const purchaseValue = (b: Building) => {
  const p = shopPrice(b)
  return p === null ? null : isFragmented(b) ? p * fragmentsNeeded(b) : p
}

/** Prix de revente : 70 % du prix d'achat (les merveilles et exclusivités de quêtes ne se revendent pas) */
export const salePrice = (b: Building) => {
  const v = purchaseValue(b)
  return v === null ? null : Math.round(v * TAUX_REVENTE)
}

/** Revend un bâtiment posé sur la carte */
export function sellPlaced(city: CityState, puid: string): CityState {
  const p = city.placed.find((q) => q.uid === puid)
  const b = p && buildingById(p.id)
  const prix = b ? salePrice(b) : null
  if (!p || prix === null) return city
  return { ...city, coins: city.coins + prix, placed: city.placed.filter((q) => q.uid !== puid) }
}

/** Revend un exemplaire rangé dans l'inventaire */
export function sellStored(city: CityState, id: string): CityState {
  const b = buildingById(id)
  const prix = b ? salePrice(b) : null
  if (!b || prix === null || (city.inventory[id] ?? 0) <= 0) return city
  return { ...city, coins: city.coins + prix, inventory: { ...city.inventory, [id]: city.inventory[id] - 1 } }
}

/* ---------- Pose sur la carte ---------- */

export const footprint = (x: number, y: number, size: number) => {
  const out: string[] = []
  for (let dy = 0; dy < size; dy++) for (let dx = 0; dx < size; dx++) out.push(`${x + dx},${y + dy}`)
  return out
}

/** Cases occupées (toutes les cases des emprises), sauf un bâtiment éventuel */
export function occupiedTiles(city: CityState, exceptUid?: string) {
  const set = new Set<string>()
  for (const p of city.placed) {
    if (p.uid === exceptUid) continue
    const b = buildingById(p.id)
    footprint(p.x, p.y, b ? sizeOf(b) : 1).forEach((k) => set.add(k))
  }
  return set
}

export function canPlace(city: CityState, id: string, x: number, y: number, exceptUid?: string) {
  const b = buildingById(id)
  if (!b) return false
  const size = sizeOf(b)
  const land = landOf(city)
  const occ = occupiedTiles(city, exceptUid)
  const cells = footprint(x, y, size)
  // toutes les cases d'un grand bâtiment doivent être à la même altitude
  const alt = city.elevation[cells[0]] ?? 0
  if (cells.some((k) => (city.elevation[k] ?? 0) !== alt)) return false
  // uniquement sur l'île, et pas sur un autre bâtiment
  return cells.every((k) => land.has(k) && !occ.has(k))
}

/** Monte (+1) ou creuse (-1) le terrain d'une case ; sous un grand bâtiment, tout son terrain bouge d'un bloc */
export function sculpt(city: CityState, x: number, y: number, delta: 1 | -1): CityState {
  const cells = casesLiees(city, x, y)
  const next = { ...city.elevation }
  for (const k of cells) {
    const v = Math.max(0, Math.min(MAX_ELEVATION, (city.elevation[k] ?? 0) + delta))
    if (v === 0) delete next[k]
    else next[k] = v
  }
  return { ...city, elevation: next }
}

/** Pose un bâtiment, dans l'orientation choisie avant de poser */
export function place(city: CityState, id: string, x: number, y: number, sens: Sens = 'd'): CityState | null {
  if ((city.inventory[id] ?? 0) <= 0 || !canPlace(city, id, x, y)) return null
  return {
    ...city,
    inventory: { ...city.inventory, [id]: city.inventory[id] - 1 },
    placed: [...city.placed, { uid: uid(), id, x, y, ...versSens(sens) }],
  }
}

export function move(city: CityState, puid: string, x: number, y: number): CityState | null {
  const p = city.placed.find((q) => q.uid === puid)
  if (!p || !canPlace(city, p.id, x, y, puid)) return null
  return { ...city, placed: city.placed.map((q) => (q.uid === puid ? { ...q, x, y } : q)) }
}

/** Tourne un bâtiment posé d'un quart de tour (quatre orientations) */
export const rotate = (city: CityState, puid: string): CityState => ({
  ...city,
  placed: city.placed.map((p) => (p.uid === puid ? { ...p, ...versSens(sensSuivant(sensDe(p))) } : p)),
})

export function store(city: CityState, puid: string): CityState {
  const p = city.placed.find((x) => x.uid === puid)
  if (!p) return city
  return {
    ...city,
    placed: city.placed.filter((x) => x.uid !== puid),
    inventory: { ...city.inventory, [p.id]: (city.inventory[p.id] ?? 0) + 1 },
  }
}

export const ALL_BUILDINGS = BUILDINGS
