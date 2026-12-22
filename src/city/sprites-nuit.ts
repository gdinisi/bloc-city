// Généré par atelier-ville/nuit-appli.mjs — ne pas modifier à la main.
import type { Sprite } from './sprites'

/** Bâtiments (id-sens) et sols disponibles de nuit, avec la version de leur image ;
 * les autres gardent leur image de jour */
export const NUIT_BATS: Record<string, string> = {
  "arbre-cabane-d": "ab71bdf2",
  "arbre-cabane-d2": "eeca3a87",
  "arbre-cabane-g": "8886d4d9",
  "arbre-cabane-g2": "295c2b7b",
  "arbre-d": "243e407f",
  "arbre-d2": "60ddff15",
  "arbre-g": "890a61ba",
  "arbre-g2": "e7a95b45",
  "arche-d": "1a5ce3b5",
  "arche-d2": "98b2d16d",
  "arche-g": "3a7a164a",
  "arche-g2": "6703fb9f",
  "bloc-d": "7de0bbb5",
  "bloc-d2": "cf9d8854",
  "bloc-g": "5fbe1b3b",
  "bloc-g2": "1df053d6",
  "boulangerie-d": "494d1ee0",
  "boulangerie-d2": "1f83b139",
  "boulangerie-g": "de5cc2d3",
  "boulangerie-g2": "fa7d976b",
  "cafe-d": "90538334",
  "cafe-d2": "eb210b04",
  "cafe-g": "09311e6b",
  "cafe-g2": "e36a311e",
  "cerisier-d": "4f709d02",
  "cerisier-d2": "b86a2bda",
  "cerisier-g": "385838e0",
  "cerisier-g2": "3f365b11",
  "chalet-d": "ae0350f1",
  "chalet-d2": "9af6db28",
  "chalet-g": "40475365",
  "chalet-g2": "9eb86a21",
  "chateau-d": "7ff8f96d",
  "chateau-d2": "64c449e2",
  "chateau-g": "e7b43926",
  "chateau-g2": "a3091946",
  "colisee-d": "65e9a760",
  "colisee-d2": "3db30649",
  "colisee-g": "60272507",
  "colisee-g2": "8ab3c219",
  "coquelicots-d": "5bffb7dc",
  "coquelicots-d2": "b371cb6a",
  "coquelicots-g": "8f98e278",
  "coquelicots-g2": "0ee6e48a",
  "cytise-d": "aede9f66",
  "cytise-d2": "e44ca2c5",
  "cytise-g": "21022bbb",
  "cytise-g2": "54f37f0c",
  "erable-d": "d1febc5d",
  "erable-d2": "6e2ba7b0",
  "erable-g": "4bb87e06",
  "erable-g2": "5a083e90",
  "falaise-d": "78d0b50d",
  "falaise-d2": "a4f1400b",
  "falaise-g": "451acf9e",
  "falaise-g2": "c419ac5d",
  "fontaine-d": "dd0d340b",
  "fontaine-d2": "e4df409d",
  "fontaine-g": "99202556",
  "fontaine-g2": "05290c01",
  "fusee-d": "21cc3453",
  "fusee-d2": "c976db02",
  "fusee-g": "5fe7a5cc",
  "fusee-g2": "19b386e1",
  "glycine-d": "9921729b",
  "glycine-d2": "741aad61",
  "glycine-g": "14fb5fe8",
  "glycine-g2": "392611ee",
  "grande-paroi-d": "71100c15",
  "grande-paroi-d2": "b32a758f",
  "grande-paroi-g": "405533b6",
  "grande-paroi-g2": "585e6d23",
  "gratte-ciel-d": "a06fefe9",
  "gratte-ciel-d2": "7c7465bd",
  "gratte-ciel-g": "b41dfcee",
  "gratte-ciel-g2": "af244662",
  "immeuble-d": "19e419a2",
  "immeuble-d2": "e1e0a0ef",
  "immeuble-g": "8ef52b7b",
  "immeuble-g2": "ab5903bd",
  "jardin-d": "0291e87d",
  "jardin-d2": "e037980d",
  "jardin-g": "e793b571",
  "jardin-g2": "c2743323",
  "jardin-japonais-d": "f721b584",
  "jardin-japonais-d2": "7a482133",
  "jardin-japonais-g": "e04c1cf5",
  "jardin-japonais-g2": "94ec551c",
  "kiosque-d": "f1ef28dc",
  "kiosque-d2": "ed923cbd",
  "kiosque-g": "fdaca0bc",
  "kiosque-g2": "87c7cb53",
  "lac-d": "2dc21633",
  "lac-d2": "e8c2e04c",
  "lac-g": "c7fa2416",
  "lac-g2": "604e93ea",
  "lavande-d": "4f4e0744",
  "lavande-d2": "71b90303",
  "lavande-g": "a5a65d62",
  "lavande-g2": "9f2c4715",
  "magasin-sport-d": "f4a9660f",
  "magasin-sport-d2": "46ce608e",
  "magasin-sport-g": "e527abc9",
  "magasin-sport-g2": "6427f0a8",
  "magnolia-d": "a642580f",
  "magnolia-d2": "7f1e2cc9",
  "magnolia-g": "0226698f",
  "magnolia-g2": "77c9ff4c",
  "maison-bleue-d": "dc367da2",
  "maison-bleue-d2": "42c8cab0",
  "maison-bleue-g": "c7a8fb69",
  "maison-bleue-g2": "36cabe0b",
  "maison-jaune-d": "f336da94",
  "maison-jaune-d2": "6c1a6ed6",
  "maison-jaune-g": "ac33dafe",
  "maison-jaune-g2": "3ded129b",
  "maison-rose-d": "2abb34ce",
  "maison-rose-d2": "3f6d8aa2",
  "maison-rose-g": "1aeadd66",
  "maison-rose-g2": "e4f4e8f8",
  "marche-d": "ed305115",
  "marche-d2": "09740f09",
  "marche-g": "8c96446b",
  "marche-g2": "a1eb2467",
  "moai-d": "f4019664",
  "moai-d2": "e346de31",
  "moai-g": "6756cec2",
  "moai-g2": "28684b41",
  "moulin-d": "0e3b35c9",
  "moulin-d2": "2b78fa1a",
  "moulin-g": "ac2aeab6",
  "moulin-g2": "3cfa89bf",
  "mur-d": "7188fa08",
  "mur-d2": "f87e624e",
  "mur-g": "93977a36",
  "mur-g2": "171e78c6",
  "observatoire-d": "d576133d",
  "observatoire-d2": "3cccba82",
  "observatoire-g": "f36dd75b",
  "observatoire-g2": "55a1045c",
  "phare-d": "d9cb7ab9",
  "phare-d2": "fae73faa",
  "phare-g": "d78f61ac",
  "phare-g2": "ae21a41e",
  "pyramide-d": "095602b0",
  "pyramide-d2": "e9aac535",
  "pyramide-g": "c7567517",
  "pyramide-g2": "617f8bc7",
  "refuge-d": "a423eaba",
  "refuge-d2": "c972f65b",
  "refuge-g": "f84ee29a",
  "refuge-g2": "07a70c07",
  "roseraie-d": "911c49e3",
  "roseraie-d2": "e1d96080",
  "roseraie-g": "345dfaeb",
  "roseraie-g2": "62b2af9e",
  "salle-bloc-d": "7072db35",
  "salle-bloc-d2": "c51bb09b",
  "salle-bloc-g": "1e905457",
  "salle-bloc-g2": "1efe70b0",
  "sapin-d": "906dcb08",
  "sapin-d2": "da29fe03",
  "sapin-g": "bac5ba54",
  "sapin-g2": "0713c621",
  "saule-d": "cc28083b",
  "saule-d2": "b825d482",
  "saule-g": "bcebb7a1",
  "saule-g2": "2001c8b4",
  "statue-d": "799b2afe",
  "statue-d2": "77cb604b",
  "statue-g": "95fd911e",
  "statue-g2": "6517a5fd",
  "temple-d": "6b38f7a5",
  "temple-d2": "7721e12d",
  "temple-g": "d3151b4a",
  "temple-g2": "00448e84",
  "tour-eiffel-d": "ecdffbd8",
  "tour-eiffel-d2": "e5b3458b",
  "tour-eiffel-g": "ab2a7aea",
  "tour-eiffel-g2": "d42fa428",
  "tour-horloge-d": "eeb184cf",
  "tour-horloge-d2": "7324807f",
  "tour-horloge-g": "1c69b245",
  "tour-horloge-g2": "8e87ccda",
  "tour-verre-d": "d1e5ac6d",
  "tour-verre-d2": "20bac8f2",
  "tour-verre-g": "a93f3d55",
  "tour-verre-g2": "521e51a1",
  "villa-d": "33157c8d",
  "villa-d2": "6bba826f",
  "villa-g": "cc28827d",
  "villa-g2": "ee6ca614"
}
export const NUIT_SOLS: Record<string, string> = {
  "eau": "6acf524c",
  "falaise-c-1-1": "8ccc1bbe",
  "falaise-c-1-2": "a69a8b3e",
  "falaise-c-1-3": "9a6dd987",
  "falaise-c-1-4": "0ec82a27",
  "falaise-c-2-1": "9503182b",
  "falaise-c-2-2": "12196079",
  "falaise-c-2-3": "89d95f91",
  "falaise-c-2-4": "134b4cd2",
  "falaise-c-3-1": "e10bbe5c",
  "falaise-c-3-2": "51ee0adc",
  "falaise-c-3-3": "127e6a59",
  "falaise-c-3-4": "cb583a3e",
  "falaise-c-4-1": "0a330ddb",
  "falaise-c-4-2": "d530648e",
  "falaise-c-4-3": "6f95aaff",
  "falaise-c-4-4": "4ce1d35d",
  "falaise-d-1": "507942ba",
  "falaise-d-2": "b969104e",
  "falaise-d-3": "b2120c26",
  "falaise-d-4": "9c2e38ba",
  "falaise-g-1": "cd971d2a",
  "falaise-g-2": "4b7a3495",
  "falaise-g-3": "4d63bf34",
  "falaise-g-4": "67f83994",
  "fleurs": "72ff8222",
  "herbe": "820b900a",
  "herbe2": "46a3735b",
  "mer": "4a42684a",
  "mer-motif": "4b052fd0",
  "neige": "fb6f5e8d",
  "paves": "4ad5d6e8",
  "pied-d": "c32ea691",
  "pied-g": "33e6aff5",
  "planches": "8c4cbd58",
  "rivage-00000001": "40074bfb",
  "rivage-00000010": "6abc3966",
  "rivage-00000011": "80ea1257",
  "rivage-00000100": "aaa64ada",
  "rivage-00000101": "2ae203e6",
  "rivage-00000110": "1f3f4d5c",
  "rivage-00000111": "8c86cb85",
  "rivage-00001000": "9c01c723",
  "rivage-00001001": "acc3db4c",
  "rivage-00001010": "0704210a",
  "rivage-00001011": "e4cfa402",
  "rivage-00001100": "68912390",
  "rivage-00001101": "92f21a5e",
  "rivage-00001110": "02dd67bf",
  "rivage-00001111": "5956788c",
  "rivage-00010000": "c1d587bf",
  "rivage-00010100": "bddb8934",
  "rivage-00011000": "73893c35",
  "rivage-00011100": "52acdb4b",
  "rivage-00100000": "e05dade7",
  "rivage-00100001": "f9126586",
  "rivage-00101000": "dc95b5d6",
  "rivage-00101001": "e412dbc1",
  "rivage-00110000": "284b19fc",
  "rivage-00111000": "3e10add2",
  "rivage-01000000": "27fa6528",
  "rivage-01000001": "5bf7e246",
  "rivage-01000010": "4c7a76e0",
  "rivage-01000011": "7a1d980a",
  "rivage-01010000": "48127c4a",
  "rivage-01100000": "e7f2dc49",
  "rivage-01100001": "8aa31e4d",
  "rivage-01110000": "63089507",
  "rivage-10000000": "9e64b4c0",
  "rivage-10000010": "e9563873",
  "rivage-10000100": "c01a44d7",
  "rivage-10000110": "1ae041a6",
  "rivage-10010000": "17546aae",
  "rivage-10010100": "b97a8991",
  "rivage-10100000": "61003320",
  "rivage-10110000": "8b1cff53",
  "rivage-11000000": "73e60036",
  "rivage-11000010": "438f375e",
  "rivage-11010000": "c3447c10",
  "rivage-11100000": "55902021",
  "rivage-11110000": "ad6d4130",
  "sable": "8ba29cb2",
  "terre": "64344149"
}
/** Cadrage des couches de lumière (unités de la carte SVG, origine = centre de l'emprise) */
export const NUIT_LUM: Record<string, Sprite> = {
  "arbre-cabane-d": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "62decd70"
  },
  "arbre-cabane-d2": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "39b34bf5"
  },
  "arbre-cabane-g": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "c8f907fb"
  },
  "arbre-cabane-g2": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "90de58af"
  },
  "arbre-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "f2d31033"
  },
  "arbre-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "d900cb5e"
  },
  "arbre-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "1c0f4e2b"
  },
  "arbre-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "bc9095dd"
  },
  "arche-d": {
    "w": 191.65,
    "h": 123.42,
    "ox": 95.82,
    "oy": 73.79,
    "v": "fec96dce"
  },
  "arche-d2": {
    "w": 191.65,
    "h": 123.42,
    "ox": 95.82,
    "oy": 73.79,
    "v": "348a1280"
  },
  "arche-g": {
    "w": 191.65,
    "h": 123.42,
    "ox": 95.82,
    "oy": 73.79,
    "v": "2b8a4620"
  },
  "arche-g2": {
    "w": 191.65,
    "h": 123.42,
    "ox": 95.82,
    "oy": 73.79,
    "v": "27474b3a"
  },
  "bloc-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "539f6d16"
  },
  "bloc-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "98df8811"
  },
  "bloc-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "4dfe27b4"
  },
  "bloc-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "0ec13342"
  },
  "boulangerie-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "e594d47b"
  },
  "boulangerie-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "b038b0d6"
  },
  "boulangerie-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "86e03f7f"
  },
  "boulangerie-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "35fe3a92"
  },
  "cafe-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "dd26c542"
  },
  "cafe-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "df80a740"
  },
  "cafe-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "38aa2078"
  },
  "cafe-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "61510ccc"
  },
  "cerisier-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "de2416f4"
  },
  "cerisier-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "25479aaa"
  },
  "cerisier-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "f66f56be"
  },
  "cerisier-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "b1e90917"
  },
  "chalet-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "35207cf1"
  },
  "chalet-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "cc938805"
  },
  "chalet-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "51ab0306"
  },
  "chalet-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "8e3a1e6e"
  },
  "chateau-d": {
    "w": 228.35,
    "h": 149.66,
    "ox": 114.2,
    "oy": 90.86,
    "v": "96e579d1"
  },
  "chateau-d2": {
    "w": 228.35,
    "h": 149.66,
    "ox": 114.2,
    "oy": 90.86,
    "v": "49de8b5d"
  },
  "chateau-g": {
    "w": 228.35,
    "h": 149.66,
    "ox": 114.2,
    "oy": 90.86,
    "v": "be1c146c"
  },
  "chateau-g2": {
    "w": 228.35,
    "h": 149.66,
    "ox": 114.2,
    "oy": 90.86,
    "v": "21fab9c7"
  },
  "colisee-d": {
    "w": 266.77,
    "h": 162.66,
    "ox": 133.41,
    "oy": 94.31,
    "v": "b7fb75b8"
  },
  "colisee-d2": {
    "w": 266.77,
    "h": 162.66,
    "ox": 133.41,
    "oy": 94.31,
    "v": "d3d011ce"
  },
  "colisee-g": {
    "w": 266.77,
    "h": 162.66,
    "ox": 133.41,
    "oy": 94.31,
    "v": "58f2ffde"
  },
  "colisee-g2": {
    "w": 266.77,
    "h": 162.66,
    "ox": 133.41,
    "oy": 94.31,
    "v": "a3d9e73d"
  },
  "coquelicots-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "0870ac0f"
  },
  "coquelicots-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "8c9e03df"
  },
  "coquelicots-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "a14ff5ad"
  },
  "coquelicots-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "e44b7929"
  },
  "cytise-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "dc40d7b5"
  },
  "cytise-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "ab7a8ec3"
  },
  "cytise-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "5b8b32af"
  },
  "cytise-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "31f41d66"
  },
  "erable-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "ff739c03"
  },
  "erable-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "2beb0ee5"
  },
  "erable-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "7fec0998"
  },
  "erable-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "14d27a20"
  },
  "falaise-d": {
    "w": 191.65,
    "h": 126.42,
    "ox": 95.82,
    "oy": 76.76,
    "v": "2c1411e7"
  },
  "falaise-d2": {
    "w": 191.65,
    "h": 126.42,
    "ox": 95.82,
    "oy": 76.76,
    "v": "d6dc5f9a"
  },
  "falaise-g": {
    "w": 191.65,
    "h": 126.42,
    "ox": 95.82,
    "oy": 76.76,
    "v": "e2a18077"
  },
  "falaise-g2": {
    "w": 191.65,
    "h": 126.42,
    "ox": 95.82,
    "oy": 76.76,
    "v": "1968d75d"
  },
  "fontaine-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "7597edc8"
  },
  "fontaine-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "18546755"
  },
  "fontaine-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "659ed0b4"
  },
  "fontaine-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "34c52086"
  },
  "fusee-d": {
    "w": 191.65,
    "h": 139.79,
    "ox": 95.82,
    "oy": 90.12,
    "v": "5a2a15f0"
  },
  "fusee-d2": {
    "w": 191.65,
    "h": 139.79,
    "ox": 95.82,
    "oy": 90.12,
    "v": "89f0dcb3"
  },
  "fusee-g": {
    "w": 191.65,
    "h": 139.79,
    "ox": 95.82,
    "oy": 90.12,
    "v": "9b1f7b5a"
  },
  "fusee-g2": {
    "w": 191.65,
    "h": 139.79,
    "ox": 95.82,
    "oy": 90.12,
    "v": "4eb219c8"
  },
  "glycine-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "720191c6"
  },
  "glycine-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "b3512801"
  },
  "glycine-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "b8e231ee"
  },
  "glycine-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "d8dbc250"
  },
  "grande-paroi-d": {
    "w": 228.35,
    "h": 156.81,
    "ox": 114.2,
    "oy": 98.06,
    "v": "5948e313"
  },
  "grande-paroi-d2": {
    "w": 228.35,
    "h": 156.81,
    "ox": 114.2,
    "oy": 98.06,
    "v": "b1853af1"
  },
  "grande-paroi-g": {
    "w": 228.35,
    "h": 156.81,
    "ox": 114.2,
    "oy": 98.06,
    "v": "6a5d31e4"
  },
  "grande-paroi-g2": {
    "w": 228.35,
    "h": 156.81,
    "ox": 114.2,
    "oy": 98.06,
    "v": "85881fbd"
  },
  "gratte-ciel-d": {
    "w": 191.65,
    "h": 138.25,
    "ox": 95.82,
    "oy": 88.63,
    "v": "eb2ce950"
  },
  "gratte-ciel-d2": {
    "w": 191.65,
    "h": 138.25,
    "ox": 95.82,
    "oy": 88.63,
    "v": "ef91448b"
  },
  "gratte-ciel-g": {
    "w": 191.65,
    "h": 138.25,
    "ox": 95.82,
    "oy": 88.63,
    "v": "5965ca48"
  },
  "gratte-ciel-g2": {
    "w": 191.65,
    "h": 138.25,
    "ox": 95.82,
    "oy": 88.63,
    "v": "728ad04b"
  },
  "immeuble-d": {
    "w": 162.82,
    "h": 106.91,
    "ox": 81.41,
    "oy": 64.28,
    "v": "ff781c80"
  },
  "immeuble-d2": {
    "w": 162.82,
    "h": 106.91,
    "ox": 81.41,
    "oy": 64.28,
    "v": "d7a84af8"
  },
  "immeuble-g": {
    "w": 162.82,
    "h": 106.91,
    "ox": 81.41,
    "oy": 64.28,
    "v": "4e081237"
  },
  "immeuble-g2": {
    "w": 162.82,
    "h": 106.91,
    "ox": 81.41,
    "oy": 64.28,
    "v": "b5de689e"
  },
  "jardin-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "4fb1ed66"
  },
  "jardin-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "7448a8f5"
  },
  "jardin-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "c323a69e"
  },
  "jardin-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "b66ed5a1"
  },
  "jardin-japonais-d": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "077ed133"
  },
  "jardin-japonais-d2": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "16dd4344"
  },
  "jardin-japonais-g": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "6c78eef0"
  },
  "jardin-japonais-g2": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "b1b53573"
  },
  "kiosque-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "24b4b695"
  },
  "kiosque-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "4140be94"
  },
  "kiosque-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "fbe5ba78"
  },
  "kiosque-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "3b8a576b"
  },
  "lac-d": {
    "w": 191.65,
    "h": 116.05,
    "ox": 95.82,
    "oy": 66.38,
    "v": "151456fa"
  },
  "lac-d2": {
    "w": 191.65,
    "h": 116.05,
    "ox": 95.82,
    "oy": 66.38,
    "v": "895eda77"
  },
  "lac-g": {
    "w": 191.65,
    "h": 116.05,
    "ox": 95.82,
    "oy": 66.38,
    "v": "137d3ae9"
  },
  "lac-g2": {
    "w": 191.65,
    "h": 116.05,
    "ox": 95.82,
    "oy": 66.38,
    "v": "c96d9db8"
  },
  "lavande-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "d781fc6a"
  },
  "lavande-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "2322277a"
  },
  "lavande-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "60a060b0"
  },
  "lavande-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "9370bbc7"
  },
  "magasin-sport-d": {
    "w": 191.65,
    "h": 120.51,
    "ox": 95.82,
    "oy": 70.83,
    "v": "4e1978fd"
  },
  "magasin-sport-d2": {
    "w": 191.65,
    "h": 120.51,
    "ox": 95.82,
    "oy": 70.83,
    "v": "377207d7"
  },
  "magasin-sport-g": {
    "w": 191.65,
    "h": 120.51,
    "ox": 95.82,
    "oy": 70.83,
    "v": "ddd14f3b"
  },
  "magasin-sport-g2": {
    "w": 191.65,
    "h": 120.51,
    "ox": 95.82,
    "oy": 70.83,
    "v": "4500c906"
  },
  "magnolia-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "39871fc3"
  },
  "magnolia-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "a549b40e"
  },
  "magnolia-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "c5fc332f"
  },
  "magnolia-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "ccf2d3d2"
  },
  "maison-bleue-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "34f0589b"
  },
  "maison-bleue-d2": {
    "w": 162.82,
    "h": 103.66,
    "ox": 81.41,
    "oy": 61.02,
    "v": "cd495444"
  },
  "maison-bleue-g": {
    "w": 162.82,
    "h": 103.66,
    "ox": 81.41,
    "oy": 61.02,
    "v": "1e491e76"
  },
  "maison-bleue-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "e9337f1e"
  },
  "maison-jaune-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "237296a0"
  },
  "maison-jaune-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "9f022581"
  },
  "maison-jaune-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "9a09a198"
  },
  "maison-jaune-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "d1321df8"
  },
  "maison-rose-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "0650a3e6"
  },
  "maison-rose-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "f9a27b3f"
  },
  "maison-rose-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "3e885560"
  },
  "maison-rose-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "6a615770"
  },
  "marche-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "53dd7b6a"
  },
  "marche-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "ff60a0b4"
  },
  "marche-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "08c2d845"
  },
  "marche-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "a02337c7"
  },
  "moai-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "25ca0b20"
  },
  "moai-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "87c956fc"
  },
  "moai-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "6dddf5ab"
  },
  "moai-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "ff8dcb71"
  },
  "moulin-d": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "9365a57e"
  },
  "moulin-d2": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "95c5d8bf"
  },
  "moulin-g": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "532a90aa"
  },
  "moulin-g2": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "eeca3865"
  },
  "mur-d": {
    "w": 162.82,
    "h": 106.91,
    "ox": 81.41,
    "oy": 64.28,
    "v": "1777021e"
  },
  "mur-d2": {
    "w": 162.82,
    "h": 106.91,
    "ox": 81.41,
    "oy": 64.28,
    "v": "8cf03728"
  },
  "mur-g": {
    "w": 162.82,
    "h": 106.91,
    "ox": 81.41,
    "oy": 64.28,
    "v": "57193b69"
  },
  "mur-g2": {
    "w": 162.82,
    "h": 106.91,
    "ox": 81.41,
    "oy": 64.28,
    "v": "0cfc57f2"
  },
  "observatoire-d": {
    "w": 191.65,
    "h": 123.42,
    "ox": 95.82,
    "oy": 73.79,
    "v": "5feb48ac"
  },
  "observatoire-d2": {
    "w": 191.65,
    "h": 123.42,
    "ox": 95.82,
    "oy": 73.79,
    "v": "f54f1789"
  },
  "observatoire-g": {
    "w": 191.65,
    "h": 123.42,
    "ox": 95.82,
    "oy": 73.79,
    "v": "9d08a4d5"
  },
  "observatoire-g2": {
    "w": 191.65,
    "h": 123.42,
    "ox": 95.82,
    "oy": 73.79,
    "v": "a9acdf67"
  },
  "phare-d": {
    "w": 198.65,
    "h": 139.54,
    "ox": 81.4,
    "oy": 86.45,
    "v": "d4e19100"
  },
  "phare-d2": {
    "w": 198.65,
    "h": 139.54,
    "ox": 117.24,
    "oy": 85.79,
    "v": "3a63e738"
  },
  "phare-g": {
    "w": 198.65,
    "h": 139.54,
    "ox": 117.24,
    "oy": 86.45,
    "v": "c9682321"
  },
  "phare-g2": {
    "w": 198.65,
    "h": 139.54,
    "ox": 81.4,
    "oy": 85.79,
    "v": "441be95b"
  },
  "pyramide-d": {
    "w": 266.77,
    "h": 174.05,
    "ox": 133.41,
    "oy": 105.66,
    "v": "d926bfdd"
  },
  "pyramide-d2": {
    "w": 266.77,
    "h": 174.05,
    "ox": 133.41,
    "oy": 105.66,
    "v": "94b1d8b5"
  },
  "pyramide-g": {
    "w": 266.77,
    "h": 174.05,
    "ox": 133.41,
    "oy": 105.66,
    "v": "219f258d"
  },
  "pyramide-g2": {
    "w": 266.77,
    "h": 174.05,
    "ox": 133.41,
    "oy": 105.66,
    "v": "e4f9e377"
  },
  "refuge-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "14327b38"
  },
  "refuge-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "24c4400e"
  },
  "refuge-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "d10cf9a3"
  },
  "refuge-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "8ceec47d"
  },
  "roseraie-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "f1d8a097"
  },
  "roseraie-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "b0288491"
  },
  "roseraie-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "e854d254"
  },
  "roseraie-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "b694c744"
  },
  "salle-bloc-d": {
    "w": 191.65,
    "h": 124.97,
    "ox": 95.82,
    "oy": 75.29,
    "v": "6649a1dc"
  },
  "salle-bloc-d2": {
    "w": 191.65,
    "h": 124.97,
    "ox": 95.82,
    "oy": 75.29,
    "v": "4301f5e8"
  },
  "salle-bloc-g": {
    "w": 191.65,
    "h": 124.97,
    "ox": 95.82,
    "oy": 75.29,
    "v": "08c8a4bb"
  },
  "salle-bloc-g2": {
    "w": 191.65,
    "h": 124.97,
    "ox": 95.82,
    "oy": 75.29,
    "v": "054f9c34"
  },
  "sapin-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "07db6f9d"
  },
  "sapin-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "d7c2ce8a"
  },
  "sapin-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "7a0a30a8"
  },
  "sapin-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "7799b666"
  },
  "saule-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "96759d65"
  },
  "saule-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "9f80dd2d"
  },
  "saule-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "1dba24e0"
  },
  "saule-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "af412f38"
  },
  "statue-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "23bac0dc"
  },
  "statue-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "51b1814d"
  },
  "statue-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "418a7021"
  },
  "statue-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "f18af4d0"
  },
  "temple-d": {
    "w": 228.35,
    "h": 141.01,
    "ox": 114.2,
    "oy": 82.21,
    "v": "f30f268a"
  },
  "temple-d2": {
    "w": 228.35,
    "h": 141.01,
    "ox": 114.2,
    "oy": 82.21,
    "v": "44c5e3ef"
  },
  "temple-g": {
    "w": 228.35,
    "h": 141.01,
    "ox": 114.2,
    "oy": 82.21,
    "v": "a0c1ddf1"
  },
  "temple-g2": {
    "w": 228.35,
    "h": 141.01,
    "ox": 114.2,
    "oy": 82.21,
    "v": "b38433b7"
  },
  "tour-eiffel-d": {
    "w": 228.35,
    "h": 183.52,
    "ox": 114.2,
    "oy": 124.72,
    "v": "880e4e16"
  },
  "tour-eiffel-d2": {
    "w": 228.35,
    "h": 183.52,
    "ox": 114.2,
    "oy": 124.72,
    "v": "3ba99c43"
  },
  "tour-eiffel-g": {
    "w": 228.35,
    "h": 183.52,
    "ox": 114.2,
    "oy": 124.72,
    "v": "d1ce09f3"
  },
  "tour-eiffel-g2": {
    "w": 228.35,
    "h": 183.52,
    "ox": 114.2,
    "oy": 124.72,
    "v": "9f9ebc2d"
  },
  "tour-horloge-d": {
    "w": 162.82,
    "h": 121.62,
    "ox": 81.41,
    "oy": 78.98,
    "v": "04ee9e4c"
  },
  "tour-horloge-d2": {
    "w": 162.82,
    "h": 121.62,
    "ox": 81.41,
    "oy": 78.98,
    "v": "3d109d9b"
  },
  "tour-horloge-g": {
    "w": 162.82,
    "h": 121.62,
    "ox": 81.41,
    "oy": 78.98,
    "v": "0bd0c7cb"
  },
  "tour-horloge-g2": {
    "w": 162.82,
    "h": 121.62,
    "ox": 81.41,
    "oy": 78.98,
    "v": "af81a76a"
  },
  "tour-verre-d": {
    "w": 228.35,
    "h": 177.03,
    "ox": 114.2,
    "oy": 118.23,
    "v": "7ee035ec"
  },
  "tour-verre-d2": {
    "w": 228.35,
    "h": 177.03,
    "ox": 114.2,
    "oy": 118.23,
    "v": "b99a29a1"
  },
  "tour-verre-g": {
    "w": 228.35,
    "h": 177.03,
    "ox": 114.2,
    "oy": 118.23,
    "v": "24a6652e"
  },
  "tour-verre-g2": {
    "w": 228.35,
    "h": 177.03,
    "ox": 114.2,
    "oy": 118.23,
    "v": "3c8fd13c"
  },
  "villa-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "5bb97a54"
  },
  "villa-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "c664d369"
  },
  "villa-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "239eb211"
  },
  "villa-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "d73e7d89"
  }
}
/** Raccords de chemin de nuit (clé « id-sens-numéro ») : version de l'image */
export const NUIT_RACCORDS: Record<string, string> = {
  "arbre-cabane-d-0": "ab77f384",
  "arbre-cabane-d2-0": "6a75272d",
  "arbre-cabane-g-0": "cb40a2b3",
  "arbre-cabane-g2-0": "3077e3b5",
  "arbre-d-0": "c474c9c8",
  "arbre-d2-0": "b45f56a7",
  "arbre-g-0": "1d7ba9b0",
  "arbre-g2-0": "b87502f2",
  "arche-d-0": "40e82ae2",
  "arche-d2-0": "23001d5e",
  "arche-g-0": "03d4b077",
  "arche-g2-0": "0003a696",
  "boulangerie-d-0": "23f52cd2",
  "boulangerie-d2-0": "b279e863",
  "boulangerie-g-0": "78e125a9",
  "boulangerie-g2-0": "89063b07",
  "cafe-d-0": "0012cf43",
  "cafe-d2-0": "b741fed9",
  "cafe-g-0": "602298d5",
  "cafe-g2-0": "559dd69f",
  "cerisier-d-0": "90a4df5b",
  "cerisier-d2-0": "731487f9",
  "cerisier-g-0": "f5ec92e0",
  "cerisier-g2-0": "ab7f9a9e",
  "chalet-d-0": "afa249ca",
  "chalet-d2-0": "adad7781",
  "chalet-g-0": "0ff4e42b",
  "chalet-g2-0": "9f027585",
  "chateau-d-0": "38e2bbe5",
  "chateau-d2-0": "5d74223d",
  "chateau-g-0": "1adb5f05",
  "chateau-g2-0": "14beca25",
  "colisee-d-0": "504a1a5e",
  "colisee-d2-0": "edf33696",
  "colisee-g-0": "86d3f9d5",
  "colisee-g2-0": "411d9922",
  "coquelicots-d-0": "1ae0e036",
  "coquelicots-d-1": "2b3d71ca",
  "coquelicots-d2-0": "a702ca4e",
  "coquelicots-d2-1": "a1203e7e",
  "coquelicots-g-0": "6720aa57",
  "coquelicots-g-1": "38d20354",
  "coquelicots-g2-0": "465b13aa",
  "coquelicots-g2-1": "08f3199c",
  "cytise-d-0": "237f50ab",
  "cytise-d2-0": "22a4ad1d",
  "cytise-g-0": "7aad6ffb",
  "cytise-g2-0": "06c9c53f",
  "falaise-d-0": "cd777bfb",
  "falaise-d2-0": "6c22df0d",
  "falaise-g-0": "55ee4380",
  "falaise-g2-0": "7e548b95",
  "fontaine-d-0": "31f283f3",
  "fontaine-d-1": "53094ffa",
  "fontaine-d-2": "4bd6e9b3",
  "fontaine-d-3": "c09cb3a6",
  "fontaine-d2-0": "ff4a07f2",
  "fontaine-d2-1": "27e9a58d",
  "fontaine-d2-2": "5e74f793",
  "fontaine-d2-3": "18cc01fc",
  "fontaine-g-0": "adc4cab2",
  "fontaine-g-1": "34c93cde",
  "fontaine-g-2": "33e45bb3",
  "fontaine-g-3": "f8e4e955",
  "fontaine-g2-0": "9ffeb565",
  "fontaine-g2-1": "ce984e45",
  "fontaine-g2-2": "3f95af4a",
  "fontaine-g2-3": "99802333",
  "fusee-d-0": "af7f5837",
  "fusee-d2-0": "317b05cc",
  "fusee-g-0": "9b3bcf81",
  "fusee-g2-0": "3d47fcc9",
  "glycine-d-0": "39d3a5ad",
  "glycine-d2-0": "71d460f4",
  "glycine-g-0": "a5e82868",
  "glycine-g2-0": "baea43a3",
  "grande-paroi-d-0": "cd4d37cd",
  "grande-paroi-d2-0": "128d4317",
  "grande-paroi-g-0": "7f1557dc",
  "grande-paroi-g2-0": "196121d7",
  "gratte-ciel-d-0": "dd2a238c",
  "gratte-ciel-d2-0": "3df4c4a8",
  "gratte-ciel-g-0": "a2d00eaf",
  "gratte-ciel-g2-0": "d1ca0fae",
  "immeuble-d-0": "e56be300",
  "immeuble-d2-0": "55093ef3",
  "immeuble-g-0": "c0de16f4",
  "immeuble-g2-0": "cd4f647a",
  "jardin-d-0": "9609ddc1",
  "jardin-d-1": "ea0036a0",
  "jardin-d-2": "ee5a4356",
  "jardin-d-3": "57b3e732",
  "jardin-d2-0": "0e3656e7",
  "jardin-d2-1": "54e405cb",
  "jardin-d2-2": "728cd6fa",
  "jardin-d2-3": "2df36113",
  "jardin-g-0": "688dd00f",
  "jardin-g-1": "c6f13565",
  "jardin-g-2": "2f7caebf",
  "jardin-g-3": "eea7221d",
  "jardin-g2-0": "1bf4d746",
  "jardin-g2-1": "918cb52f",
  "jardin-g2-2": "1b3ec45d",
  "jardin-g2-3": "262346cd",
  "jardin-japonais-d-0": "5003b149",
  "jardin-japonais-d-1": "bb915565",
  "jardin-japonais-d2-0": "323aba99",
  "jardin-japonais-d2-1": "70ea1b75",
  "jardin-japonais-g-0": "619b1062",
  "jardin-japonais-g-1": "0319cd4b",
  "jardin-japonais-g2-0": "b757e7d5",
  "jardin-japonais-g2-1": "66bd7d62",
  "kiosque-d-0": "626bcc30",
  "kiosque-d2-0": "31271c9c",
  "kiosque-g-0": "8f661452",
  "kiosque-g2-0": "dc5d7255",
  "magasin-sport-d-0": "500907b0",
  "magasin-sport-d2-0": "f1a04e0d",
  "magasin-sport-g-0": "cd651173",
  "magasin-sport-g2-0": "1dbe7ca9",
  "magnolia-d-0": "d2c983df",
  "magnolia-d2-0": "99c65785",
  "magnolia-g-0": "ebf80e6d",
  "magnolia-g2-0": "10cce712",
  "maison-bleue-d-0": "e2ea0f43",
  "maison-bleue-d2-0": "fafab3a8",
  "maison-bleue-g-0": "7f091463",
  "maison-bleue-g2-0": "33685600",
  "maison-jaune-d-0": "536b8c11",
  "maison-jaune-d2-0": "7647718e",
  "maison-jaune-g-0": "76fbd203",
  "maison-jaune-g2-0": "51751750",
  "maison-rose-d-0": "397921be",
  "maison-rose-d2-0": "82472c61",
  "maison-rose-g-0": "520311ea",
  "maison-rose-g2-0": "b60d4796",
  "moai-d-0": "3a4848fd",
  "moai-d2-0": "74142d43",
  "moai-g-0": "b91faca5",
  "moai-g2-0": "a2ba223e",
  "moulin-d-0": "8f65e980",
  "moulin-d-1": "59bab846",
  "moulin-d2-0": "85468df9",
  "moulin-d2-1": "36b9cc7f",
  "moulin-g-0": "6052624e",
  "moulin-g-1": "90253fe5",
  "moulin-g2-0": "7125f6e0",
  "moulin-g2-1": "a0b77af8",
  "observatoire-d-0": "5b3cb294",
  "observatoire-d2-0": "132f168f",
  "observatoire-g-0": "74095b98",
  "observatoire-g2-0": "e0c88372",
  "phare-d-0": "90288f46",
  "phare-d2-0": "32a72a6f",
  "phare-g-0": "f61ed2ce",
  "phare-g2-0": "c85063fb",
  "refuge-d-0": "363031d8",
  "refuge-d2-0": "10b883fe",
  "refuge-g-0": "5377b717",
  "refuge-g2-0": "d6683d5c",
  "roseraie-d-0": "ac16ddb5",
  "roseraie-d-1": "d523deb1",
  "roseraie-d2-0": "f28ddd0c",
  "roseraie-d2-1": "bf5f0aff",
  "roseraie-g-0": "4c35c677",
  "roseraie-g-1": "abf07d22",
  "roseraie-g2-0": "3b15af1c",
  "roseraie-g2-1": "f4de3a44",
  "salle-bloc-d-0": "e7b5f565",
  "salle-bloc-d-1": "91b0bb4a",
  "salle-bloc-d2-0": "3aa649d4",
  "salle-bloc-d2-1": "6941a81c",
  "salle-bloc-g-0": "0ea7373e",
  "salle-bloc-g-1": "7897c83a",
  "salle-bloc-g2-0": "840b755d",
  "salle-bloc-g2-1": "88dcf3f5",
  "statue-d-0": "2476c969",
  "statue-d2-0": "4adfb02c",
  "statue-g-0": "685fc20d",
  "statue-g2-0": "062f3f2a",
  "temple-d-0": "a9a736bf",
  "temple-d2-0": "c5da3232",
  "temple-g-0": "1f3fd62b",
  "temple-g2-0": "44832296",
  "tour-eiffel-d-0": "d4da1797",
  "tour-eiffel-d-1": "87403530",
  "tour-eiffel-d-2": "a02f55ec",
  "tour-eiffel-d-3": "a7663bab",
  "tour-eiffel-d2-0": "631d68d2",
  "tour-eiffel-d2-1": "fd8c1303",
  "tour-eiffel-d2-2": "9f996b90",
  "tour-eiffel-d2-3": "ed0f10f7",
  "tour-eiffel-g-0": "66987d87",
  "tour-eiffel-g-1": "4e4b3b73",
  "tour-eiffel-g-2": "daa5a5c9",
  "tour-eiffel-g-3": "e2640d95",
  "tour-eiffel-g2-0": "094fcef8",
  "tour-eiffel-g2-1": "2584c2b1",
  "tour-eiffel-g2-2": "953112a0",
  "tour-eiffel-g2-3": "89197716",
  "tour-horloge-d-0": "432e5aab",
  "tour-horloge-d2-0": "ce412fa3",
  "tour-horloge-g-0": "0b9fef33",
  "tour-horloge-g2-0": "29cc30f0",
  "tour-verre-d-0": "30e20999",
  "tour-verre-d2-0": "04b28430",
  "tour-verre-g-0": "82f66606",
  "tour-verre-g2-0": "3bcf7c82",
  "villa-d-0": "9136e06e",
  "villa-d2-0": "f9c7f539",
  "villa-g-0": "838af7a8",
  "villa-g2-0": "6d081103"
}
