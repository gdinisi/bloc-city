// Généré par atelier-ville/nuit-appli.mjs — ne pas modifier à la main.
import type { Sprite } from './sprites'

/** Bâtiments (id-sens) et sols disponibles de nuit, avec la version de leur image ;
 * les autres gardent leur image de jour */
export const NUIT_BATS: Record<string, string> = {
  "arbre-cabane-d": "b05abc59",
  "arbre-cabane-d2": "29270e0a",
  "arbre-cabane-g": "d63c1142",
  "arbre-cabane-g2": "9daf1812",
  "arbre-d": "1f312c06",
  "arbre-d2": "bbde5d22",
  "arbre-g": "708a6438",
  "arbre-g2": "0f89d33b",
  "arbre-givre-d": "7572f20d",
  "arbre-givre-d2": "4a1c85f8",
  "arbre-givre-g": "c997c5e2",
  "arbre-givre-g2": "67dd59f6",
  "arche-d": "f047c776",
  "arche-d2": "0cd0eb9a",
  "arche-g": "b1e590bc",
  "arche-g2": "f046cccf",
  "bloc-d": "d788e72d",
  "bloc-d2": "42b34190",
  "bloc-g": "55c365e2",
  "bloc-g2": "5161b850",
  "bonhomme-neige-d": "d75703a2",
  "bonhomme-neige-d2": "4ee4ec46",
  "bonhomme-neige-g": "cb9167ff",
  "bonhomme-neige-g2": "6b5f4737",
  "boulangerie-d": "5cca520e",
  "boulangerie-d2": "f4b60e4e",
  "boulangerie-g": "f94fff94",
  "boulangerie-g2": "dd09b002",
  "cactus-d": "9315021f",
  "cactus-d2": "8ff3b790",
  "cactus-g": "c764648e",
  "cactus-g2": "860ac2ca",
  "cafe-d": "1f0860dc",
  "cafe-d2": "8b816a6e",
  "cafe-g": "2e548c2c",
  "cafe-g2": "88eabb5e",
  "caravane-d": "f76c63d9",
  "caravane-d2": "558b9db6",
  "caravane-g": "328cd0fa",
  "caravane-g2": "69d573cb",
  "cascade-glace-d": "33b98f5b",
  "cascade-glace-d2": "067dba64",
  "cascade-glace-g": "c7735803",
  "cascade-glace-g2": "5b97069d",
  "cerisier-d": "e97a9df3",
  "cerisier-d2": "600d2ece",
  "cerisier-g": "cf8c0592",
  "cerisier-g2": "b8d08f28",
  "chalet-d": "a2845c9b",
  "chalet-d2": "be74a42e",
  "chalet-g": "7041a369",
  "chalet-g2": "c2af2579",
  "chateau-d": "fd7c2671",
  "chateau-d2": "3a6fcb92",
  "chateau-g": "c120b8d7",
  "chateau-g2": "4b1da662",
  "colisee-d": "3b671401",
  "colisee-d2": "b6979ef9",
  "colisee-g": "4452ba7e",
  "colisee-g2": "859d1c85",
  "coquelicots-d": "6c9cdc10",
  "coquelicots-d2": "dca76fd2",
  "coquelicots-g": "fd4501d4",
  "coquelicots-g2": "85c5e63e",
  "cytise-d": "43d3421a",
  "cytise-d2": "1d47d7b8",
  "cytise-g": "45d0f55f",
  "cytise-g2": "e4495a39",
  "erable-d": "701849ac",
  "erable-d2": "36025287",
  "erable-g": "5150c931",
  "erable-g2": "b86a31a6",
  "falaise-d": "97c6601f",
  "falaise-d2": "7c337ab6",
  "falaise-g": "f30cf4e0",
  "falaise-g2": "0d3f120f",
  "fontaine-d": "f0ca29e0",
  "fontaine-d2": "d587519f",
  "fontaine-g": "3a3be609",
  "fontaine-g2": "b8db9377",
  "fusee-d": "9de9fd71",
  "fusee-d2": "f8d656a6",
  "fusee-g": "42677b18",
  "fusee-g2": "eb20037b",
  "glycine-d": "4890d01e",
  "glycine-d2": "4f11ccf9",
  "glycine-g": "f023772b",
  "glycine-g2": "6a93664f",
  "grande-paroi-d": "117423e4",
  "grande-paroi-d2": "b92e276b",
  "grande-paroi-g": "4b3a2c1e",
  "grande-paroi-g2": "6c8caaa7",
  "gratte-ciel-d": "b456c748",
  "gratte-ciel-d2": "757d8b2c",
  "gratte-ciel-g": "adfc89c1",
  "gratte-ciel-g2": "b5f7127e",
  "igloo-d": "78f820f1",
  "igloo-d2": "1d6f0514",
  "igloo-g": "826e81ed",
  "igloo-g2": "f01cc108",
  "immeuble-d": "76a454b0",
  "immeuble-d2": "4ea74048",
  "immeuble-g": "1982667a",
  "immeuble-g2": "fe0eed8b",
  "jardin-d": "20663663",
  "jardin-d2": "f8a1c546",
  "jardin-g": "7a5851ee",
  "jardin-g2": "cbe3edf5",
  "jardin-japonais-d": "9e9a0287",
  "jardin-japonais-d2": "41fcf374",
  "jardin-japonais-g": "4e0c8fd5",
  "jardin-japonais-g2": "decb0a66",
  "kiosque-d": "8ca61247",
  "kiosque-d2": "02585968",
  "kiosque-g": "804cc0d1",
  "kiosque-g2": "841aab5e",
  "lac-d": "a3d73608",
  "lac-d2": "07071988",
  "lac-g": "2c43d54c",
  "lac-g2": "7126d74c",
  "lavande-d": "d1a1085a",
  "lavande-d2": "d160685c",
  "lavande-g": "911a53a5",
  "lavande-g2": "c50b2881",
  "magasin-sport-d": "c4831e12",
  "magasin-sport-d2": "552401d6",
  "magasin-sport-g": "d7a2562e",
  "magasin-sport-g2": "be38c08c",
  "magnolia-d": "d53560a5",
  "magnolia-d2": "315454fa",
  "magnolia-g": "7bde9736",
  "magnolia-g2": "f9cf9152",
  "maison-bleue-d": "205b95ae",
  "maison-bleue-d2": "790e4fd9",
  "maison-bleue-g": "7cdf866c",
  "maison-bleue-g2": "82b57ff8",
  "maison-jaune-d": "80da09a0",
  "maison-jaune-d2": "8cb88f44",
  "maison-jaune-g": "4b9c2ba2",
  "maison-jaune-g2": "7d6701a1",
  "maison-rose-d": "fe1f71f1",
  "maison-rose-d2": "c12be7b1",
  "maison-rose-g": "008efc24",
  "maison-rose-g2": "3319443f",
  "maison-terre-d": "2a84f265",
  "maison-terre-d2": "96636b88",
  "maison-terre-g": "c3a69e1c",
  "maison-terre-g2": "488ea371",
  "marche-d": "62464cb8",
  "marche-d2": "54bc5d10",
  "marche-g": "194da2ab",
  "marche-g2": "55d73af8",
  "marche-noel-d": "a44bcbd9",
  "marche-noel-d2": "3f9ab438",
  "marche-noel-g": "6d870c44",
  "marche-noel-g2": "1c9f38b5",
  "moai-d": "10c872fd",
  "moai-d2": "467af88a",
  "moai-g": "ff10b72f",
  "moai-g2": "442133b2",
  "montgolfiere-d": "fae89f97",
  "montgolfiere-d2": "1dc3391f",
  "montgolfiere-g": "ab36173b",
  "montgolfiere-g2": "b963418b",
  "moulin-d": "863b90de",
  "moulin-d2": "f25ebcb7",
  "moulin-g": "251fa4ec",
  "moulin-g2": "99c0178d",
  "mur-d": "0577841e",
  "mur-d2": "869144f3",
  "mur-g": "a946a8a1",
  "mur-g2": "c888149e",
  "oasis-d": "a5b106dd",
  "oasis-d2": "1ae1a36f",
  "oasis-g": "30d77760",
  "oasis-g2": "072f1f93",
  "observatoire-d": "4c90ddae",
  "observatoire-d2": "3bd0e4c9",
  "observatoire-g": "4ba873b1",
  "observatoire-g2": "bbf8649d",
  "palais-glace-d": "75bbdac5",
  "palais-glace-d2": "624bf183",
  "palais-glace-g": "9b361172",
  "palais-glace-g2": "b83375ab",
  "palais-sables-d": "b2ff5db2",
  "palais-sables-d2": "45e75933",
  "palais-sables-g": "f8c07609",
  "palais-sables-g2": "2995896f",
  "palmeraie-d": "d54ef75b",
  "palmeraie-d2": "615706e7",
  "palmeraie-g": "4315ed6f",
  "palmeraie-g2": "caabc794",
  "patinoire-d": "7a40b978",
  "patinoire-d2": "ab28752c",
  "patinoire-g": "6ff2ee8c",
  "patinoire-g2": "375d11a6",
  "phare-d": "9ac856f5",
  "phare-d2": "57a52f5e",
  "phare-g": "3353da68",
  "phare-g2": "d89b8f3e",
  "piste-luge-d": "f6b02b48",
  "piste-luge-d2": "b0ce6cb7",
  "piste-luge-g": "5b50d2fd",
  "piste-luge-g2": "70b3f345",
  "puits-d": "cc3dd2b6",
  "puits-d2": "06a638c8",
  "puits-g": "92cc34b3",
  "puits-g2": "604f5db7",
  "pyramide-d": "0ea0af04",
  "pyramide-d2": "61a6dcdf",
  "pyramide-g": "6005a543",
  "pyramide-g2": "cf3f03d0",
  "refuge-d": "10f145fc",
  "refuge-d2": "f28ca299",
  "refuge-g": "95b0823a",
  "refuge-g2": "6f035a89",
  "refuge-neige-d": "755525cb",
  "refuge-neige-d2": "f4581d2e",
  "refuge-neige-g": "545cc0f1",
  "refuge-neige-g2": "c4e33474",
  "roseraie-d": "fe21c955",
  "roseraie-d2": "88fb85e6",
  "roseraie-g": "f284dd20",
  "roseraie-g2": "bf0ef630",
  "salle-bloc-d": "5715fc82",
  "salle-bloc-d2": "64dc3a72",
  "salle-bloc-g": "7505de14",
  "salle-bloc-g2": "3d742bb7",
  "sapin-d": "9513563e",
  "sapin-d2": "619dfebf",
  "sapin-g": "6e207729",
  "sapin-g2": "02b2769a",
  "sapin-noel-d": "86f63323",
  "sapin-noel-d2": "70f7dc67",
  "sapin-noel-g": "c989d68c",
  "sapin-noel-g2": "cf37e7b1",
  "sapins-neige-d": "cb44500e",
  "sapins-neige-d2": "c55420e3",
  "sapins-neige-g": "4d6e4966",
  "sapins-neige-g2": "c488012c",
  "saule-d": "2f03ca4b",
  "saule-d2": "c4f8e43e",
  "saule-g": "aa21197a",
  "saule-g2": "f27cfb60",
  "souk-d": "965aa3af",
  "souk-d2": "32ed1ac5",
  "souk-g": "dfe04031",
  "souk-g2": "2471dc28",
  "statue-d": "9bfd2f12",
  "statue-d2": "12ae7c33",
  "statue-g": "58ed134a",
  "statue-g2": "42a95a09",
  "temple-d": "1b8b9ee6",
  "temple-d2": "3032c0a8",
  "temple-g": "5c7b0383",
  "temple-g2": "5d0f5869",
  "temple-sables-d": "df14c7dc",
  "temple-sables-d2": "125f3392",
  "temple-sables-g": "88dfbc71",
  "temple-sables-g2": "06d390b7",
  "tente-berbere-d": "9e16e171",
  "tente-berbere-d2": "a83ce838",
  "tente-berbere-g": "c27b08d5",
  "tente-berbere-g2": "002c528e",
  "tour-eiffel-d": "72fbc300",
  "tour-eiffel-d2": "26539d5a",
  "tour-eiffel-g": "1ec00e98",
  "tour-eiffel-g2": "90ee44b7",
  "tour-horloge-d": "2746a682",
  "tour-horloge-d2": "140ec260",
  "tour-horloge-g": "0f7335fe",
  "tour-horloge-g2": "85d77d98",
  "tour-verre-d": "a04acdf5",
  "tour-verre-d2": "48dd7bda",
  "tour-verre-g": "3b5f6152",
  "tour-verre-g2": "e0a14243",
  "tours-gres-d": "21632963",
  "tours-gres-d2": "4552c910",
  "tours-gres-g": "53eb268d",
  "tours-gres-g2": "b0dc209f",
  "traineau-d": "57226f46",
  "traineau-d2": "21318c2f",
  "traineau-g": "b0c335ff",
  "traineau-g2": "a8e816a0",
  "villa-d": "42b1bb35",
  "villa-d2": "00368c6e",
  "villa-g": "c5b9ecf8",
  "villa-g2": "9a01d891"
}
export const NUIT_SOLS: Record<string, string> = {
  "bord-fleurs-00000001": "520b5987",
  "bord-fleurs-00000010": "12e50611",
  "bord-fleurs-00000011": "44bfb136",
  "bord-fleurs-00000100": "157fc425",
  "bord-fleurs-00000101": "f6b841ad",
  "bord-fleurs-00000110": "87ab04a7",
  "bord-fleurs-00000111": "fc1b2b30",
  "bord-fleurs-00001000": "36db6f6b",
  "bord-fleurs-00001001": "3c571260",
  "bord-fleurs-00001010": "aa2cf598",
  "bord-fleurs-00001011": "3bcc3b4b",
  "bord-fleurs-00001100": "9b7b89c2",
  "bord-fleurs-00001101": "8991e9dc",
  "bord-fleurs-00001110": "3e3e24ad",
  "bord-fleurs-00001111": "c85dbaa9",
  "bord-fleurs-00010000": "f970f47a",
  "bord-fleurs-00010100": "51c0da51",
  "bord-fleurs-00011000": "f61700d6",
  "bord-fleurs-00011100": "be4b2826",
  "bord-fleurs-00100000": "f561bc7d",
  "bord-fleurs-00100001": "a02d519c",
  "bord-fleurs-00101000": "996d83ba",
  "bord-fleurs-00101001": "bbdbcdaa",
  "bord-fleurs-00110000": "09eb8c50",
  "bord-fleurs-00111000": "c693f70e",
  "bord-fleurs-01000000": "43fb384a",
  "bord-fleurs-01000001": "72cdf997",
  "bord-fleurs-01000010": "7618ccf5",
  "bord-fleurs-01000011": "7e02fa6f",
  "bord-fleurs-01010000": "365ededf",
  "bord-fleurs-01100000": "21634041",
  "bord-fleurs-01100001": "21d73c4b",
  "bord-fleurs-01110000": "32f96d3a",
  "bord-fleurs-10000000": "0aef42a6",
  "bord-fleurs-10000010": "0482fd6d",
  "bord-fleurs-10000100": "a77ebcbc",
  "bord-fleurs-10000110": "6d1f5b93",
  "bord-fleurs-10010000": "a4c807c9",
  "bord-fleurs-10010100": "9fec64c8",
  "bord-fleurs-10100000": "08c4713c",
  "bord-fleurs-10110000": "0ecf2427",
  "bord-fleurs-11000000": "5ade0b14",
  "bord-fleurs-11000010": "3fd907d5",
  "bord-fleurs-11010000": "f93de117",
  "bord-fleurs-11100000": "e61621c3",
  "bord-fleurs-11110000": "d5ad9b7f",
  "bord-herbe-00000001": "685090c5",
  "bord-herbe-00000010": "223bd376",
  "bord-herbe-00000011": "ad241664",
  "bord-herbe-00000100": "85847c3e",
  "bord-herbe-00000101": "3b8933c9",
  "bord-herbe-00000110": "9b7ac903",
  "bord-herbe-00000111": "d9e24e09",
  "bord-herbe-00001000": "8315401b",
  "bord-herbe-00001001": "adc6d8cb",
  "bord-herbe-00001010": "88f37092",
  "bord-herbe-00001011": "95d1c45f",
  "bord-herbe-00001100": "3e0cdfb4",
  "bord-herbe-00001101": "18fb674e",
  "bord-herbe-00001110": "5234e63f",
  "bord-herbe-00001111": "75b8c6a6",
  "bord-herbe-00010000": "75d0f668",
  "bord-herbe-00010100": "aeaee1f9",
  "bord-herbe-00011000": "58207e7e",
  "bord-herbe-00011100": "9dc8bb62",
  "bord-herbe-00100000": "3d9cb64f",
  "bord-herbe-00100001": "4eb56f4a",
  "bord-herbe-00101000": "373255c0",
  "bord-herbe-00101001": "4f7a8e1d",
  "bord-herbe-00110000": "565a0e9d",
  "bord-herbe-00111000": "55d909c6",
  "bord-herbe-01000000": "4967e065",
  "bord-herbe-01000001": "be9f7e29",
  "bord-herbe-01000010": "d0948f8a",
  "bord-herbe-01000011": "dffabc0c",
  "bord-herbe-01010000": "4dd83de4",
  "bord-herbe-01100000": "bb1b4e99",
  "bord-herbe-01100001": "1caf89cd",
  "bord-herbe-01110000": "7d682a0a",
  "bord-herbe-10000000": "9f2c2765",
  "bord-herbe-10000010": "698cb536",
  "bord-herbe-10000100": "88fe868c",
  "bord-herbe-10000110": "fcaf51db",
  "bord-herbe-10010000": "ef0506e0",
  "bord-herbe-10010100": "5c470b7e",
  "bord-herbe-10100000": "b0a0dbb8",
  "bord-herbe-10110000": "0634e19f",
  "bord-herbe-11000000": "4095435d",
  "bord-herbe-11000010": "850032b3",
  "bord-herbe-11010000": "97604b93",
  "bord-herbe-11100000": "9d70dd91",
  "bord-herbe-11110000": "dedecfa2",
  "bord-neige-00000001": "9b447727",
  "bord-neige-00000010": "25ad7c26",
  "bord-neige-00000011": "f79efef5",
  "bord-neige-00000100": "7f97ed47",
  "bord-neige-00000101": "8deb36d3",
  "bord-neige-00000110": "f2de743c",
  "bord-neige-00000111": "d297ff09",
  "bord-neige-00001000": "43a0e990",
  "bord-neige-00001001": "40370281",
  "bord-neige-00001010": "f60b0831",
  "bord-neige-00001011": "995f9035",
  "bord-neige-00001100": "658bfd05",
  "bord-neige-00001101": "0d41bbdf",
  "bord-neige-00001110": "393c41f5",
  "bord-neige-00001111": "2dcf5db5",
  "bord-neige-00010000": "e01ffa87",
  "bord-neige-00010100": "8c57031d",
  "bord-neige-00011000": "ebb8e32e",
  "bord-neige-00011100": "f8ab052b",
  "bord-neige-00100000": "b6fa96ce",
  "bord-neige-00100001": "56134e96",
  "bord-neige-00101000": "eb0218dd",
  "bord-neige-00101001": "bb8a8d69",
  "bord-neige-00110000": "cbe294d8",
  "bord-neige-00111000": "ba07fbaf",
  "bord-neige-01000000": "d0317789",
  "bord-neige-01000001": "6930fc04",
  "bord-neige-01000010": "3d4aa2a5",
  "bord-neige-01000011": "f5b91e56",
  "bord-neige-01010000": "c90f0f36",
  "bord-neige-01100000": "d0d3480c",
  "bord-neige-01100001": "9d529d02",
  "bord-neige-01110000": "aa8498a2",
  "bord-neige-10000000": "8d37a08c",
  "bord-neige-10000010": "8a081a2c",
  "bord-neige-10000100": "45051241",
  "bord-neige-10000110": "086c9763",
  "bord-neige-10010000": "205b21ef",
  "bord-neige-10010100": "b01bbece",
  "bord-neige-10100000": "76f4f3b9",
  "bord-neige-10110000": "82ce86f8",
  "bord-neige-11000000": "d3c53013",
  "bord-neige-11000010": "f56dbab0",
  "bord-neige-11010000": "c8dd5eda",
  "bord-neige-11100000": "7a040396",
  "bord-neige-11110000": "c2f888a6",
  "bord-sable-00000001": "c9bb6b5a",
  "bord-sable-00000010": "ea19a169",
  "bord-sable-00000011": "8793dfba",
  "bord-sable-00000100": "0bb420fc",
  "bord-sable-00000101": "d1fe5e2b",
  "bord-sable-00000110": "1351d57b",
  "bord-sable-00000111": "280f008c",
  "bord-sable-00001000": "4123435e",
  "bord-sable-00001001": "f356c8c7",
  "bord-sable-00001010": "be207059",
  "bord-sable-00001011": "1da09cd3",
  "bord-sable-00001100": "6d9c657d",
  "bord-sable-00001101": "5af5b426",
  "bord-sable-00001110": "b87e627f",
  "bord-sable-00001111": "ed0a71b2",
  "bord-sable-00010000": "24e57fea",
  "bord-sable-00010100": "6f8bc412",
  "bord-sable-00011000": "3721dcfb",
  "bord-sable-00011100": "769c680f",
  "bord-sable-00100000": "398e7ff9",
  "bord-sable-00100001": "00e72688",
  "bord-sable-00101000": "fbb95654",
  "bord-sable-00101001": "27caea09",
  "bord-sable-00110000": "158a2398",
  "bord-sable-00111000": "78972c54",
  "bord-sable-01000000": "81209de5",
  "bord-sable-01000001": "0b938080",
  "bord-sable-01000010": "ffc7da28",
  "bord-sable-01000011": "8e0e8a8c",
  "bord-sable-01010000": "1f08bca7",
  "bord-sable-01100000": "2f550727",
  "bord-sable-01100001": "bf0eaa22",
  "bord-sable-01110000": "db874aaa",
  "bord-sable-10000000": "f0824103",
  "bord-sable-10000010": "5bfebe03",
  "bord-sable-10000100": "306d572e",
  "bord-sable-10000110": "f119814f",
  "bord-sable-10010000": "dd541ecf",
  "bord-sable-10010100": "0b67b6d0",
  "bord-sable-10100000": "99f3eda0",
  "bord-sable-10110000": "9269a412",
  "bord-sable-11000000": "67f2fad0",
  "bord-sable-11000010": "b3872103",
  "bord-sable-11010000": "02cf99c6",
  "bord-sable-11100000": "8311e6fb",
  "bord-sable-11110000": "63d13813",
  "falaise-c-1-1": "89a791c8",
  "falaise-c-1-2": "710e1128",
  "falaise-c-1-3": "439c0644",
  "falaise-c-1-4": "2d94c796",
  "falaise-c-2-1": "eaa9e8c4",
  "falaise-c-2-2": "cafce13e",
  "falaise-c-2-3": "9e7f9b82",
  "falaise-c-2-4": "8bee988f",
  "falaise-c-3-1": "77c9aa95",
  "falaise-c-3-2": "3eb91ba1",
  "falaise-c-3-3": "a887dc3b",
  "falaise-c-3-4": "60ab8890",
  "falaise-c-4-1": "82154eba",
  "falaise-c-4-2": "6e53daa9",
  "falaise-c-4-3": "59cf7a40",
  "falaise-c-4-4": "0250e633",
  "falaise-d-1": "83984a79",
  "falaise-d-2": "90144ca3",
  "falaise-d-3": "09cd75e4",
  "falaise-d-4": "21dd6166",
  "falaise-g-1": "cabbe750",
  "falaise-g-2": "46073198",
  "falaise-g-3": "f393458b",
  "falaise-g-4": "c0dfee01",
  "falaise-neige-c-1-1": "7c662a46",
  "falaise-neige-c-1-2": "c443f465",
  "falaise-neige-c-1-3": "9dbd3f7b",
  "falaise-neige-c-1-4": "d7d44b44",
  "falaise-neige-c-2-1": "334f037d",
  "falaise-neige-c-2-2": "ae537e77",
  "falaise-neige-c-2-3": "8292acb3",
  "falaise-neige-c-2-4": "6df6f46c",
  "falaise-neige-c-3-1": "82e6087e",
  "falaise-neige-c-3-2": "57e1a43e",
  "falaise-neige-c-3-3": "187c6a1d",
  "falaise-neige-c-3-4": "38c7506b",
  "falaise-neige-c-4-1": "f0efaa97",
  "falaise-neige-c-4-2": "52690e59",
  "falaise-neige-c-4-3": "8a5bea73",
  "falaise-neige-c-4-4": "d51a308e",
  "falaise-neige-d-1": "b1a7cfd0",
  "falaise-neige-d-2": "b9bea4c5",
  "falaise-neige-d-3": "2e7cb99e",
  "falaise-neige-d-4": "43e03441",
  "falaise-neige-g-1": "f2bcd1db",
  "falaise-neige-g-2": "ab41e40b",
  "falaise-neige-g-3": "727cfe42",
  "falaise-neige-g-4": "20155da1",
  "falaise-sable-c-1-1": "8ef85b1d",
  "falaise-sable-c-1-2": "e6494bb1",
  "falaise-sable-c-1-3": "df16c1da",
  "falaise-sable-c-1-4": "2e4a46f0",
  "falaise-sable-c-2-1": "bfee0765",
  "falaise-sable-c-2-2": "27042ffc",
  "falaise-sable-c-2-3": "4bc6bad1",
  "falaise-sable-c-2-4": "29a11eba",
  "falaise-sable-c-3-1": "a2e513d0",
  "falaise-sable-c-3-2": "a0550516",
  "falaise-sable-c-3-3": "2a8ab377",
  "falaise-sable-c-3-4": "a5c1ce08",
  "falaise-sable-c-4-1": "bcf3f762",
  "falaise-sable-c-4-2": "a97485c9",
  "falaise-sable-c-4-3": "9f764188",
  "falaise-sable-c-4-4": "dec9a6ca",
  "falaise-sable-d-1": "b071d362",
  "falaise-sable-d-2": "4a6298dc",
  "falaise-sable-d-3": "6281fb10",
  "falaise-sable-d-4": "e7a6d005",
  "falaise-sable-g-1": "db039ccc",
  "falaise-sable-g-2": "bc1f8913",
  "falaise-sable-g-3": "8d682275",
  "falaise-sable-g-4": "502d9b5b",
  "fleurs-0": "b2ca8859",
  "fleurs-1": "b9b8809d",
  "fleurs-2": "d772c026",
  "fleurs-3": "dc5f246c",
  "herbe-0": "8b5f84ec",
  "herbe-1": "43e6cc7e",
  "herbe-2": "d9848644",
  "herbe-3": "5e7d52e8",
  "mer-motif": "4b052fd0",
  "neige-0": "4f8bc6a3",
  "neige-1": "c7c9dfa3",
  "neige-2": "60f89ff7",
  "neige-3": "3de9fc36",
  "pied-d": "0da23ebc",
  "pied-g": "24f640dc",
  "pied-neige-d": "cafa92c1",
  "pied-neige-g": "d97a2c18",
  "pied-sable-d": "d696cbc8",
  "pied-sable-g": "834d2cbe",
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
  "sable-0": "c6699566",
  "sable-1": "a79ccd0a",
  "sable-2": "30274247",
  "sable-3": "efa30b30"
}
/** Cadrage des couches de lumière (unités de la carte SVG, origine = centre de l'emprise) */
export const NUIT_LUM: Record<string, Sprite> = {
  "arbre-cabane-d": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "962a54a9"
  },
  "arbre-cabane-d2": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "76dee5df"
  },
  "arbre-cabane-g": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "0a7de497"
  },
  "arbre-cabane-g2": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "b20c32a2"
  },
  "arbre-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "de7546df"
  },
  "arbre-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "fae3b866"
  },
  "arbre-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "09c6a671"
  },
  "arbre-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "2b22ea41"
  },
  "arbre-givre-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "5f256385"
  },
  "arbre-givre-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "314995c6"
  },
  "arbre-givre-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "2616c3fc"
  },
  "arbre-givre-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "1bea2d68"
  },
  "arche-d": {
    "w": 191.65,
    "h": 123.42,
    "ox": 95.82,
    "oy": 73.79,
    "v": "9398e11c"
  },
  "arche-d2": {
    "w": 191.65,
    "h": 123.42,
    "ox": 95.82,
    "oy": 73.79,
    "v": "8f3402ba"
  },
  "arche-g": {
    "w": 191.65,
    "h": 123.42,
    "ox": 95.82,
    "oy": 73.79,
    "v": "a9093743"
  },
  "arche-g2": {
    "w": 191.65,
    "h": 123.42,
    "ox": 95.82,
    "oy": 73.79,
    "v": "c8522003"
  },
  "bloc-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "026c582c"
  },
  "bloc-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "ca08f1cd"
  },
  "bloc-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "355b571b"
  },
  "bloc-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "da69a5a7"
  },
  "bonhomme-neige-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "b9ef7ae5"
  },
  "bonhomme-neige-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "36adf3e1"
  },
  "bonhomme-neige-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "6a513462"
  },
  "bonhomme-neige-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "3fa07a2b"
  },
  "boulangerie-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "a3ec1471"
  },
  "boulangerie-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "df3ee9e1"
  },
  "boulangerie-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "8a6fa9d5"
  },
  "boulangerie-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "559854f5"
  },
  "cactus-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "2314b0d2"
  },
  "cactus-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "405f247b"
  },
  "cactus-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "3758fd8e"
  },
  "cactus-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "fce3435f"
  },
  "cafe-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "ecb64f80"
  },
  "cafe-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "a8e89405"
  },
  "cafe-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "f1612a22"
  },
  "cafe-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "c74a1045"
  },
  "caravane-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "fba792a3"
  },
  "caravane-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "826b2481"
  },
  "caravane-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "a332f11c"
  },
  "caravane-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "b8e02ece"
  },
  "cascade-glace-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "7ac73a57"
  },
  "cascade-glace-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "34b73707"
  },
  "cascade-glace-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "88ee0948"
  },
  "cascade-glace-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "b268d2aa"
  },
  "cerisier-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "81e03ec6"
  },
  "cerisier-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "82d6357d"
  },
  "cerisier-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "ef68f8ac"
  },
  "cerisier-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "a1dca189"
  },
  "chalet-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "da64331b"
  },
  "chalet-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "f437f6e7"
  },
  "chalet-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "d14b5bbd"
  },
  "chalet-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "6da8ed0d"
  },
  "chateau-d": {
    "w": 228.35,
    "h": 149.66,
    "ox": 114.2,
    "oy": 90.86,
    "v": "5951cb03"
  },
  "chateau-d2": {
    "w": 228.35,
    "h": 149.66,
    "ox": 114.2,
    "oy": 90.86,
    "v": "2f85f36c"
  },
  "chateau-g": {
    "w": 228.35,
    "h": 149.66,
    "ox": 114.2,
    "oy": 90.86,
    "v": "11656518"
  },
  "chateau-g2": {
    "w": 228.35,
    "h": 149.66,
    "ox": 114.2,
    "oy": 90.86,
    "v": "8e75791e"
  },
  "colisee-d": {
    "w": 266.77,
    "h": 162.66,
    "ox": 133.41,
    "oy": 94.31,
    "v": "7418bad4"
  },
  "colisee-d2": {
    "w": 266.77,
    "h": 162.66,
    "ox": 133.41,
    "oy": 94.31,
    "v": "79b56a4d"
  },
  "colisee-g": {
    "w": 266.77,
    "h": 162.66,
    "ox": 133.41,
    "oy": 94.31,
    "v": "4088ab65"
  },
  "colisee-g2": {
    "w": 266.77,
    "h": 162.66,
    "ox": 133.41,
    "oy": 94.31,
    "v": "507e2920"
  },
  "coquelicots-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "4910f463"
  },
  "coquelicots-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "81aa0ab0"
  },
  "coquelicots-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "e824cf79"
  },
  "coquelicots-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "fab37f0b"
  },
  "cytise-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "608a6a34"
  },
  "cytise-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "9e3ebe66"
  },
  "cytise-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "37964951"
  },
  "cytise-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "47d997c1"
  },
  "erable-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "78d9c472"
  },
  "erable-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "3fee319b"
  },
  "erable-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "a00f8c9d"
  },
  "erable-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "23418092"
  },
  "falaise-d": {
    "w": 191.65,
    "h": 126.42,
    "ox": 95.82,
    "oy": 76.76,
    "v": "a0fe328c"
  },
  "falaise-d2": {
    "w": 191.65,
    "h": 126.42,
    "ox": 95.82,
    "oy": 76.76,
    "v": "100c3295"
  },
  "falaise-g": {
    "w": 191.65,
    "h": 126.42,
    "ox": 95.82,
    "oy": 76.76,
    "v": "15833a27"
  },
  "falaise-g2": {
    "w": 191.65,
    "h": 126.42,
    "ox": 95.82,
    "oy": 76.76,
    "v": "5f600a3c"
  },
  "fontaine-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "77919f9d"
  },
  "fontaine-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "8032e9de"
  },
  "fontaine-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "b8835cff"
  },
  "fontaine-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "17ef2ab8"
  },
  "fusee-d": {
    "w": 191.65,
    "h": 139.79,
    "ox": 95.82,
    "oy": 90.12,
    "v": "ff06409c"
  },
  "fusee-d2": {
    "w": 191.65,
    "h": 139.79,
    "ox": 95.82,
    "oy": 90.12,
    "v": "6e56d034"
  },
  "fusee-g": {
    "w": 191.65,
    "h": 139.79,
    "ox": 95.82,
    "oy": 90.12,
    "v": "8eebbd76"
  },
  "fusee-g2": {
    "w": 191.65,
    "h": 139.79,
    "ox": 95.82,
    "oy": 90.12,
    "v": "eb0e38d9"
  },
  "glycine-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "58f3a448"
  },
  "glycine-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "dfbbeed2"
  },
  "glycine-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "633e60b9"
  },
  "glycine-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "243052c8"
  },
  "grande-paroi-d": {
    "w": 228.35,
    "h": 156.81,
    "ox": 114.2,
    "oy": 98.06,
    "v": "3b90f061"
  },
  "grande-paroi-d2": {
    "w": 228.35,
    "h": 156.81,
    "ox": 114.2,
    "oy": 98.06,
    "v": "2a3065c7"
  },
  "grande-paroi-g": {
    "w": 228.35,
    "h": 156.81,
    "ox": 114.2,
    "oy": 98.06,
    "v": "6d91ae4a"
  },
  "grande-paroi-g2": {
    "w": 228.35,
    "h": 156.81,
    "ox": 114.2,
    "oy": 98.06,
    "v": "5d1cde76"
  },
  "gratte-ciel-d": {
    "w": 191.65,
    "h": 138.25,
    "ox": 95.82,
    "oy": 88.63,
    "v": "f9e68293"
  },
  "gratte-ciel-d2": {
    "w": 191.65,
    "h": 138.25,
    "ox": 95.82,
    "oy": 88.63,
    "v": "7ae467c1"
  },
  "gratte-ciel-g": {
    "w": 191.65,
    "h": 138.25,
    "ox": 95.82,
    "oy": 88.63,
    "v": "eb586d23"
  },
  "gratte-ciel-g2": {
    "w": 191.65,
    "h": 138.25,
    "ox": 95.82,
    "oy": 88.63,
    "v": "42169872"
  },
  "igloo-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "509e8b30"
  },
  "igloo-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "f6925b1b"
  },
  "igloo-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "570463f1"
  },
  "igloo-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "a9106bf0"
  },
  "immeuble-d": {
    "w": 162.82,
    "h": 106.91,
    "ox": 81.41,
    "oy": 64.28,
    "v": "8749076e"
  },
  "immeuble-d2": {
    "w": 162.82,
    "h": 106.91,
    "ox": 81.41,
    "oy": 64.28,
    "v": "a8a54608"
  },
  "immeuble-g": {
    "w": 162.82,
    "h": 106.91,
    "ox": 81.41,
    "oy": 64.28,
    "v": "b8f93564"
  },
  "immeuble-g2": {
    "w": 162.82,
    "h": 106.91,
    "ox": 81.41,
    "oy": 64.28,
    "v": "2ea7a018"
  },
  "jardin-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "82bedf8d"
  },
  "jardin-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "40e4cfce"
  },
  "jardin-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "dcb13874"
  },
  "jardin-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "fa5d9c88"
  },
  "jardin-japonais-d": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "06284a9f"
  },
  "jardin-japonais-d2": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "68e08c5d"
  },
  "jardin-japonais-g": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "17f37b62"
  },
  "jardin-japonais-g2": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "234306c1"
  },
  "kiosque-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "3036fb68"
  },
  "kiosque-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "0f5be9a9"
  },
  "kiosque-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "f822a569"
  },
  "kiosque-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "9f2fc642"
  },
  "lac-d": {
    "w": 191.65,
    "h": 116.05,
    "ox": 95.82,
    "oy": 66.38,
    "v": "883534f3"
  },
  "lac-d2": {
    "w": 191.65,
    "h": 116.05,
    "ox": 95.82,
    "oy": 66.38,
    "v": "cb34a8ba"
  },
  "lac-g": {
    "w": 191.65,
    "h": 116.05,
    "ox": 95.82,
    "oy": 66.38,
    "v": "6f440f55"
  },
  "lac-g2": {
    "w": 191.65,
    "h": 116.05,
    "ox": 95.82,
    "oy": 66.38,
    "v": "d633c7fd"
  },
  "lavande-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "20689105"
  },
  "lavande-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "7a901d78"
  },
  "lavande-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "26f21fcc"
  },
  "lavande-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "bddbd1b1"
  },
  "magasin-sport-d": {
    "w": 191.65,
    "h": 120.51,
    "ox": 95.82,
    "oy": 70.83,
    "v": "25726c61"
  },
  "magasin-sport-d2": {
    "w": 191.65,
    "h": 120.51,
    "ox": 95.82,
    "oy": 70.83,
    "v": "8b6b6445"
  },
  "magasin-sport-g": {
    "w": 191.65,
    "h": 120.51,
    "ox": 95.82,
    "oy": 70.83,
    "v": "7778cc6b"
  },
  "magasin-sport-g2": {
    "w": 191.65,
    "h": 120.51,
    "ox": 95.82,
    "oy": 70.83,
    "v": "41f440d0"
  },
  "magnolia-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "2f215b40"
  },
  "magnolia-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "bb03bcf8"
  },
  "magnolia-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "8a82b8b7"
  },
  "magnolia-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "765b0b86"
  },
  "maison-bleue-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "8ec6c814"
  },
  "maison-bleue-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "98c607fd"
  },
  "maison-bleue-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "28b11f12"
  },
  "maison-bleue-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "a3b53510"
  },
  "maison-jaune-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "31c02a82"
  },
  "maison-jaune-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "388149a5"
  },
  "maison-jaune-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "d5de5e65"
  },
  "maison-jaune-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "c7163d38"
  },
  "maison-rose-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "c9df2268"
  },
  "maison-rose-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "5040b82f"
  },
  "maison-rose-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "a0d2cf22"
  },
  "maison-rose-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "5e858c00"
  },
  "maison-terre-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "2361a3c7"
  },
  "maison-terre-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "1296db9d"
  },
  "maison-terre-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "e13064dc"
  },
  "maison-terre-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "22464997"
  },
  "marche-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "ccf531e0"
  },
  "marche-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "16b4d390"
  },
  "marche-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "4f487052"
  },
  "marche-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "b68ee0cd"
  },
  "marche-noel-d": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "17056b86"
  },
  "marche-noel-d2": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "3067ba9c"
  },
  "marche-noel-g": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "48d833cd"
  },
  "marche-noel-g2": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "e8b00b14"
  },
  "moai-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "bffd34c3"
  },
  "moai-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "b6869b4a"
  },
  "moai-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "c360fe34"
  },
  "moai-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "d849aaf1"
  },
  "montgolfiere-d": {
    "w": 162.82,
    "h": 113.42,
    "ox": 81.41,
    "oy": 70.82,
    "v": "a0140d95"
  },
  "montgolfiere-d2": {
    "w": 162.82,
    "h": 113.42,
    "ox": 81.41,
    "oy": 70.82,
    "v": "c26d6cd3"
  },
  "montgolfiere-g": {
    "w": 162.82,
    "h": 113.42,
    "ox": 81.41,
    "oy": 70.82,
    "v": "1a4de0bf"
  },
  "montgolfiere-g2": {
    "w": 162.82,
    "h": 113.42,
    "ox": 81.41,
    "oy": 70.82,
    "v": "37395983"
  },
  "moulin-d": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "bb2393ee"
  },
  "moulin-d2": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "4336b00d"
  },
  "moulin-g": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "6c27bd16"
  },
  "moulin-g2": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "e6720cae"
  },
  "mur-d": {
    "w": 162.82,
    "h": 106.91,
    "ox": 81.41,
    "oy": 64.28,
    "v": "3ef8af4d"
  },
  "mur-d2": {
    "w": 162.82,
    "h": 106.91,
    "ox": 81.41,
    "oy": 64.28,
    "v": "8ae1c215"
  },
  "mur-g": {
    "w": 162.82,
    "h": 106.91,
    "ox": 81.41,
    "oy": 64.28,
    "v": "e78a0ce1"
  },
  "mur-g2": {
    "w": 162.82,
    "h": 106.91,
    "ox": 81.41,
    "oy": 64.28,
    "v": "a8e5b303"
  },
  "oasis-d": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "e2e6896f"
  },
  "oasis-d2": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "f585eca6"
  },
  "oasis-g": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "92fb5130"
  },
  "oasis-g2": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "b5f197bf"
  },
  "observatoire-d": {
    "w": 191.65,
    "h": 123.42,
    "ox": 95.82,
    "oy": 73.79,
    "v": "4b9f04f2"
  },
  "observatoire-d2": {
    "w": 191.65,
    "h": 123.42,
    "ox": 95.82,
    "oy": 73.79,
    "v": "a7a14a74"
  },
  "observatoire-g": {
    "w": 191.65,
    "h": 123.42,
    "ox": 95.82,
    "oy": 73.79,
    "v": "daedd04d"
  },
  "observatoire-g2": {
    "w": 191.65,
    "h": 123.42,
    "ox": 95.82,
    "oy": 73.79,
    "v": "99a6ced5"
  },
  "palais-glace-d": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "ce5aa13a"
  },
  "palais-glace-d2": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "90d02f3d"
  },
  "palais-glace-g": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "9ced263f"
  },
  "palais-glace-g2": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "37099788"
  },
  "palais-sables-d": {
    "w": 191.65,
    "h": 132.34,
    "ox": 95.82,
    "oy": 82.7,
    "v": "d5ba7390"
  },
  "palais-sables-d2": {
    "w": 191.65,
    "h": 132.34,
    "ox": 95.82,
    "oy": 82.7,
    "v": "5181a080"
  },
  "palais-sables-g": {
    "w": 191.65,
    "h": 132.34,
    "ox": 95.82,
    "oy": 82.7,
    "v": "61f55332"
  },
  "palais-sables-g2": {
    "w": 191.65,
    "h": 132.34,
    "ox": 95.82,
    "oy": 82.7,
    "v": "41cfb114"
  },
  "palmeraie-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "fcc24d9f"
  },
  "palmeraie-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "8f694a81"
  },
  "palmeraie-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "a26dc3b3"
  },
  "palmeraie-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "504e018e"
  },
  "patinoire-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "bb9cebe9"
  },
  "patinoire-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "b079c5ae"
  },
  "patinoire-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "cf290875"
  },
  "patinoire-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "369c59f4"
  },
  "phare-d": {
    "w": 198.65,
    "h": 139.54,
    "ox": 81.4,
    "oy": 86.45,
    "v": "c48bc03c"
  },
  "phare-d2": {
    "w": 198.65,
    "h": 139.54,
    "ox": 117.24,
    "oy": 85.79,
    "v": "c0cbb145"
  },
  "phare-g": {
    "w": 198.65,
    "h": 139.54,
    "ox": 117.24,
    "oy": 86.45,
    "v": "1d395c4e"
  },
  "phare-g2": {
    "w": 198.65,
    "h": 139.54,
    "ox": 81.4,
    "oy": 85.79,
    "v": "c7f5b9e7"
  },
  "piste-luge-d": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "c1e5e0e6"
  },
  "piste-luge-d2": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "736fed8a"
  },
  "piste-luge-g": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "3836c0d7"
  },
  "piste-luge-g2": {
    "w": 191.65,
    "h": 130.88,
    "ox": 95.82,
    "oy": 81.21,
    "v": "68551c47"
  },
  "puits-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "ed0b5775"
  },
  "puits-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "61a8adb7"
  },
  "puits-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "a7439efe"
  },
  "puits-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "45e9642f"
  },
  "pyramide-d": {
    "w": 266.77,
    "h": 174.05,
    "ox": 133.41,
    "oy": 105.66,
    "v": "f028d94a"
  },
  "pyramide-d2": {
    "w": 266.77,
    "h": 174.05,
    "ox": 133.41,
    "oy": 105.66,
    "v": "21e7ba2a"
  },
  "pyramide-g": {
    "w": 266.77,
    "h": 174.05,
    "ox": 133.41,
    "oy": 105.66,
    "v": "ffaa4b8c"
  },
  "pyramide-g2": {
    "w": 266.77,
    "h": 174.05,
    "ox": 133.41,
    "oy": 105.66,
    "v": "225c8441"
  },
  "refuge-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "43762f0a"
  },
  "refuge-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "ec316fa5"
  },
  "refuge-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "c7c26a6b"
  },
  "refuge-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "340e2367"
  },
  "refuge-neige-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "a9a26acd"
  },
  "refuge-neige-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "74948e71"
  },
  "refuge-neige-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "268c57d1"
  },
  "refuge-neige-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "c8b8d6a3"
  },
  "roseraie-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "a2ad415c"
  },
  "roseraie-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "0e6acdeb"
  },
  "roseraie-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "f645d78c"
  },
  "roseraie-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "52e1fd04"
  },
  "salle-bloc-d": {
    "w": 191.65,
    "h": 124.97,
    "ox": 95.82,
    "oy": 75.29,
    "v": "8f7bcad6"
  },
  "salle-bloc-d2": {
    "w": 191.65,
    "h": 124.97,
    "ox": 95.82,
    "oy": 75.29,
    "v": "b41acd5f"
  },
  "salle-bloc-g": {
    "w": 191.65,
    "h": 124.97,
    "ox": 95.82,
    "oy": 75.29,
    "v": "c234f8ea"
  },
  "salle-bloc-g2": {
    "w": 191.65,
    "h": 124.97,
    "ox": 95.82,
    "oy": 75.29,
    "v": "21a38f76"
  },
  "sapin-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "0c74b851"
  },
  "sapin-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "0f1067f6"
  },
  "sapin-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "ab9318d8"
  },
  "sapin-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "8c5bface"
  },
  "sapin-noel-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "ffb0b41a"
  },
  "sapin-noel-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "686461d4"
  },
  "sapin-noel-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "53ec0c37"
  },
  "sapin-noel-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "1a0e03aa"
  },
  "sapins-neige-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "c8f85c8b"
  },
  "sapins-neige-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "5445131f"
  },
  "sapins-neige-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "169a97e8"
  },
  "sapins-neige-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "2f439ba2"
  },
  "saule-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "6788052b"
  },
  "saule-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "444e7576"
  },
  "saule-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "27994847"
  },
  "saule-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "e5278aae"
  },
  "souk-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "2b52b3e9"
  },
  "souk-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "eff80386"
  },
  "souk-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "92436f30"
  },
  "souk-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "5efeda8b"
  },
  "statue-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "872b6a3b"
  },
  "statue-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "5763b027"
  },
  "statue-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "871c1c27"
  },
  "statue-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "654f28d0"
  },
  "temple-d": {
    "w": 228.35,
    "h": 141.01,
    "ox": 114.2,
    "oy": 82.21,
    "v": "70c0df8a"
  },
  "temple-d2": {
    "w": 228.35,
    "h": 141.01,
    "ox": 114.2,
    "oy": 82.21,
    "v": "cdd3014b"
  },
  "temple-g": {
    "w": 228.35,
    "h": 141.01,
    "ox": 114.2,
    "oy": 82.21,
    "v": "18904943"
  },
  "temple-g2": {
    "w": 228.35,
    "h": 141.01,
    "ox": 114.2,
    "oy": 82.21,
    "v": "02c0372d"
  },
  "temple-sables-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "b8eeac4f"
  },
  "temple-sables-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "570ebbf5"
  },
  "temple-sables-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "77a1b865"
  },
  "temple-sables-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "769e8036"
  },
  "tente-berbere-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "16903140"
  },
  "tente-berbere-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "c3e16d74"
  },
  "tente-berbere-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "d5dc5ff6"
  },
  "tente-berbere-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "b613373d"
  },
  "tour-eiffel-d": {
    "w": 228.35,
    "h": 183.52,
    "ox": 114.2,
    "oy": 124.72,
    "v": "d3a0ec0f"
  },
  "tour-eiffel-d2": {
    "w": 228.35,
    "h": 183.52,
    "ox": 114.2,
    "oy": 124.72,
    "v": "f23ba386"
  },
  "tour-eiffel-g": {
    "w": 228.35,
    "h": 183.52,
    "ox": 114.2,
    "oy": 124.72,
    "v": "5c7a05cf"
  },
  "tour-eiffel-g2": {
    "w": 228.35,
    "h": 183.52,
    "ox": 114.2,
    "oy": 124.72,
    "v": "e09bb6bd"
  },
  "tour-horloge-d": {
    "w": 162.82,
    "h": 121.62,
    "ox": 81.41,
    "oy": 78.98,
    "v": "bcf27f56"
  },
  "tour-horloge-d2": {
    "w": 162.82,
    "h": 121.62,
    "ox": 81.41,
    "oy": 78.98,
    "v": "429c863b"
  },
  "tour-horloge-g": {
    "w": 162.82,
    "h": 121.62,
    "ox": 81.41,
    "oy": 78.98,
    "v": "95facbae"
  },
  "tour-horloge-g2": {
    "w": 162.82,
    "h": 121.62,
    "ox": 81.41,
    "oy": 78.98,
    "v": "4b857c1d"
  },
  "tour-verre-d": {
    "w": 228.35,
    "h": 177.03,
    "ox": 114.2,
    "oy": 118.23,
    "v": "134e446c"
  },
  "tour-verre-d2": {
    "w": 228.35,
    "h": 177.03,
    "ox": 114.2,
    "oy": 118.23,
    "v": "c2e0d01b"
  },
  "tour-verre-g": {
    "w": 228.35,
    "h": 177.03,
    "ox": 114.2,
    "oy": 118.23,
    "v": "2685ed2d"
  },
  "tour-verre-g2": {
    "w": 228.35,
    "h": 177.03,
    "ox": 114.2,
    "oy": 118.23,
    "v": "b2d1ccfd"
  },
  "tours-gres-d": {
    "w": 162.82,
    "h": 108.52,
    "ox": 81.41,
    "oy": 65.92,
    "v": "86e4c5a8"
  },
  "tours-gres-d2": {
    "w": 162.82,
    "h": 108.52,
    "ox": 81.41,
    "oy": 65.92,
    "v": "0284a560"
  },
  "tours-gres-g": {
    "w": 162.82,
    "h": 108.52,
    "ox": 81.41,
    "oy": 65.92,
    "v": "7f2a85ba"
  },
  "tours-gres-g2": {
    "w": 162.82,
    "h": 108.52,
    "ox": 81.41,
    "oy": 65.92,
    "v": "e3c7879a"
  },
  "traineau-d": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "22640e5f"
  },
  "traineau-d2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "904a2170"
  },
  "traineau-g": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "4b1ae49e"
  },
  "traineau-g2": {
    "w": 162.82,
    "h": 105.22,
    "ox": 81.41,
    "oy": 62.63,
    "v": "6a6fec6c"
  },
  "villa-d": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "c84181f2"
  },
  "villa-d2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "8c0c2ac6"
  },
  "villa-g": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "bc2fb24d"
  },
  "villa-g2": {
    "w": 162.82,
    "h": 103.61,
    "ox": 81.41,
    "oy": 61.02,
    "v": "e39876e3"
  }
}
/** Raccords de chemin de nuit (clé « id-sens-numéro ») : version de l'image */
export const NUIT_RACCORDS: Record<string, string> = {
  "arbre-cabane-d-0": "56630ab6",
  "arbre-cabane-d2-0": "84be6ac9",
  "arbre-cabane-g-0": "0c0f7073",
  "arbre-cabane-g2-0": "16971b80",
  "arbre-d-0": "6a393949",
  "arbre-d2-0": "fa4b849e",
  "arbre-g-0": "c66eb9a5",
  "arbre-g2-0": "3e8bbd0c",
  "arbre-givre-d-0": "2dbbcbaf",
  "arbre-givre-d2-0": "41dcf86f",
  "arbre-givre-g-0": "7c961574",
  "arbre-givre-g2-0": "8293efce",
  "arche-d-0": "0256dbbd",
  "arche-d2-0": "821bf118",
  "arche-g-0": "7df8bdbe",
  "arche-g2-0": "db59618a",
  "bonhomme-neige-d-0": "3c5cbcc1",
  "bonhomme-neige-d2-0": "264d3532",
  "bonhomme-neige-g-0": "41576ac5",
  "bonhomme-neige-g2-0": "df2c637a",
  "boulangerie-d-0": "98fdf5c5",
  "boulangerie-d2-0": "9381b1a0",
  "boulangerie-g-0": "e58c280c",
  "boulangerie-g2-0": "4df9fa9b",
  "cactus-d-0": "df10098c",
  "cactus-d2-0": "d6399146",
  "cactus-g-0": "7f5635c4",
  "cactus-g2-0": "a5bdbc13",
  "cafe-d-0": "c56fb10a",
  "cafe-d2-0": "c9b14d36",
  "cafe-g-0": "0d65b564",
  "cafe-g2-0": "e3b64b80",
  "caravane-d-0": "b43d857e",
  "caravane-d2-0": "fb415447",
  "caravane-g-0": "3af48887",
  "caravane-g2-0": "f9f91dd0",
  "cascade-glace-d-0": "049d0ed2",
  "cascade-glace-d2-0": "5bc7aa13",
  "cascade-glace-g-0": "37465e0f",
  "cascade-glace-g2-0": "c2aecf11",
  "cerisier-d-0": "1d41f0bf",
  "cerisier-d2-0": "4688d383",
  "cerisier-g-0": "ab2badf9",
  "cerisier-g2-0": "e6d0ef5c",
  "chalet-d-0": "c64dd9c0",
  "chalet-d2-0": "21a926a0",
  "chalet-g-0": "f561a6c9",
  "chalet-g2-0": "e99e58a9",
  "chateau-d-0": "d5a9da7f",
  "chateau-d2-0": "5c3af3b8",
  "chateau-g-0": "c018e0d0",
  "chateau-g2-0": "d9690509",
  "colisee-d-0": "97968bb0",
  "colisee-d2-0": "06693611",
  "colisee-g-0": "886ae907",
  "colisee-g2-0": "99651cf6",
  "coquelicots-d-0": "ae391c25",
  "coquelicots-d-1": "fedf3447",
  "coquelicots-d2-0": "aae934cb",
  "coquelicots-d2-1": "25657c17",
  "coquelicots-g-0": "943be87c",
  "coquelicots-g-1": "2306af56",
  "coquelicots-g2-0": "f9e0c6bc",
  "coquelicots-g2-1": "313a39a1",
  "cytise-d-0": "177a67c3",
  "cytise-d2-0": "c320e76b",
  "cytise-g-0": "3be149e0",
  "cytise-g2-0": "96e064f0",
  "falaise-d-0": "c3397678",
  "falaise-d2-0": "8dcbe29d",
  "falaise-g-0": "1953f94b",
  "falaise-g2-0": "765cc1fc",
  "fontaine-d-0": "c7e929b8",
  "fontaine-d-1": "5dea98c7",
  "fontaine-d-2": "6476f27d",
  "fontaine-d-3": "0b54eef3",
  "fontaine-d2-0": "0c9c833c",
  "fontaine-d2-1": "789f16fb",
  "fontaine-d2-2": "d77e8269",
  "fontaine-d2-3": "10685b2b",
  "fontaine-g-0": "4c512e1c",
  "fontaine-g-1": "e66df84e",
  "fontaine-g-2": "9d19c202",
  "fontaine-g-3": "8118417d",
  "fontaine-g2-0": "742caede",
  "fontaine-g2-1": "e2780c9c",
  "fontaine-g2-2": "72a0ab41",
  "fontaine-g2-3": "8e4b685e",
  "fusee-d-0": "e9ae7148",
  "fusee-d2-0": "08c513a4",
  "fusee-g-0": "c2b80c4e",
  "fusee-g2-0": "9242f67c",
  "glycine-d-0": "c5bebe0a",
  "glycine-d2-0": "69d78a79",
  "glycine-g-0": "57083c1e",
  "glycine-g2-0": "b22a001e",
  "grande-paroi-d-0": "61697991",
  "grande-paroi-d2-0": "f0670329",
  "grande-paroi-g-0": "2dca0914",
  "grande-paroi-g2-0": "c6190cb6",
  "gratte-ciel-d-0": "509b9b5c",
  "gratte-ciel-d2-0": "876c0ee8",
  "gratte-ciel-g-0": "1c6c96e3",
  "gratte-ciel-g2-0": "0891612e",
  "igloo-d-0": "5068cc9c",
  "igloo-d2-0": "adf058b3",
  "igloo-g-0": "949d4b78",
  "igloo-g2-0": "1f942fc8",
  "immeuble-d-0": "a6c30f7b",
  "immeuble-d2-0": "f6b4221f",
  "immeuble-g-0": "16c53128",
  "immeuble-g2-0": "a657490d",
  "jardin-d-0": "11108b4d",
  "jardin-d-1": "2cafb408",
  "jardin-d-2": "e6626fa6",
  "jardin-d-3": "ada51b83",
  "jardin-d2-0": "bc1a772c",
  "jardin-d2-1": "4f50b6da",
  "jardin-d2-2": "39e10106",
  "jardin-d2-3": "30a71f6c",
  "jardin-g-0": "ebc3fd63",
  "jardin-g-1": "4c801a48",
  "jardin-g-2": "9a901338",
  "jardin-g-3": "3f07c255",
  "jardin-g2-0": "60cb7dc9",
  "jardin-g2-1": "99564a73",
  "jardin-g2-2": "73d1c1cd",
  "jardin-g2-3": "0adffeeb",
  "jardin-japonais-d-0": "b0f3c3aa",
  "jardin-japonais-d-1": "0ed13849",
  "jardin-japonais-d2-0": "d55b1f2a",
  "jardin-japonais-d2-1": "8783ff61",
  "jardin-japonais-g-0": "7b543704",
  "jardin-japonais-g-1": "3b486789",
  "jardin-japonais-g2-0": "d6c56687",
  "jardin-japonais-g2-1": "830d21f9",
  "kiosque-d-0": "1bc0e065",
  "kiosque-d2-0": "1e8c655e",
  "kiosque-g-0": "6a1dd69e",
  "kiosque-g2-0": "59459113",
  "magasin-sport-d-0": "8658ec40",
  "magasin-sport-d2-0": "685677ae",
  "magasin-sport-g-0": "ccc577f7",
  "magasin-sport-g2-0": "c74ecd9f",
  "magnolia-d-0": "788c559c",
  "magnolia-d2-0": "4b996c84",
  "magnolia-g-0": "afd7f407",
  "magnolia-g2-0": "fceb4f4a",
  "maison-bleue-d-0": "3ae0c759",
  "maison-bleue-d2-0": "18a6eefe",
  "maison-bleue-g-0": "aac61d62",
  "maison-bleue-g2-0": "16036d1c",
  "maison-jaune-d-0": "97e9523c",
  "maison-jaune-d2-0": "45636a6d",
  "maison-jaune-g-0": "38620865",
  "maison-jaune-g2-0": "7f76e024",
  "maison-rose-d-0": "23f74112",
  "maison-rose-d2-0": "a2bd6479",
  "maison-rose-g-0": "43680f95",
  "maison-rose-g2-0": "923f47dc",
  "maison-terre-d-0": "c16d8c89",
  "maison-terre-d2-0": "ecd73d35",
  "maison-terre-g-0": "3d796850",
  "maison-terre-g2-0": "9643c8a0",
  "marche-noel-d-0": "b0914054",
  "marche-noel-d-1": "35db4adc",
  "marche-noel-d2-0": "4fb65397",
  "marche-noel-d2-1": "821de4ff",
  "marche-noel-g-0": "52271f0d",
  "marche-noel-g-1": "b42b0a35",
  "marche-noel-g2-0": "e488e5b7",
  "marche-noel-g2-1": "a59139cf",
  "moai-d-0": "ef389362",
  "moai-d2-0": "9e4263be",
  "moai-g-0": "60e7deee",
  "moai-g2-0": "637aa01f",
  "montgolfiere-d-0": "a439f14b",
  "montgolfiere-d2-0": "7366f28c",
  "montgolfiere-g-0": "f4d88949",
  "montgolfiere-g2-0": "427f4faf",
  "moulin-d-0": "6d90d4b0",
  "moulin-d-1": "749e886a",
  "moulin-d2-0": "db92004b",
  "moulin-d2-1": "8af66712",
  "moulin-g-0": "46b1e206",
  "moulin-g-1": "6afb9346",
  "moulin-g2-0": "1c17531a",
  "moulin-g2-1": "4211fa6c",
  "oasis-d-0": "baab4e7a",
  "oasis-d-1": "49444a54",
  "oasis-d2-0": "9bebdac8",
  "oasis-d2-1": "578ef80c",
  "oasis-g-0": "0ecfee29",
  "oasis-g-1": "5efc5a0b",
  "oasis-g2-0": "db9a64a8",
  "oasis-g2-1": "0c96b084",
  "observatoire-d-0": "c0393b9e",
  "observatoire-d2-0": "2a637940",
  "observatoire-g-0": "1edad045",
  "observatoire-g2-0": "097a6a24",
  "palais-glace-d-0": "43b55016",
  "palais-glace-d-1": "36133067",
  "palais-glace-d2-0": "2489036a",
  "palais-glace-d2-1": "3640ec30",
  "palais-glace-g-0": "ce98a2e5",
  "palais-glace-g-1": "228060c3",
  "palais-glace-g2-0": "4baec313",
  "palais-glace-g2-1": "63d7549a",
  "palais-sables-d-0": "0bd8c121",
  "palais-sables-d-1": "39c7dac7",
  "palais-sables-d2-0": "0428ee7b",
  "palais-sables-d2-1": "1449ae2e",
  "palais-sables-g-0": "827c1523",
  "palais-sables-g-1": "e4a3b6d9",
  "palais-sables-g2-0": "266f633c",
  "palais-sables-g2-1": "ce7246c4",
  "palmeraie-d-0": "c65395b5",
  "palmeraie-d2-0": "c99bbfd9",
  "palmeraie-g-0": "10989332",
  "palmeraie-g2-0": "b4cfcc94",
  "patinoire-d-0": "be91baed",
  "patinoire-d2-0": "506db81c",
  "patinoire-g-0": "b7fb12e6",
  "patinoire-g2-0": "8603169a",
  "phare-d-0": "c9455c2c",
  "phare-d2-0": "e734fba4",
  "phare-g-0": "68db4b23",
  "phare-g2-0": "def196ff",
  "piste-luge-d-0": "2e3d6539",
  "piste-luge-d2-0": "61930a21",
  "piste-luge-g-0": "2425798d",
  "piste-luge-g2-0": "0e291ea7",
  "puits-d-0": "6406d716",
  "puits-d2-0": "db8a9c22",
  "puits-g-0": "5e16c5ae",
  "puits-g2-0": "d042165d",
  "refuge-d-0": "8de0cfe0",
  "refuge-d2-0": "8bd6944e",
  "refuge-g-0": "fc97b07b",
  "refuge-g2-0": "ec12e8e2",
  "refuge-neige-d-0": "29acca50",
  "refuge-neige-d2-0": "4a6c5b0e",
  "refuge-neige-g-0": "0d56a47c",
  "refuge-neige-g2-0": "cc9b6a09",
  "roseraie-d-0": "8e89eb68",
  "roseraie-d-1": "5727c43b",
  "roseraie-d2-0": "b34bd833",
  "roseraie-d2-1": "11a30b9a",
  "roseraie-g-0": "a387fb36",
  "roseraie-g-1": "51fe5f1d",
  "roseraie-g2-0": "e500caaf",
  "roseraie-g2-1": "00d132bb",
  "salle-bloc-d-0": "48944a3d",
  "salle-bloc-d-1": "353750d1",
  "salle-bloc-d2-0": "10307046",
  "salle-bloc-d2-1": "962b1624",
  "salle-bloc-g-0": "e4fe6b91",
  "salle-bloc-g-1": "e41b91b1",
  "salle-bloc-g2-0": "5b6f7a4e",
  "salle-bloc-g2-1": "899ca832",
  "sapin-noel-d-0": "d8f89ffc",
  "sapin-noel-d2-0": "8c2c0b80",
  "sapin-noel-g-0": "65cad1a6",
  "sapin-noel-g2-0": "81705e53",
  "sapins-neige-d-0": "599ea1f1",
  "sapins-neige-d2-0": "7797ad8e",
  "sapins-neige-g-0": "7c8e2c98",
  "sapins-neige-g2-0": "f5fd4966",
  "souk-d-0": "7286d2c3",
  "souk-d2-0": "5f458bdc",
  "souk-g-0": "e035c056",
  "souk-g2-0": "abba3822",
  "statue-d-0": "a6b156be",
  "statue-d2-0": "4d12186d",
  "statue-g-0": "c7ad34cb",
  "statue-g2-0": "468ae548",
  "temple-d-0": "b8879590",
  "temple-d2-0": "38641d75",
  "temple-g-0": "d347be5e",
  "temple-g2-0": "00e27890",
  "temple-sables-d-0": "188cc1f8",
  "temple-sables-d2-0": "fd097d33",
  "temple-sables-g-0": "6b31cbef",
  "temple-sables-g2-0": "14d20867",
  "tente-berbere-d-0": "f53f469a",
  "tente-berbere-d2-0": "83a19663",
  "tente-berbere-g-0": "ead88cdf",
  "tente-berbere-g2-0": "99ddf0ee",
  "tour-eiffel-d-0": "dc3b97dc",
  "tour-eiffel-d-1": "d9107bc1",
  "tour-eiffel-d-2": "d9052ff5",
  "tour-eiffel-d-3": "13948128",
  "tour-eiffel-d2-0": "b6523d99",
  "tour-eiffel-d2-1": "f0b1f5f5",
  "tour-eiffel-d2-2": "1e0ac2a3",
  "tour-eiffel-d2-3": "18e4ad0e",
  "tour-eiffel-g-0": "e3060a40",
  "tour-eiffel-g-1": "cd5888a2",
  "tour-eiffel-g-2": "764106e8",
  "tour-eiffel-g-3": "64cf087d",
  "tour-eiffel-g2-0": "59f7f305",
  "tour-eiffel-g2-1": "fd0887fd",
  "tour-eiffel-g2-2": "bc60504c",
  "tour-eiffel-g2-3": "d9177d12",
  "tour-horloge-d-0": "b81f5600",
  "tour-horloge-d2-0": "52decb9b",
  "tour-horloge-g-0": "6ba5b43c",
  "tour-horloge-g2-0": "b381906f",
  "tour-verre-d-0": "ce107621",
  "tour-verre-d2-0": "b6d939e6",
  "tour-verre-g-0": "59c6bd60",
  "tour-verre-g2-0": "d1443d6b",
  "tours-gres-d-0": "e1e45c85",
  "tours-gres-d2-0": "edf4b534",
  "tours-gres-g-0": "adcff8ea",
  "tours-gres-g2-0": "13aa76dc",
  "traineau-d-0": "1524e84c",
  "traineau-d2-0": "75124165",
  "traineau-g-0": "be0a4fab",
  "traineau-g2-0": "89a0397a",
  "villa-d-0": "f68b3e0d",
  "villa-d2-0": "bff23bea",
  "villa-g-0": "b59643ac",
  "villa-g2-0": "10c5c4f8"
}
