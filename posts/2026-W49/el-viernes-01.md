# El viernes de Henderseeds Nº 01 — vie 04/12/2026

Pieza fija de cada viernes (`estrategia/plan-dic-feb-2027.md`): **historia de Instagram + Estado de WhatsApp + mensaje a
la lista de difusión**. Objetivo: que la gente pida sumarse a la lista ("Mandá VIERNES por WhatsApp").

- **Archivo:** [`docs/placas/2026-W49-el-viernes-01.html`](../../docs/placas/2026-W49-el-viernes-01.html)
- **Cómo se carga:** al principio del archivo está el bloque `#datos`. Completar `mm`, `maiz_usd` y `dato`.
  Mientras un dato esté en `null`, la pieza muestra **COMPLETAR** en ámbar y **no se publica**.
- **Después de cargarlo:** `npm run videos -- el-viernes-01` → `python3 scripts/sonido-w48.py viernes`
  → MP4 en `docs/placas/video/2026-W49-el-viernes-01.mp4` (y `npm run placas -- el-viernes-01` para la versión fija).
- **En Instagram:** sticker de Enlace sobre el botón verde → `https://wa.me/5492314530691?text=VIERNES`.

## Datos que faltan (mandarlos el jueves a la noche)
- `[COMPLETAR: mm del pluviómetro propio en Henderson, 27/11 al 03/12]`
- `[COMPLETAR: cierre del maíz Rosario, posición abril 2027, USD/t — Matba Rofex del jueves 03/12]`
- `[COMPLETAR: dato del lote — una frase, lo que vieron esta semana en las recorridas]`

## Mensaje para la lista de difusión (copiar y pegar, con los datos)
> 🌾 *El viernes de Henderseeds* · Nº 01 · 04/12
> 🌧️ Llovieron [mm] mm en Henderson esta semana.
> 🌽 Maíz en Rosario, posición abril 2027: USD [valor]/t (Matba Rofex, cierre del jueves).
> 🧭 [dato del lote]
> Si querés que pasemos por tu lote, respondé este mensaje. Si no querés recibirlo más, respondé BAJA.
