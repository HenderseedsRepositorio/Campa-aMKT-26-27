# Reel de Navidad, versión 2 (Blender + composición propia)

Scripts con los que se modela y se renderiza la versión 2. Los modelos (.blend), mapas y cuadros no se versionan:
se vuelven a generar corriendo los scripts en este orden. Usan una carpeta de trabajo fija (variable `S` arriba de cada uno).

1. Personajes y trineo: `mhuman`, `pose`, `sim_coat`, `sim_hat`, `santa`, `sleigh`, `sack`, `reno`, `reno_b`, `perro`, `perro_b`.
2. Pueblo: `pueblo` (datos del mapa a geometría) y `pueblo_b` (escena). Galpón: `galpon`.
3. Renos parados: `reno_st`. Vecinos: `gente`, `gente_b`. Cosechadoras y lote: `cosecha`.
4. Tomas (recorrido y cámara en `geoN`, render en `sN`, cielo, nubes, luces y color en `cN`):
   1b = sobre las nubes · 2 = trilla · 4 = galpón · 3 = pueblo · 5 = aterrizaje en la plaza.
5. `cola.sh` y `lote.sh` renderizan en tandas cortas. `textos` pone los carteles y `audio2` genera la música.

La ubicación del galpón en el mapa es aproximada (`GX,GY` en `geo4`).

Blender se usa como módulo de Python (`pip install bpy`); el resto, con numpy, scipy, scikit-image, opencv y OpenColorIO.
