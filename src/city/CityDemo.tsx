import { useState } from 'react'
import { CityScreen } from './CityScreen'
import { newCity } from './economy'
import type { CityState } from './economy'

/** Île de démo « à thèmes » (?villedemo=themes) : un quart neige, un quart désert, un quart fleurs, un quart prairie */
const themes = (): CityState => {
  const land: string[] = []
  const sols: CityState['sols'] = {}
  for (let x = 0; x < 9; x++)
    for (let y = 0; y < 9; y++) {
      const k = `${x},${y}`
      land.push(k)
      if (x >= 5 && y < 4) sols[k] = 'sable'
      if (x < 5 && y >= 5) sols[k] = 'fleurs'
      if (x >= 5 && y >= 4) sols[k] = 'herbe'
    }
  const bats: [string, number, number, boolean?][] = [
    ['palais-glace', 0, 0], ['sapins-neige', 2, 0], ['igloo', 3, 0], ['refuge-neige', 4, 0], ['patinoire', 2, 1], ['sapin-noel', 3, 1],
    ['piste-luge', 0, 2], ['marche-noel', 2, 2], ['bonhomme-neige', 4, 2], ['traineau', 4, 3, true], ['cascade-glace', 1, 4], ['arbre-givre', 2, 4], ['maison-rose', 3, 4],
    ['temple', 6, 0], ['moai', 5, 1], ['maison-jaune', 5, 3], ['bloc', 7, 3],
    ['cerisier', 0, 5], ['magnolia', 1, 6], ['glycine', 3, 6], ['lavande', 0, 7], ['roseraie', 2, 8], ['maison-bleue', 3, 5],
    ['cafe', 5, 5], ['fontaine', 6, 5], ['tour-horloge', 7, 5], ['chalet', 6, 7], ['boulangerie', 7, 7, true],
  ]
  return {
    ...newCity(),
    packs: [],
    land,
    sols,
    solIle: 'neige',
    elevation: { '4,0': 1, '3,0': 1, '7,3': 2, '8,3': 1, '8,8': 1, '0,8': 1, '1,8': 1, '4,8': 2, '0,4': 2, '5,0': 1 },
    inventory: { igloo: 1, 'maison-bleue': 1 },
    placed: bats.map(([id, x, y, flip], i) => ({ uid: `t${i}`, id, x, y, flip: !!flip })),
  }
}

/** Île désert (?villedemo=desert) : les 12 décors sur une île prairie, chacun apporte son sable */
const desert = (): CityState => {
  const land: string[] = []
  for (let x = 0; x < 6; x++) for (let y = 0; y < 5; y++) land.push(`${x},${y}`)
  const bats: [string, number, number, boolean?, boolean?][] = [
    ['palais-sables', 0, 0], ['tours-gres', 2, 0], ['montgolfiere', 3, 0], ['palmeraie', 4, 0], ['cactus', 5, 0],
    ['souk', 2, 1], ['maison-terre', 3, 1], ['oasis', 4, 1], ['temple-sables', 0, 2], ['caravane', 1, 2], ['puits', 2, 2], ['tente-berbere', 3, 2],
    ['maison-terre', 0, 3, true], ['souk', 1, 3, false, true], ['montgolfiere', 2, 3, true, true], ['caravane', 3, 3, true], ['cerisier', 0, 4], ['tente-berbere', 5, 4, true],
  ]
  return {
    ...newCity(),
    packs: [],
    land,
    inventory: { cactus: 2, puits: 1 },
    placed: bats.map(([id, x, y, flip, dos], i) => ({ uid: `s${i}`, id, x, y, flip: !!flip, dos: !!dos })),
  }
}

