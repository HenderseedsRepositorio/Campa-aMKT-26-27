# Línea "Dos tintas" — verano 26/27

> Vigente desde el 22/12/2026 para el feed. Convive con `linea-verano-toque-humano.md`:
> aquella aporta los objetos y el tono; esta fija cómo se ven para que se lean en el celular.
> Cómo se diseña y se controla una placa: skill `.claude/skills/placas-henderseeds/`.
> Hoja de estilos: `docs/assets/dos-tintas.css`. Ejemplos: placas `verano-15` a `verano-22`.

## La idea
Impreso de pueblo: afiche de remate, cartel de ruta, boleta de Prode, recetario, naipes.
Papel de color, tinta navy y **una** segunda tinta. Se reconoce a un metro y no se parece
a las fotos de stock ni a las placas de las semilleras.

## Por qué cambiamos
Las 14 placas anteriores tenían mucho texto chico. En el celular la placa mide unos 7 cm:
lo que no se lee ahí no existe.

## Reglas
1. **Un titular de hasta 8 palabras**, en Anton, que ocupe un tercio de la placa.
2. **Nada por debajo de 34 px** (sobre 1080). Única excepción: la fuente citada, 26 px.
3. **Papel de color a sangre.** Amarillo, celeste, rosa, trigo, verde, navy o rojo. Dos piezas seguidas no repiten color.
4. **Una sola frase a mano** (Caveat) por pieza: es la voz del equipo, y dice algo que el titular no dice.
5. **Una ilustración grande**, plana, sin degradés de adorno. Si hay foto real de la zona, la foto gana.
6. **Logo chico abajo a la izquierda:** `logo-hs-tinta.png` sobre papel fuerte, `logo-hs-navy.png` sobre claro, `logo-hs-blanco.png` sobre oscuro.
7. **WhatsApp solo en el último slide** o en el texto. No en todas las placas.

## Colores
| Nombre | Hex | Uso |
|---|---|---|
| Navy | `#0D2D5E` | la tinta de siempre |
| Rojo | `#D2331F` | segunda tinta en dibujos y papeles |
| Rojo tinta | `#B01E0E` | para escribir sobre amarillo, celeste, rosa o trigo (el rojo común no contrasta) |
| Amarillo | `#FFD21F` | papel de alerta y dato |
| Celeste | `#BFE3F5` | papel de cielo, lluvia, ruta |
| Rosa | `#FFA9B8` | papel de afiche, humor |
| Trigo | `#F0BE55` | papel de cosecha y números |
| Verde | `#14603C` | papel de cultivo |

## Cómo hacer una placa nueva
1. Copiar la más parecida de `docs/placas/` y cambiarle el nombre (`AAAA-MM-verano-NN-tema.html`).
2. Cada `<div class="slide">` es una imagen. `--papel` y `--tinta` definen el color.
3. Si la ilustración sangra por abajo, agregar `data-historia="abajo"` para que la historia 9:16 no la corte.
4. Control: `npm run revisar -- NN-tema`. Render: `npm run placas -- NN-tema`. Mirarla al tamaño de un celular antes de darla por buena.
