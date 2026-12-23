#!/bin/bash
# lote.sh toma W H spp ini fin [paso]: renderiza en tandas cortas (libera memoria) y reintenta lo que falte
cd /tmp/claude-0/s/039252651263/scratchpad; T=$1;W=$2;H=$3;P=$4;A=$5;B=$6;K=${7:-24}
for v in 1 2 3; do
  for ((i=A;i<B;i+=K)); do
    e=$((i+K<B?i+K:B)); f=0; for ((j=i;j<e;j++)); do [ -e fr/$(printf "%s_%04d.exr" $T $j) ] || f=1; done
    [ $f = 1 ] && bl/bin/python b3d/$T.py $W $H $P $i:$e seguir >> logs/$T.txt 2>&1
  done
done
