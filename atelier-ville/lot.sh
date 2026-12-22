#!/bin/bash
# Rend une liste d'éléments en N processus Blender parallèles (tranches entrelacées).
#   bash atelier-ville/lot.sh <script> <sortie> <N> <id…>      (nuit : ATELIER_NUIT=1 ; options Blender : OPTS="--sens g,d")
B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"
S=$1; O=$2; N=$3; shift 3
for ((p = 0; p < N; p++)); do
  L=(); i=0
  for x in "$@"; do ((i++ % N == p)) && L+=("$x"); done
  [ ${#L[@]} -gt 0 ] && "$B" -b -P "atelier-ville/$S.py" -- "$O" "${L[@]}" $OPTS 2>&1 | grep -E "ERREUR|line [0-9]+, in|^\w*Error" &
done
wait
