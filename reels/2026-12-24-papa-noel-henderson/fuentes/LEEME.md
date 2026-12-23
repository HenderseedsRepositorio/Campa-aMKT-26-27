# Cómo se vuelve a generar

```bash
pip install numpy scipy scikit-image pillow shapely rasterio pyarrow requests
npm i --no-save three esbuild
python models.py            # renos, trineo y Papá Noel (data/models.*, no se versiona)
npx esbuild scene.js --bundle --minify --outfile=bundle.js
mkdir -p out && node render.mjs shots 1.2 8 18   # cuadros sueltos en out/
SC=1 MB=6 node render.mjs seq 0 570 1 fin        # los 570 cuadros en fin/
python audio.py             # música (mus_raw.wav)
ffmpeg -framerate 30 -i fin/%04d.jpg -i mus_raw.wav -af loudnorm=I=-14.6:TP=-1.2 -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 256k reel.mp4
```

- `scene.js`: cámara, luces, vuelo y textos (función `text`). `town.py`, `casas.py` y `satelite.py` arman `data/`
  y solo hacen falta si se cambian los datos del mapa (parten de `henderson-osm.json`, commit `e43903b`).
