# Auditoría del repo de marketing: ¿nivel profesional?

> Revisión del 12/12/2026: estrategia, calendario, piezas, textos y estructura.
> Es un diagnóstico: no modifica el plan ni publica nada.

## Conclusión
**Sí, está bien encaminado en el fondo y flojo en la ejecución.**

**En el fondo está por encima de una reventa típica:**
- La estrategia es clara: orgánico tranquilo, pago segmentado, herramientas como imán y la conversación privada como objetivo.
- La voz está bien definida.
- Las reglas son sanas: sin precios, con fuentes y sin falsa urgencia.
- Los copys se apoyan en datos citados (por ejemplo, el NS 1113 CL con ensayos CREA).
- La línea de verano "toque humano" va en la misma dirección que Nidera.

**Lo que todavía no es profesional es el sistema:**
- Hay reglas que se contradicen entre archivos.
- Hay dos estéticas sin un marco común.
- No hay medición.
- No hay ni una foto real.
- Lo publicado y lo pendiente no está registrado.

Se arregla en 2 o 3 semanas de orden, sin cambiar la estrategia.

---

## Qué mejorar, en orden de prioridad

### 1. Una sola regla por tema (hoy el repo se contradice)
Quien produce (persona o Claude) recibe instrucciones opuestas según el archivo que lea:

| Tema | Dice A | Dice B |
|---|---|---|
| CTA | `CLAUDE.md`, la skill y la plantilla: "CTA siempre a WhatsApp" | `GOAL.md`: "DM primero, WhatsApp chico" |
| Estética | `identidad.md` y la skill: "fondo navy agro-tech por defecto" | `CLAUDE.md` (dic): "en verano, línea toque humano, no navy" |
| Ejemplos de voz | `tono-voz.md` usa el NS 7626, que no está confirmado en el portafolio, y pide `[COMPLETAR: número]` aunque el número ya se conoce | `productos-26-27.md` |
| Fuente del plan | Precampaña: `posts/*.md` | Verano: `docs/verano/datos.js` (otro formato y otro lugar) |

**Acción:**
- Decidir la regla de CTA (sugerencia: DM primero en Instagram y WhatsApp en Facebook y en pauta, después de probar las dos).
- Escribir un manual de marca v2 que reemplace a `identidad.md` y a la línea de verano, con un marco común y dos registros: campaña comercial y temporada de lote.
- Actualizar la skill y la plantilla para que digan lo mismo.

### 2. Medir (hoy no hay ni un número)
`metricas.md` no tiene datos desde julio. Ni siquiera está el resultado del reel pautado con $15.000/día.
Sin esto no se puede saber qué pilar trae consultas, y todo lo demás es opinión.

**Acción:** 10 minutos todos los viernes. Cargar el alcance, los guardados y **las conversaciones nuevas (DM + WhatsApp)** de cada pieza. Empezar recuperando el costo por mensaje del reel de junio.

### 3. Fotos reales de la zona (hoy hay cero)
`docs/assets/fotos/` está vacía. Todas las piezas son dibujos u objetos ilustrados.
Las marcas agro profesionales se apoyan en fotos propias: lote, equipo, recorrida, cosecha.
La línea de verano ya lo dice ("o foto real de la zona, o dibujo"), pero solo se está haciendo la mitad.

**Acción:**
- Una lista de 30–40 tomas para enero, hechas con el celular: lotes de maíz y girasol en Henderson, Daireaux y Bolívar, el equipo, la camioneta, el mate en el lote, manos y detalles.
- Una persona responsable.
- Pedir permiso si aparece un productor.

Con 2 jornadas de fotos alcanza para todo el verano.

### 4. Un sistema visual aplicado a todas las piezas
Las 14 placas de diciembre tienen buenas ideas de objeto, pero cada una resuelve distinto el logo, el CTA y la jerarquía:
- El texto queda chico en el celular.
- En 10 de las 14 el teléfono es el protagonista del CTA.
- El post-it del parabrisas se sale del lienzo (34 px de alto y 200 px de ancho): hay que corregirlo antes de publicarlo.

**Acción:** adoptar el sistema "Notas de verano" v2 (`propuestas/placas-verano/`), que los tres revisores aprobaron como nivel profesional:
- Masthead con número de serie.
- Titular serif grande.
- Pie fino con RED.IN Nidera.
- Un solo ámbar por pieza.
- Cuerpo de 37 px o más.

Una vez adoptado, rehacer el pie de las placas de diciembre que todavía no salieron.

### 5. Elegir qué se comunica y qué no
Hoy algunas piezas empujan servicios que no son el foco. La lámina V6 cierra con "¿Medimos tu lote?". Ustedes ya aclararon que el muestreo no es su fuerte.

**Acción:** escribir en `contexto/empresa.md` una lista corta con lo que **sí empujamos**:
- posicionamiento de híbridos por ambiente;
- las herramientas (calculadora y finanzas);
- acompañamiento en la campaña (RED.IN);
- la precampaña.

Y lo que **no** empujamos (por ejemplo, el muestreo). Cada CTA tiene que llevar a lo primero.

### 6. Registrar el estado real (qué salió y qué no)
- `GOAL.md` sigue en W28.
- `calendario-comercial.md` sigue en junio.
- De agosto a noviembre no hay nada registrado.
- Ningún post pasó de "borrador" a "publicado", y ninguna pieza de verano está marcada `publicada`.

**Acción:** una sesión para poner todo al día y, de ahí en más, un paso fijo: **al publicar, marcar el estado con la fecha y el link**. Sin esto se repiten temas y no se pueden cruzar las métricas.

### 7. La pauta como proceso, no como excepción
En seis meses hubo un brief y un reel pautado. No hay presupuesto definido ni pruebas.

**Acción:**
- Definir un presupuesto mensual de verano.
- Pautar 2 piezas por mes.
- Probar siempre una sola variable a la vez (por ejemplo, CTA por DM contra WhatsApp).
- Dejar armada una respuesta rápida para cada palabra clave.

### 8. Reels y video
Hay un solo reel en seis meses. Meta empuja ese formato y el productor mira video.

**Acción:** un reel de celular cada 2 semanas (recorrida, cosecha, la calculadora andando). Crudo, con subtítulos y de 30–45 s.

### 9. Limpieza del repo
- Hay 15 `[COMPLETAR]` abiertos en `brand/` y `contexto/`. Los más urgentes:
  - el presupuesto de pauta;
  - el radio de la zona;
  - el link del post de lanzamiento;
  - el NS 7626.
- Los marbetes están duplicados en `contexto/marbetes/` y en `docs/nidera/marbetes/`.
- `README.md` y la skill siguen hablando solo de la precampaña.

---

## Lo que está bien y no hay que tocar
- La estrategia de canales (`estrategia/plan-canales-26-27.md`): frecuencia, embudo y tope de frecuencia.
- La voz: voseo, de productor a productor, sin marketing genérico.
- Las reglas duras: sin precios, con fuente y urgencia solo con un hito real.
- La calidad de los copys con datos citados.
- El radar de marcas y la "Temporada de lote" como posicionamiento post-venta.
- El render automático de placas a JPG.
