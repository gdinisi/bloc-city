export type Rarity = 'commun' | 'rare' | 'epique' | 'legendaire' | 'merveille'
export type BuildingCat = 'maisons' | 'commerces' | 'parcs' | 'hiver' | 'desert' | 'volcan' | 'escalade' | 'monuments' | 'merveilles'

export type Kind =
  | 'house'
  | 'tower'
  | 'tree'
  | 'pine'
  | 'garden'
  | 'water'
  | 'fountain'
  | 'kiosk'
  | 'stall'
  | 'boulder'
  | 'wall'
  | 'gym'
  | 'cliff'
  | 'bigwall'
  | 'statue'
  | 'lighthouse'
  | 'clock'
  | 'castle'
  | 'observatory'
  | 'pyramid'
  | 'eiffel'
  | 'colosseum'
  | 'glass'
  | 'temple'
  | 'moai'
  | 'rocket'
  | 'arch'

export interface Building {
  id: string
  name: string
  rarity: Rarity
  cat: BuildingCat
  kind: Kind
  /** Couleur principale (murs) */
  color: string
  /** Couleur du toit / détail */
  accent: string
  /** Hauteur des murs (px, à l'échelle d'une case) */
  h: number
  roof?: 'pyramid' | 'flat' | 'none'
  floors?: number
  /** Emprise au sol en cases de côté : 1 = une case, 4 = 4 × 4 cases */
  size?: 1 | 2 | 3 | 4
  /** 'quete' : ne s'obtient que par une quête (jamais dans les packs ni la boutique) */
  source?: 'quete'
  /** Sol que le décor apporte avec lui (un igloo enneige sa case), sauf si le joueur en a peint un autre */
  sol?: Sol
}

/* ---------- Sols à thème ---------- */

export type Sol = 'herbe' | 'fleurs' | 'sable' | 'volcan' | 'neige'
/** Du moins au plus prioritaire : un sol déborde sur ses voisins qui le précèdent dans la liste */
export const SOLS_THEME: { id: Sol; name: string }[] = [
  { id: 'herbe', name: 'Prairie' },
  { id: 'fleurs', name: 'Fleurs' },
  { id: 'sable', name: 'Désert' },
  { id: 'volcan', name: 'Volcan' },
  { id: 'neige', name: 'Neige' },
]

export const RARITIES: Record<
  Rarity,
  { label: string; color: string; glow: string; pop: number; coins: number; price: number; max: number; weight: number; fragments: number }
> = {
  commun: { label: 'Commun', color: '#7a8597', glow: '#dfe5ee', pop: 5, coins: 5, price: 25, max: 4, weight: 70, fragments: 1 },
  rare: { label: 'Rare', color: '#2f80ed', glow: '#cfe3ff', pop: 12, coins: 15, price: 70, max: 2, weight: 22, fragments: 1 },
  epique: { label: 'Épique', color: '#9b51e0', glow: '#ead8ff', pop: 25, coins: 30, price: 45, max: 1, weight: 7, fragments: 4 },
  legendaire: { label: 'Légendaire', color: '#f2994a', glow: '#ffe6c7', pop: 60, coins: 60, price: 90, max: 1, weight: 1, fragments: 6 },
  merveille: { label: 'Merveille', color: '#d4a106', glow: '#fff3b0', pop: 150, coins: 120, price: 0, max: 1, weight: 0, fragments: 10 },
}

/** Les raretés qui arrivent en fragments (à assembler) */
export const BY_FRAGMENTS: Rarity[] = ['epique', 'legendaire', 'merveille']

export const CATS: Record<BuildingCat, { label: string; emoji: string }> = {
  maisons: { label: 'Maisons', emoji: '🏠' },
  commerces: { label: 'Commerces', emoji: '🥐' },
  parcs: { label: 'Parcs & nature', emoji: '🌳' },
  hiver: { label: 'Hiver', emoji: '❄️' },
  desert: { label: 'Désert', emoji: '🏜️' },
  volcan: { label: 'Volcan', emoji: '🌋' },
  escalade: { label: 'Escalade', emoji: '🧗' },
  monuments: { label: 'Monuments', emoji: '🗼' },
  merveilles: { label: 'Merveilles', emoji: '✨' },
}

