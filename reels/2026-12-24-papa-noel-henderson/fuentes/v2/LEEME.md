# Reel de Navidad, versión 2 (Blender + composición propia)

Scripts con los que se modela y se renderiza la versión 2. Los modelos (.blend), mapas y cuadros no se versionan:
se vuelven a generar corriendo los scripts en este orden. Usan una carpeta de trabajo fija (variable `S` arriba de cada uno).

1. Personajes y trineo: `mhuman`, `pose`, `sim_coat`, `sim_hat`, `santa`, `sleigh`, `sack`, `reno`, `reno_b`, `perro`, `perro_b`.
2. Pueblo: `pueblo` (datos del mapa a geometría) y `pueblo_b` (escena). Galpón: `galpon`.
3. Tomas: `s1`, `s3`, `s4` renderizan cada una en Blender; `c1`, `c3`, `c4` suman nubes (`nubes.c`), cielo, luna, luces y color.

Blender se usa como módulo de Python (`pip install bpy`); el resto, con numpy, scipy, scikit-image, opencv y OpenColorIO.
