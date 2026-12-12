# Propuestas de placas: sistema "Notas de verano" v2

> Iteración del 12/12/2026. **Propuesta: no reemplaza nada.** No toca `docs/placas/`,
> `docs/verano/datos.js` ni el calendario. Tampoco está publicada.
> Para ver una placa, abrí el HTML en el navegador (usa las fuentes y logos de `docs/assets/`)
> o mirá los JPG en `previews/`.

## Resultado
Hubo tres rondas con tres revisores (dirección de arte, estrategia de marketing agro y un
productor de la zona viendo el feed). En la ronda 3 los tres dijeron que las placas están
**listas para publicar**. Ya no quedan errores de pieza: lo que falta son datos que tiene
que confirmar Henderseeds (lista abajo).

| Placa (ronda 3) | Diseño | Marketing | Productor |
|---|---|---|---|
| **E-v6**: bolsita de muestra de suelo | 9 | 9 | 9 |
| **E-calc**: la cuenta de la servilleta | 8,5 | 8,5 | 8 |
| B2-v6: editorial crema, etapas del maíz | 8,5 | 8 | 7 |
| B2-calc: editorial crema, fracción | 8 | 7,5 | 6 |
| D-v6: el mismo sistema en navy | 8,5 | 7 | 8 |
| D-calc: el mismo sistema en navy | 8 | 7 | 7 |

**Recomendación (actualizada el 12/12):** Henderseeds hace muestreo, pero no quiere que las
publicaciones se centren en eso. Por eso **E-v6 (bolsita) no va como pieza principal**.
El par recomendado es **B2-v6 + E-calc**: etapas del maíz más la servilleta.
**D-v6** queda para alternar en navy. E-v6 queda guardada como pieza ocasional.
El CTA de V6 ya no ofrece el servicio: "¿Cómo viene tu tardío? Contanos. Mandanos un DM".

## El sistema (qué cambia respecto de las placas de diciembre)
- **El mismo marco en todas las piezas**, para que la serie se reconozca en la grilla:
  - Masthead en DM Mono: "NOTAS DE VERANO · N.º XX" a la izquierda y la zona a la derecha.
  - Titular en Fraunces 700, con la segunda línea en itálica.
  - Pie fino: logo, "RED.IN · Nidera Semillas" y un CTA de 3 líneas.
- **El objeto sigue variando** (bolsita, servilleta, lámina). Lo que se repite es el marco.
- **Un solo ámbar por pieza.** El subrayado pasó a trazo de birome.
- **Legible en el celular:** el cuerpo pasó de unos 23 a 37 px y no queda texto de menos de 21 px.
- **CTA según `GOAL.md`:** primero la pregunta con motivo, después "Mandanos un DM" y abajo
  WhatsApp, legible pero secundario.
- **Correcciones técnicas:**
  - Fórmula del rinde de indiferencia: costos por ha ÷ (precio − cosecha, flete y
    comercialización). Antes descontaba los gastos dos veces.
  - Claim de V6: "empieza a acelerar su demanda de nitrógeno".
  - Fuente más precisa.
- **Navy (D):** solo para alternar en piezas técnicas o urgentes. Nunca dos D ni dos E seguidas.

## Antes de publicar (datos que confirma Henderseeds)
- Muestreo: confirmado que se hace, pero **no es foco de comunicación** (12/12). No usar CTA de "traenos la muestra".
- `[COMPLETAR: quién contesta «números» y en cuánto tiempo]` → dejar armada una respuesta
  rápida que pida cultivo, hectáreas y zona.
- `[VERIFICAR: cita exacta de INTA Balcarce, nitratos 0–60 cm en V6]`. Si hay un dato de la zona, mejor.
- "El Bajo" en la etiqueta es un lote de ejemplo, no un dato real.
- **Fecha:** el maíz tardío llega a V6 en enero → publicar V6 en **W02**, no el 14/12.
- **Pauta:** en la versión pautada de calc, sacar la URL de la placa. La URL con UTM va en el copy.
- **Decisión pendiente:** el productor pidió WhatsApp primero y grande. `GOAL.md` pide DM primero.
  Se mantuvo DM, pero conviene probar las dos variantes en pauta.

## Archivos
- `r3/`: versión final (HTML). `r1/` y `r2/`: rondas anteriores, para comparar.
- `comun.js`: dibujos compartidos (maíz, íconos DM y WhatsApp).
- `previews/`: JPG 1080×1350 de la ronda 3 y comparativas de cada ronda y de antes contra después.
- Para pasar una placa a `docs/placas/`, hay que meter el CSS y el JS adentro del archivo
  (las placas del repo son archivos únicos) y ajustar las rutas.
