#!/bin/bash
# paso A: toma nueva del galpon y video con la plaza anterior. paso B: plaza con el Papa Noel nuevo
S=/tmp/claude-0/s/039252651263/scratchpad; cd $S
comp(){ while kill -0 $R 2>/dev/null; do (cd b3d; ../venv/bin/python montaje1.py $1 0 $2 >> ../logs/comp$1.txt 2>&1); sleep 30; done; (cd b3d; ../venv/bin/python montaje1.py $1 0 $2 >> ../logs/comp$1.txt 2>&1); }
./lote.sh s8 720 1280 8 0 228 12 & R=$!; comp 8 228
(cd b3d; ../venv/bin/python armar5.py $S/final8.mp4; ../venv/bin/python corto5.py $S/corto8.mp4; ../venv/bin/python portada5.py $S/portada8.jpg); touch $S/A.listo
./lote.sh s5r 720 1280 8 0 190 8 & R=$!; comp 5r 190
(cd b3d; S5=s5r ../venv/bin/python armar5.py $S/final9.mp4; S5=s5r ../venv/bin/python corto5.py $S/corto9.mp4); touch $S/B.listo
