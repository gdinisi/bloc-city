import { useState } from 'react'
import { CityScreen } from './CityScreen'
import { newCity } from './economy'
import type { CityState } from './economy'

/** Page de démo de la ville (mode développement : ?villedemo) — sans compte, rien n'est enregistré */
export default function CityDemo() {
  const [city, setCity] = useState<CityState>(() => ({
    ...newCity(),
    packs: [],
    lastChestAt: new Date().toISOString(),
    // relief de démo : plateaux et marches, dont certains au bord de l'île
    elevation: { '4,0': 1, '5,0': 2, '4,1': 1, '5,1': 2, '0,4': 1, '0,5': 2, '1,5': 1, '2,5': 3, '3,0': 1, '7,0': 2, '7,1': 2, '6,0': 1 },
    inventory: { 'maison-bleue': 2, boulangerie: 1, chalet: 1, 'salle-bloc': 1, phare: 1, 'tour-eiffel': 1, chateau: 1, moulin: 1, 'jardin-japonais': 1, 'arbre-cabane': 1, magnolia: 1, coquelicots: 2, cerisier: 1 },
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
