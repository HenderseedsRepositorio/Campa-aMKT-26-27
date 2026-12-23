#!/bin/bash
# ejecuta en orden las lineas de cola.txt; sigue esperando lineas nuevas hasta que exista cola.fin
cd /tmp/claude-0/s/039252651263/scratchpad; i=1
while true; do
  l=$(sed -n "${i}p" cola.txt)
  if [ -n "$l" ]; then echo "$(date -u +%H:%M:%S) $l" >> logs/cola.log; nice -n 10 bash -c "$l"; echo "$(date -u +%H:%M:%S) fin $i" >> logs/cola.log; i=$((i+1)); elif [ -e cola.fin ]; then break; else sleep 5; fi
done