/** Île volcan (?villedemo=volcan) : les 12 décors, un plateau à falaises, un coin de prairie, de sable et de neige */
const volcan = (): CityState => {
  const land: string[] = []
  const elevation: CityState['elevation'] = {}
  for (let x = 0; x < 7; x++)
    for (let y = 0; y < 6; y++) {
      land.push(`${x},${y}`)
      if (x < 4 && y < 2) elevation[`${x},${y}`] = 2
    }
  const bats: [string, number, number, boolean?, boolean?][] = [
    ['grand-volcan', 0, 0], ['cascade-lave', 2, 0], ['orgues-basalte', 3, 0], ['arbres-braise', 2, 1], ['nid-dragon', 3, 1],
    ['temple-feu', 4, 0], ['station-volcan', 5, 0], ['dragon', 4, 1], ['forge-volcan', 6, 1], ['mare-lave', 0, 2], ['geyser', 3, 2], ['source-chaude', 0, 3],
    ['cascade-lave', 1, 3, true], ['forge-volcan', 2, 3, true], ['station-volcan', 3, 3, true, true], ['temple-feu', 4, 3, true], ['nid-dragon', 5, 3, false, true],
    ['geyser', 0, 4, true], ['source-chaude', 1, 4, true], ['mare-lave', 3, 4, true], ['cactus', 6, 5], ['igloo', 0, 5], ['cerisier', 3, 5],
  ]
  return {
    ...newCity(),
    packs: [],
    land,
    elevation,
    solIle: 'volcan',
    sols: { '3,5': 'herbe', '4,5': 'fleurs' },
    inventory: { dragon: 1, geyser: 2 },
    placed: bats.map(([id, x, y, flip, dos], i) => ({ uid: `v${i}`, id, x, y, flip: !!flip, dos: !!dos })),
  }
}

/** Page de démo de la ville (mode développement : ?villedemo) — sans compte, rien n'est enregistré */
export default function CityDemo() {
  const demo = new URLSearchParams(location.search).get('villedemo')
  const [city, setCity] = useState<CityState>(() => (demo === 'themes' ? themes() : demo === 'desert' ? desert() : demo === 'volcan' ? volcan() : {
    ...newCity(),
    packs: [],
    lastChestAt: new Date().toISOString(),
    // relief de démo : plateaux et marches, dont certains au bord de l'île
    elevation: { '4,0': 1, '5,0': 2, '4,1': 1, '5,1': 2, '0,4': 1, '0,5': 2, '1,5': 1, '2,5': 3, '3,0': 1, '7,0': 2, '7,1': 2, '6,0': 1 },
    inventory: { 'maison-bleue': 2, boulangerie: 1, chalet: 1, 'salle-bloc': 1, phare: 1, 'tour-eiffel': 1, chateau: 1, moulin: 1, 'jardin-japonais': 1, 'arbre-cabane': 1, magnolia: 1, coquelicots: 2, cerisier: 1, igloo: 1, patinoire: 1, 'marche-noel': 1, 'palais-glace': 1 },
    placed: [
      { uid: 'd1', id: 'maison-jaune', x: 0, y: 0, flip: false },
      { uid: 'd2', id: 'cafe', x: 1, y: 0, flip: true },
      { uid: 'd3', id: 'arbre', x: 2, y: 0, flip: false },
      { uid: 'd4', id: 'colisee', x: 3, y: 2, flip: false },
      { uid: 'd5', id: 'maison-rose', x: 0, y: 1, flip: true },
      { uid: 'd6', id: 'fontaine', x: 1, y: 1, flip: false },
      { uid: 'd7', id: 'tour-horloge', x: 2, y: 1, flip: false },
      { uid: 'd8', id: 'falaise', x: 0, y: 3, flip: false },
      { uid: 'd9', id: 'cerisier', x: 1, y: 6, flip: false },
      { uid: 'd10', id: 'glycine', x: 2, y: 6, flip: false },
      { uid: 'd11', id: 'saule', x: 3, y: 6, flip: true },
      { uid: 'd12', id: 'lavande', x: 4, y: 6, flip: false },
      { uid: 'd13', id: 'roseraie', x: 5, y: 6, flip: true },
      { uid: 'd14', id: 'erable', x: 7, y: 4, flip: true },
      { uid: 'd16', id: 'maison-bleue', x: 1, y: 7, flip: false },
      { uid: 'd17', id: 'chalet', x: 2, y: 7, flip: false, dos: true },
      { uid: 'd18', id: 'villa', x: 3, y: 7, flip: true },
      { uid: 'd19', id: 'fontaine', x: 3, y: 8, flip: false },
      { uid: 'd20', id: 'boulangerie', x: 4, y: 8, flip: false, dos: true },
      { uid: 'd15', id: 'cytise', x: 7, y: 5, flip: false },
    ],
  }))
  return (
    <div className="app">
      <main>
        <CityScreen city={city} onCity={(fn) => setCity((c) => fn(c))} sessions={[]} weeklyGoal={3} />
      </main>
    </div>
  )
}