export const BUILDINGS: Building[] = [
  // ---------- Maisons ----------
  { id: 'maison-bleue', name: 'Maison bleue', rarity: 'commun', cat: 'maisons', kind: 'house', color: '#7cb7f2', accent: '#e85d4f', h: 18, roof: 'pyramid' },
  { id: 'maison-jaune', name: 'Maison jaune', rarity: 'commun', cat: 'maisons', kind: 'house', color: '#ffd166', accent: '#c0392b', h: 18, roof: 'pyramid' },
  { id: 'maison-rose', name: 'Maison rose', rarity: 'commun', cat: 'maisons', kind: 'house', color: '#ff9fb2', accent: '#6c4f9e', h: 16, roof: 'pyramid' },
  { id: 'chalet', name: 'Chalet', rarity: 'commun', cat: 'maisons', kind: 'house', color: '#c9925b', accent: '#6b3d1f', h: 16, roof: 'pyramid' },
  { id: 'immeuble', name: 'Immeuble', rarity: 'rare', cat: 'maisons', kind: 'tower', color: '#f4a261', accent: '#7a4a2a', h: 46, roof: 'flat', floors: 4 },
  { id: 'villa', name: 'Villa', rarity: 'rare', cat: 'maisons', kind: 'house', color: '#fffaf0', accent: '#2a9d8f', h: 24, roof: 'flat' },
  { id: 'gratte-ciel', name: 'Gratte-ciel', rarity: 'epique', cat: 'maisons', kind: 'tower', color: '#8ecae6', accent: '#2b2d42', h: 78, roof: 'flat', floors: 7, size: 2 },

  // ---------- Commerces ----------
  { id: 'boulangerie', name: 'Boulangerie', rarity: 'commun', cat: 'commerces', kind: 'house', color: '#f6d6ad', accent: '#b5651d', h: 18, roof: 'flat' },
  { id: 'cafe', name: 'Café', rarity: 'commun', cat: 'commerces', kind: 'house', color: '#a8dadc', accent: '#e63946', h: 17, roof: 'flat' },
  { id: 'marche', name: 'Étal du marché', rarity: 'commun', cat: 'commerces', kind: 'stall', color: '#e9c46a', accent: '#e76f51', h: 10 },
  { id: 'magasin-sport', name: 'Magasin de sport', rarity: 'rare', cat: 'commerces', kind: 'house', color: '#ff8a3d', accent: '#2b2d42', h: 22, roof: 'flat', size: 2 },

  // ---------- Parcs & nature ----------
  { id: 'arbre', name: 'Arbre', rarity: 'commun', cat: 'parcs', kind: 'tree', color: '#52b788', accent: '#8d5524', h: 22 },
  { id: 'sapin', name: 'Sapin', rarity: 'commun', cat: 'parcs', kind: 'pine', color: '#2d6a4f', accent: '#8d5524', h: 28 },
  { id: 'jardin', name: 'Jardin fleuri', rarity: 'commun', cat: 'parcs', kind: 'garden', color: '#95d5b2', accent: '#ff70a6', h: 2 },
  { id: 'lac', name: 'Petit lac', rarity: 'rare', cat: 'parcs', kind: 'water', color: '#4cc9f0', accent: '#caf0f8', h: 0, size: 2 },
  { id: 'fontaine', name: 'Fontaine', rarity: 'rare', cat: 'parcs', kind: 'fountain', color: '#cfd8dc', accent: '#4cc9f0', h: 8 },
  { id: 'kiosque', name: 'Kiosque', rarity: 'rare', cat: 'parcs', kind: 'kiosk', color: '#ffffff', accent: '#2a9d8f', h: 16 },
  { id: 'cytise', name: "Pluie d'or", rarity: 'commun', cat: 'parcs', kind: 'tree', color: '#f0bd2c', accent: '#8d5524', h: 22 },
  { id: 'erable', name: 'Érable rouge', rarity: 'commun', cat: 'parcs', kind: 'tree', color: '#d65228', accent: '#8d5524', h: 22 },
  { id: 'lavande', name: 'Champ de lavande', rarity: 'commun', cat: 'parcs', kind: 'garden', color: '#9a7cd8', accent: '#6a4bb0', h: 2 },
  { id: 'coquelicots', name: 'Prairie de coquelicots', rarity: 'commun', cat: 'parcs', kind: 'garden', color: '#95d5b2', accent: '#dc2f22', h: 2 },
  { id: 'cerisier', name: 'Cerisier en fleurs', rarity: 'rare', cat: 'parcs', kind: 'tree', color: '#f5b3cb', accent: '#8d5524', h: 22 },
  { id: 'magnolia', name: 'Magnolia', rarity: 'rare', cat: 'parcs', kind: 'tree', color: '#efcfd9', accent: '#8d5524', h: 22 },
  { id: 'saule', name: 'Saule pleureur', rarity: 'rare', cat: 'parcs', kind: 'tree', color: '#a3c561', accent: '#8d5524', h: 22 },
  { id: 'glycine', name: 'Pergola de glycine', rarity: 'rare', cat: 'parcs', kind: 'kiosk', color: '#b39ae6', accent: '#6a4bb0', h: 16 },
  { id: 'roseraie', name: 'Roseraie', rarity: 'rare', cat: 'parcs', kind: 'garden', color: '#95d5b2', accent: '#d8405a', h: 2 },
  { id: 'moulin', name: 'Moulin aux tulipes', rarity: 'epique', cat: 'parcs', kind: 'tower', color: '#efe6d6', accent: '#a5482f', h: 46, floors: 2, size: 2 },
  { id: 'arbre-cabane', name: "Cabane dans l'arbre", rarity: 'epique', cat: 'parcs', kind: 'tree', color: '#66ab46', accent: '#8d5524', h: 22, size: 2 },
  { id: 'jardin-japonais', name: 'Jardin japonais', rarity: 'legendaire', cat: 'parcs', kind: 'garden', color: '#95d5b2', accent: '#c8372d', h: 2, size: 2 },

  // Hiver
  { id: 'bonhomme-neige', name: 'Bonhomme de neige', rarity: 'commun', cat: 'hiver', kind: 'statue', color: '#eef3f8', accent: '#c1272d', h: 26, sol: 'neige' },
  { id: 'sapins-neige', name: 'Forêt enneigée', rarity: 'commun', cat: 'hiver', kind: 'pine', color: '#2a674c', accent: '#eef3f8', h: 28, sol: 'neige' },
  { id: 'refuge-neige', name: 'Refuge sous la neige', rarity: 'commun', cat: 'hiver', kind: 'house', color: '#946342', accent: '#eef3f8', h: 16, roof: 'pyramid', sol: 'neige' },
  { id: 'arbre-givre', name: 'Arbre givré', rarity: 'commun', cat: 'hiver', kind: 'tree', color: '#d3e3f1', accent: '#6d625f', h: 22, sol: 'neige' },
  { id: 'sapin-noel', name: 'Grand sapin de Noël', rarity: 'rare', cat: 'hiver', kind: 'pine', color: '#1f5340', accent: '#f5b82e', h: 28, sol: 'neige' },
  { id: 'patinoire', name: 'Patinoire', rarity: 'rare', cat: 'hiver', kind: 'water', color: '#a9d2f0', accent: '#eef3f8', h: 0, sol: 'neige' },
  { id: 'igloo', name: 'Igloo aux manchots', rarity: 'rare', cat: 'hiver', kind: 'house', color: '#eef3f8', accent: '#a3c3de', h: 14, roof: 'flat', sol: 'neige' },
  { id: 'cascade-glace', name: 'Cascade de glace', rarity: 'epique', cat: 'hiver', kind: 'cliff', color: '#7d7b84', accent: '#a9d2f0', h: 44, sol: 'neige' },
  { id: 'traineau', name: 'Traîneau du Père Noël', rarity: 'epique', cat: 'hiver', kind: 'statue', color: '#c1272d', accent: '#e9b23a', h: 20, sol: 'neige' },
  { id: 'marche-noel', name: 'Marché de Noël', rarity: 'epique', cat: 'hiver', kind: 'stall', color: '#946342', accent: '#c1272d', h: 20, size: 2, sol: 'neige' },
  { id: 'piste-luge', name: 'Piste de luge', rarity: 'epique', cat: 'hiver', kind: 'cliff', color: '#eef3f8', accent: '#c1272d', h: 24, size: 2, sol: 'neige' },
  { id: 'palais-glace', name: 'Palais de glace', rarity: 'legendaire', cat: 'hiver', kind: 'castle', color: '#a9d2f0', accent: '#3b6fb5', h: 40, size: 2, sol: 'neige' },

  // Désert
  { id: 'cactus', name: 'Jardin de cactus', rarity: 'commun', cat: 'desert', kind: 'garden', color: '#3f8a4f', accent: '#e8c48f', h: 24, sol: 'sable' },
  { id: 'palmeraie', name: 'Palmeraie', rarity: 'commun', cat: 'desert', kind: 'tree', color: '#5f9a3c', accent: '#8a5a33', h: 28, sol: 'sable' },
  { id: 'tente-berbere', name: 'Tente berbère', rarity: 'commun', cat: 'desert', kind: 'stall', color: '#4a3226', accent: '#f2e6cc', h: 14, sol: 'sable' },
  { id: 'puits', name: 'Puits du désert', rarity: 'commun', cat: 'desert', kind: 'fountain', color: '#d8b88a', accent: '#3f8fc0', h: 14, sol: 'sable' },
  { id: 'maison-terre', name: 'Maison de terre', rarity: 'rare', cat: 'desert', kind: 'house', color: '#c98d5c', accent: '#2b7fa0', h: 22, roof: 'flat', sol: 'sable' },
  { id: 'caravane', name: 'Caravane', rarity: 'rare', cat: 'desert', kind: 'statue', color: '#cf9f68', accent: '#a3262f', h: 18, sol: 'sable' },
  { id: 'souk', name: 'Souk aux épices', rarity: 'rare', cat: 'desert', kind: 'stall', color: '#d3a56e', accent: '#d9442f', h: 20, sol: 'sable' },
  { id: 'tours-gres', name: 'Tours de grès', rarity: 'rare', cat: 'desert', kind: 'cliff', color: '#cf6f3c', accent: '#f0a02e', h: 44, sol: 'sable' },
  { id: 'montgolfiere', name: 'Montgolfière', rarity: 'epique', cat: 'desert', kind: 'statue', color: '#e8472f', accent: '#1f7f8b', h: 50, sol: 'sable' },
  { id: 'temple-sables', name: 'Temple ensablé', rarity: 'epique', cat: 'desert', kind: 'temple', color: '#e2bd8a', accent: '#2b7fa0', h: 34, sol: 'sable' },
  { id: 'oasis', name: 'Oasis', rarity: 'epique', cat: 'desert', kind: 'water', color: '#22a5b5', accent: '#5f9a3c', h: 0, size: 2, sol: 'sable' },
  { id: 'palais-sables', name: 'Palais des sables', rarity: 'legendaire', cat: 'desert', kind: 'castle', color: '#e2bd8a', accent: '#1b8a9a', h: 40, size: 2, sol: 'sable' },

  // Volcan
  { id: 'geyser', name: 'Geyser', rarity: 'commun', cat: 'volcan', kind: 'fountain', color: '#2f9fb0', accent: '#e39a34', h: 34, sol: 'volcan' },
  { id: 'orgues-basalte', name: 'Orgues de basalte', rarity: 'commun', cat: 'volcan', kind: 'cliff', color: '#766962', accent: '#e8453c', h: 44, sol: 'volcan' },
  { id: 'mare-lave', name: 'Mare de lave', rarity: 'commun', cat: 'volcan', kind: 'water', color: '#f0641f', accent: '#564b4d', h: 6, sol: 'volcan' },
  { id: 'arbres-braise', name: 'Arbres de braise', rarity: 'commun', cat: 'volcan', kind: 'tree', color: '#c9361a', accent: '#2c2325', h: 34, sol: 'volcan' },
  { id: 'source-chaude', name: 'Source chaude', rarity: 'rare', cat: 'volcan', kind: 'water', color: '#5cc0c4', accent: '#465a66', h: 22, sol: 'volcan' },
  { id: 'forge-volcan', name: 'Forge du volcan', rarity: 'rare', cat: 'volcan', kind: 'house', color: '#6f6264', accent: '#ff7a18', h: 28, sol: 'volcan' },
  { id: 'nid-dragon', name: 'Nid de dragon', rarity: 'rare', cat: 'volcan', kind: 'garden', color: '#5e4334', accent: '#1f8c6e', h: 22, sol: 'volcan' },
  { id: 'station-volcan', name: 'Station des vulcanologues', rarity: 'rare', cat: 'volcan', kind: 'observatory', color: '#f1efe9', accent: '#e8672a', h: 28, sol: 'volcan' },
  { id: 'cascade-lave', name: 'Cascade de lave', rarity: 'epique', cat: 'volcan', kind: 'cliff', color: '#564b4d', accent: '#ff7a18', h: 40, sol: 'volcan' },
  { id: 'temple-feu', name: 'Temple du feu', rarity: 'epique', cat: 'volcan', kind: 'pyramid', color: '#8a7873', accent: '#ff7a18', h: 38, sol: 'volcan' },
  { id: 'dragon', name: 'Dragon et son trésor', rarity: 'epique', cat: 'volcan', kind: 'statue', color: '#b3202a', accent: '#ffc53d', h: 40, size: 2, sol: 'volcan' },
  { id: 'grand-volcan', name: 'Grand volcan', rarity: 'legendaire', cat: 'volcan', kind: 'cliff', color: '#5b4a48', accent: '#ff7a18', h: 70, size: 2, sol: 'volcan' },

  // ---------- Escalade ----------
  { id: 'bloc', name: 'Bloc de pierre', rarity: 'commun', cat: 'escalade', kind: 'boulder', color: '#9aa5b1', accent: '#ff595e', h: 14 },
  { id: 'mur', name: 'Mur d\'escalade', rarity: 'rare', cat: 'escalade', kind: 'wall', color: '#5c677d', accent: '#ffca3a', h: 36 },
  { id: 'refuge', name: 'Refuge', rarity: 'rare', cat: 'escalade', kind: 'house', color: '#8d99ae', accent: '#9d0208', h: 16, roof: 'pyramid' },
  { id: 'salle-bloc', name: 'Salle de bloc', rarity: 'epique', cat: 'escalade', kind: 'gym', color: '#3a86ff', accent: '#ffbe0b', h: 30, size: 2 },
  { id: 'falaise', name: 'Falaise', rarity: 'epique', cat: 'escalade', kind: 'cliff', color: '#b08968', accent: '#ffca3a', h: 44, size: 2 },
  { id: 'grande-paroi', name: 'Grande paroi', rarity: 'legendaire', cat: 'escalade', kind: 'bigwall', color: '#a8a29e', accent: '#ff006e', h: 70, size: 3 },
  { id: 'arche', name: 'Arche de pierre', rarity: 'rare', cat: 'escalade', kind: 'arch', color: '#c08552', accent: '#ffca3a', h: 30, size: 2, source: 'quete' },

  // ---------- Monuments ----------
  { id: 'statue', name: 'Statue du grimpeur', rarity: 'rare', cat: 'monuments', kind: 'statue', color: '#c9b79c', accent: '#ffd166', h: 26, source: 'quete' },
  { id: 'tour-horloge', name: 'Tour de l\'horloge', rarity: 'epique', cat: 'monuments', kind: 'clock', color: '#e9d8a6', accent: '#9b2226', h: 56 },
  { id: 'phare', name: 'Phare', rarity: 'epique', cat: 'monuments', kind: 'lighthouse', color: '#ffffff', accent: '#e63946', h: 62 },
  { id: 'moai', name: 'Moaï', rarity: 'epique', cat: 'monuments', kind: 'moai', color: '#8d8579', accent: '#5e5549', h: 34, source: 'quete' },
  { id: 'chateau', name: 'Château', rarity: 'legendaire', cat: 'monuments', kind: 'castle', color: '#d6ccc2', accent: '#3d5a80', h: 30, size: 3 },
  { id: 'observatoire', name: 'Observatoire', rarity: 'legendaire', cat: 'monuments', kind: 'observatory', color: '#e0e1dd', accent: '#415a77', h: 28, size: 2 },
  { id: 'temple', name: 'Temple grec', rarity: 'legendaire', cat: 'monuments', kind: 'temple', color: '#f1ece2', accent: '#c9b79c', h: 18, size: 3, source: 'quete' },

  // ---------- Merveilles (fragments très rares) ----------
  { id: 'pyramide', name: 'Pyramide', rarity: 'merveille', cat: 'merveilles', kind: 'pyramid', color: '#e9c46a', accent: '#c9a227', h: 30, size: 4, sol: 'sable' },
  { id: 'tour-eiffel', name: 'Tour Eiffel', rarity: 'merveille', cat: 'merveilles', kind: 'eiffel', color: '#8d6e63', accent: '#5d4037', h: 64, size: 3 },
  { id: 'colisee', name: 'Colisée', rarity: 'merveille', cat: 'merveilles', kind: 'colosseum', color: '#e3c9a0', accent: '#b5895a', h: 20, size: 4 },
  { id: 'tour-verre', name: 'Tour de verre géante', rarity: 'merveille', cat: 'merveilles', kind: 'glass', color: '#9ad1f5', accent: '#2b2d42', h: 58, size: 3 },
  { id: 'fusee', name: 'Fusée', rarity: 'merveille', cat: 'merveilles', kind: 'rocket', color: '#f8f9fa', accent: '#e63946', h: 50, size: 2, source: 'quete' },
]

export const buildingById = (id: string) => BUILDINGS.find((b) => b.id === id)
export const sizeOf = (b: Building) => b.size ?? 1

/** Bâtiments qu'on peut tirer dans les packs (hors exclusivités de quêtes) */
export const DROPPABLE = BUILDINGS.filter((b) => b.source !== 'quete')

/** Niveau de la ville selon la population */
export const CITY_LEVELS = [0, 20, 50, 100, 170, 260, 380, 520, 700, 900]
export const cityLevel = (pop: number) => {
  let l = 1
  CITY_LEVELS.forEach((min, i) => {
    if (pop >= min) l = i + 1
  })
  return l
}
export const nextLevelAt = (pop: number) => CITY_LEVELS.find((min) => min > pop) ?? null

/** La carte s'agrandit avec le niveau : 8 × 8 au départ, jusqu'à 16 × 16 */
export const gridSizeFor = (level: number) => Math.min(16, 8 + 2 * Math.floor((level - 1) / 2))
export const nextGrowthLevel = (level: number) => (gridSizeFor(level) >= 16 ? null : level + (level % 2 === 1 ? 2 : 1))

/** Hauteur maximale du relief (en marches) */
export const MAX_ELEVATION = 3
