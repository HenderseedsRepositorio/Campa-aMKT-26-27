#!/bin/bash
# compone cada cuadro apenas sale del render, hasta completar todas las tomas
cd /tmp/claude-0/s/039252651263/scratchpad/b3d
while true; do
  for x in "4 138" "3 192" "5 246" "2 80" "1b 124"; do nice -n 10 ../venv/bin/python montaje1.py ${x% *} 0 ${x#* } >> ../logs/comp.txt 2>&1; done
  [ $(ls ../fin/*[0-9].png 2>/dev/null | wc -l) -ge 780 ] && break; sleep 240
done
