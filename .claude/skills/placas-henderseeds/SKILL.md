---
name: placas-henderseeds
description: Diseño de placas, carruseles e historias de Instagram de Henderseeds (HTML que se renderiza a JPG). Usala siempre que haya que crear, rediseñar, criticar o corregir una pieza visual de docs/placas/, elegir su estilo, o revisar si está lista para publicar.
---

# Placas Henderseeds

Quien mira es un productor, con el pulgar, al sol, en un celular. La placa mide 7 cm y tiene un segundo. Trabajá como director de arte de un estudio que ya le rechazaron todo lo que parecía plantilla.

La línea visual (papeles, tintas, letras, logo) está en `brand/linea-dos-tintas.md`. Leela primero. La hoja de estilos es `docs/assets/dos-tintas.css`. Para criterio general de diseño, `frontend-design`; si se contradice con esto, gana esto.

## 1. Antes de dibujar: tres respuestas
1. **¿Qué se lleva el productor?** Una frase. Si hay dos, son dos slides.
2. **¿Qué objeto del campo o del pueblo ya cuenta eso?** Trampa pegajosa, cartel de ruta, boleta, naipe, balanza, recetario. El objeto ordena la placa; no la decora.
3. **¿Cuál es la imagen?** Tiene que explicar algo aunque tapes el texto.

Mirá las últimas placas publicadas en `docs/verano/datos.js`. No repitas objeto ni color de papel de la anterior.

## 2. Reglas de armado
- **Un héroe por placa.** Un número, un dibujo o una frase ocupa por lo menos un tercio. Lo demás, callado. Si el dato es un número, el número es lo más grande.
- **La imagen manda.** En la tapa y en los slides del medio, el dibujo ocupa la mitad o más.
- **Hasta 40 palabras por slide.** Lo que sobra va al texto del posteo. Excepción: listas de humor y formularios (remate, Prode), que declaran su tope con `data-palabras` en el `.slide`.
- **Lo que se compara, se ve comparado.** Si 16 es cuatro veces 4, que se vea cuatro veces más grande. Una escala se dibuja como escala: nadie decodifica «3 (menor es mejor)».
- **Señalá sobre el dibujo.** Una planta grande con tres llamadas gana a tres íconos con texto.
- **Titular de un solo color.** Nada de una palabra pintada distinta.
- **Letra:** nada bajo 34 px; las fuentes citadas, 26 px.
- **Contraste:** 4,5 a 1 para texto, 3 a 1 desde 60 px. Sobre amarillo, celeste, rosa o trigo, el rojo de escribir es `--rojo-tinta`, no `--rojo`.
- **Una sola frase a mano** (Caveat). Dice lo que diría alguien del equipo, no repite el titular.
- **Dibujo con volumen:** luz de un lado, tres tonos por forma, un detalle que solo conoce quien estuvo en un lote.
- **Las fotos reales de la zona le ganan a cualquier dibujo.** Nunca stock ni gente generada.

## 3. Señales de plantilla: si aparece, se rehace
- Tres renglones de ícono + título + texto.
- Dos o tres tarjetas iguales con números que no son iguales.
- Fondo crema con letra serif y acento terracota; fondo navy con brillo naranja.
- Etiqueta chica en mayúsculas arriba del titular; numerador «01 / 05».
- Emoji haciendo de ícono. Degradé de adorno. Sombra gris suave en todo.
- Un slide que es solo texto.

## 4. Carruseles
- **Tapa:** promete algo concreto. Nunca el nombre de la empresa.
- **Medio:** una idea por slide, cada una con su dibujo. El pie dice qué viene (la flecha es para deslizar).
- **Cierre:** qué hacer hoy, y el WhatsApp. Solo ahí.
- Entre 4 y 6 slides.

## 5. Control de calidad (obligatorio, tres vueltas)
```bash
npm run revisar -- <parte del nombre>
npm run placas -- <parte del nombre>
```
1. `revisar` marca letra chica, bajo contraste y exceso de palabras. Corregí todo o justificá por qué queda.
2. Mirá cada imagen **a 375 px de ancho**. En un segundo: ¿qué se ve primero? ¿Es lo que tenía que ser?
3. Tapá el texto: ¿el dibujo cuenta algo? Tapá el dibujo: ¿la frase se entiende sola?
4. Sacá una cosa. Volvé a mirar.
5. Revisá la historia 9:16: que nada quede cortado (`data-historia="abajo"` si el dibujo sangra por abajo).

No des una placa por lista con menos de dos vueltas de este control. En la entrega decí qué cambió en cada una.

## 6. Datos
Todo número lleva fuente o es un ejemplo que dice que es ejemplo. Nunca precios, descuentos ni condiciones. Sanidad de híbridos: solo del marbete, escala 1 (excelente) a 9 (deficiente).

## 7. Aprender
Cuando Henderseeds apruebe o rechace algo, o cuando `metricas.md` muestre qué anduvo, anotalo acá en una línea.

- 22/12/2026: repaso completo. Lo que más mejoró: comparar a escala (monedas 4 contra 16), una planta grande con llamadas en vez de tres íconos, y la escala 1 a 9 dibujada.
- 22/12/2026: aprobada la línea "Dos tintas" (primera tanda, t01 a t08).

## Créditos
Criterios tomados y adaptados (no copiados) de skills públicas: `frontend-design` y `canvas-design` de Anthropic (Apache 2.0), Impeccable de pbakaus (Apache 2.0) y taste-skill de Leonxlnx (MIT).
