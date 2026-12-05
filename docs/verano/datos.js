/* ============================================================================
   Temporada de lote · Verano 26/27 — datos de la página
   Fuente de verdad del plan de diciembre 2026 a mayo 2027.
   - estado: "lista" (placa hecha, copy listo) · "idea" (en el banco, falta producir)
             · "publicada" (cuando salga: cambiar y poner fecha real en `publicado`)
   - placa: nombre base del HTML en docs/placas/ (sin .html). Las imágenes las
     genera GitHub Actions en docs/placas/img/ al publicar.
   - completar: datos que NO se inventan y hay que cargar antes de publicar.
   ========================================================================== */

window.EJES = {
  lote:     { n: 1, nombre: "Diario de lote",        color: "#0D2D5E", desc: "Seguimos lotes reales de la zona, de la emergencia a la cosecha." },
  mirar:    { n: 2, nombre: "Qué mirar esta semana", color: "#2f6b3a", desc: "Alertas útiles: plagas, agua, calor, floración." },
  servicio: { n: 3, nombre: "Servicios en el lote",  color: "#8a4b12", desc: "Recorrida, ambientes, NDVI, drones: lo que vendemos en verano." },
  numeros:  { n: 4, nombre: "Números de cosecha",    color: "#b07a10", desc: "Calculadora y suite financiera aplicadas a lo que pasa ahora." },
  gente:    { n: 5, nombre: "Verano en el campo",    color: "#9c2f2f", desc: "Fiestas, comunidad, humor, la gente de la zona." }
};

window.OBJETOS = {
  libreta:   { nombre: "Libreta de recorrida",  tipo: "Caveat birome + cuadriculado", uso: "Checklists técnicos, qué miramos en el lote.", ejemplo: "2026-12-verano-01-libreta-recorrida" },
  ticket:    { nombre: "Ticket / remito",       tipo: "Courier Prime + anotación a mano", uso: "Números, márgenes, herramientas financieras.", ejemplo: "2026-12-verano-02-ticket-trigo" },
  editorial: { nombre: "Frase editorial",       tipo: "Fraunces grande, firmada", uso: "Postura, arranque de serie, reflexión.", ejemplo: "2026-12-verano-03-frase-se-camina" },
  pizarron:  { nombre: "Pizarrón de la oficina",tipo: "Tiza (Caveat + textura)", uso: "Cierres, avisos, efemérides, humor.", ejemplo: "2026-12-verano-04-pizarron-cierre" },
  album:     { nombre: "Álbum de figuritas",    tipo: "Carrusel coleccionable", uso: "Plagas, malezas, enfermedades: identificar.", ejemplo: "2026-12-verano-05-figuritas-plagas" },
  postit:    { nombre: "Post-it",               tipo: "Fibrón + papel amarillo", uso: "Recordatorios, listas cortas, humor de campo.", ejemplo: "2026-12-verano-06-postit-parabrisas" },
  lamina:    { nombre: "Lámina ilustrada",      tipo: "Ilustración técnica + serif", uso: "Convocatorias, explicar un instrumento o un proceso.", ejemplo: "2026-12-verano-07-pluviometro" },
  croquis:   { nombre: "Croquis en papel madera",tipo: "Lápiz grafito + cinta", uso: "Ambientes, lotes, planificación.", ejemplo: "2026-12-verano-08-croquis-lote" },
  almanaque: { nombre: "Almanaque de pared",    tipo: "El clásico del comercio del pueblo", uso: "Año nuevo, cambio de mes, fechas clave.", ejemplo: "2026-12-verano-09-almanaque-2027" },
  sobre:     { nombre: "Sobre cerrado",         tipo: "Objeto + lacre + sello", uso: "Teasers, anticipos, lanzamientos.", ejemplo: "2026-12-verano-10-sobre-precampana-2728" },
  cuaderno:  { nombre: "Tapa de cuaderno",      tipo: "Etiqueta escolar", uso: "Abrir series, temporadas, capítulos.", ejemplo: "2026-12-verano-11-diario-de-lote-tapa" },
  chapa:     { nombre: "Cartel de chapa",       tipo: "Pintado a mano (Permanent Marker)", uso: "Alertas fuertes, frases cortas de campo.", ejemplo: "2026-12-verano-12-cartel-calor" },
  foto:      { nombre: "Foto real anotada",     tipo: "Foto de celular + birome/fibrón encima", uso: "Diario de lote, recorridas, cosecha. Lo más humano que hay.", ejemplo: null },
  mapa:      { nombre: "Mapa dibujado",         tipo: "Mapa de la zona a mano + datos", uso: "Lluvias del mes, recorridas, zona.", ejemplo: null },
  carton:    { nombre: "Cartón en la puerta",   tipo: "Fibrón sobre cartón, colgado con hilo", uso: "Feriados, horarios, 'volvemos el miércoles'.", ejemplo: null },
  cheque:    { nombre: "Talonario de cheques",  tipo: "Papel de seguridad + guilloché", uso: "Cheques diferidos, tasas, financiación.", ejemplo: null },
  monitor:   { nombre: "Monitor de rinde",      tipo: "Pantalla de cosechadora + anotaciones", uso: "Resultados de cosecha con dato real.", ejemplo: null },
  carta:     { nombre: "Carta manuscrita",      tipo: "Papel carta + firma", uso: "Testimonios reales, agradecimientos.", ejemplo: null },
  revista:   { nombre: "Revista / anuario",     tipo: "Tapa de revista + sumario", uso: "Balance de campaña, resúmenes.", ejemplo: null },
  recorte:   { nombre: "Recorte de diario en el corcho", tipo: "Fraunces de diario + chinches + post-it", uso: "Noticias técnicas del sector con fuente (REM, INTA, Bolsa).", ejemplo: "2026-12-verano-13-recorte-yuyo-colorado" },
  laminaescolar: { nombre: "Lámina escolar", tipo: "Lámina Rivadavia + ilustración didáctica", uso: "Explicar estadios, procesos, conceptos técnicos.", ejemplo: "2026-12-verano-14-lamina-escolar-v6" },
  reel:      { nombre: "Reel de celular",       tipo: "Vertical, sin editar, con subtítulos", uso: "Un día de recorrida, cosecha, la oficina.", ejemplo: null }
};

window.MESES = [
  { id: "dic", temas: ["Maíz tardío: cerró la ventana de siembra; foco en nitrógeno desde V6 y monitoreo temprano","Chicharrita: informes de la Red Nacional de Monitoreo (capturas bajas, seguir monitoreando)","Yuyo colorado: primera resistencia a un preemergente PPO (REM-Aapresid)","El Niño: pico en el verano 2027; oeste bonaerense cerca de lo normal con focos de exceso","Girasol récord: 3 M ha (Bolsa de Cereales)","Cosecha de trigo y variedades nuevas"], nombre: "Diciembre", anio: 2026, momento: "Implantación y primeros estadíos. Cosecha de trigo. Cierre de año.", foco: "Abrir la temporada: pasamos de vender la bolsa a estar en el lote." },
  { id: "ene", temas: ["Floración del girasol: se definen los granos; manchas foliares (Alternaria, Phoma), Verticillium","Golpe de calor en floración del maíz temprano","Monitoreo semanal de plagas desde V3","Nitrógeno tardío si hay humedad"], nombre: "Enero", anio: 2027, momento: "Floración del maíz temprano. Girasol en botón y floración. Calor y plagas.", foco: "Ser útiles: qué mirar, qué hacer. Arranca el Diario de lote." },
  { id: "feb", temas: ["Llenado de grano y estimación de rinde","Chicharrita: el vector crece en verano","Previa de Expoagro: anuncios de lanzamientos"], nombre: "Febrero", anio: 2027, momento: "Llenado de grano. Maíz tardío en floración. Estimación de rinde.", foco: "Números: estimar rinde, financiar, prepararse para cosechar." },
  { id: "mar", temas: ["Expoagro 2027: 9 al 12/3 en San Nicolás","Cosecha de girasol","Lanzamientos de híbridos y campaña de trigo"], nombre: "Marzo", anio: 2027, momento: "Cosecha de girasol. Expoagro.", foco: "Primeros resultados reales de nuestros lotes." },
  { id: "abr", temas: ["Cosecha de maíz","Resultados de ensayos y brechas de manejo","Jornadas de resultados"], nombre: "Abril", anio: 2027, momento: "Cosecha de maíz temprano. Balance.", foco: "Datos propios con fuente: lo que rindió cada ambiente." },
  { id: "may", temas: ["Cierre de cosecha","Lanzamiento de campañas comerciales (Nidera lanzó la 26/27 en junio con RED.IN)"], nombre: "Mayo", anio: 2027, momento: "Cosecha de maíz tardío. Se definen los planes de la 27/28.", foco: "Cerrar el arco y abrir la precampaña 27/28." }
];

const H = "#Henderseeds #Nidera #Henderson #Daireaux #Bolivar";

window.POSTS = [
  /* ─────────────── DICIEMBRE ─────────────── */
  { id: "v01", mes: "dic", semana: "2026-W50", fecha: "lun 07/12", eje: "gente", objeto: "editorial", formato: "Placa",
    titulo: "En diciembre el lote se camina", estado: "lista", placa: "2026-12-verano-03-frase-se-camina",
    copy: `La semilla ya está abajo. Ahora empieza la parte que no se ve en las redes: caminar el lote.

Este verano vamos a contar acá lo que vemos en los campos de Henderson, Daireaux y Bolívar. Cómo nació, qué le falta, qué le sobra. Sin vueltas, de productor a productor.

Si querés que pasemos por tu lote, escribinos: wa.me/5492314530691`,
    hashtags: `${H} #CampañaGruesa`,
    horario: "8–10 h", pauta: "No. Orgánico: abre la temporada.",
    notas: ["Es la pieza que abre la serie 'Notas de verano'. Fijarla en el perfil un par de semanas."] },

  { id: "v02", mes: "dic", semana: "2026-W50", fecha: "mié 09/12", eje: "mirar", objeto: "libreta", formato: "Placa",
    titulo: "Recorrida de diciembre: qué miramos", estado: "lista", placa: "2026-12-verano-01-libreta-recorrida",
    copy: `Recorrida de diciembre 📝

Esto es lo que anotamos en cada lote que caminamos estos días:
✅ Plantas logradas: contá 10 m de surco en 3 lugares distintos.
✅ Emergencia pareja: las plantas que nacen tarde quedan dominadas y rinden menos.
✅ Malezas que se escaparon.
✅ Hojas comidas o plantas cortadas: isoca, gusano cortador.
✅ Humedad en los primeros 20 cm (pala en mano).

Guardalo para tu próxima recorrida. ¿Querés que la hagamos juntos? wa.me/5492314530691`,
    hashtags: `${H} #Maiz #Girasol #Monitoreo`,
    horario: "18–20 h", pauta: "Opcional: $ bajo, objetivo Guardados/Interacción, radio 60 km.",
    notas: ["Formato 'guardable': medir guardados, no likes."] },

  { id: "v03", mes: "dic", semana: "2026-W50", fecha: "vie 11/12", eje: "numeros", objeto: "ticket", formato: "Placa",
    titulo: "Ticket de cosecha: ¿te cerró el trigo?", estado: "lista", placa: "2026-12-verano-02-ticket-trigo",
    copy: `Se termina el trigo. La pregunta no es cuánto rindió: es cuánto te quedó por hectárea después de pagar todo.

Insumos, labores, cosecha, flete, alquiler… Cargalo en la calculadora de márgenes y en 2 minutos tenés el número real. Sirve también para comparar con lo que pensaste en mayo.

👉 margen.henderseeds.com
¿Lo vemos juntos? wa.me/5492314530691`,
    hashtags: `${H} #Trigo #MargenBruto`,
    horario: "12–14 h", pauta: "Sí: Tráfico a margen.henderseeds.com (UTM verano), 5 días, zona oeste.",
    notas: ["Link con UTM: ?utm_source=instagram&utm_medium=post&utm_campaign=verano2627"] },

  { id: "v04", mes: "dic", semana: "2026-W51", fecha: "mar 15/12", eje: "mirar", objeto: "album", formato: "Carrusel 6",
    titulo: "Álbum del verano: 4 plagas para reconocer", estado: "lista", placa: "2026-12-verano-05-figuritas-plagas", slides: 6,
    copy: `Álbum del verano 26/27: las 4 figuritas que no querés encontrar en tu lote 🐛

01 · Gusano cortador: plantas cortadas al ras en la implantación.
02 · Cogollero: hojas raspadas y "aserrín" en el cogollo del maíz.
03 · Isoca de la espiga: punta de la espiga comida desde floración.
04 · Isoca medidora: defoliación en girasol; camina "midiendo".

¿Viste un bicho y no sabés cuál es? Sacale una foto y mandánosla. Te decimos qué es y si vale la pena hacer algo: wa.me/5492314530691`,
    hashtags: `${H} #Maiz #Girasol #Plagas`,
    horario: "18–20 h", pauta: "Sí: Mensajes de WhatsApp, 7 días. Es la pieza con mejor potencial de conversación.",
    notas: ["El CTA genera consultas reales: tener a mano quién responde los WhatsApp con fotos."],
    completar: ["Revisar con el equipo técnico los datos de cada figurita antes de publicar."] },

  { id: "v05", mes: "dic", semana: "2026-W51", fecha: "jue 17/12", eje: "servicio", objeto: "croquis", formato: "Placa",
    titulo: "Un lote, tres lotes (ambientes)", estado: "lista", placa: "2026-12-verano-08-croquis-lote",
    copy: `Un lote. Tres lotes.

La loma se seca primero. El bajo guarda agua (y a veces se pasa). La media loma es el "promedio". Si sembrás todo igual, promediás para abajo.

Por eso hablamos de ambientes: cada parte del lote pide su híbrido y su densidad. Este verano es el mejor momento para verlo, con el cultivo arriba.

¿Lo dibujamos para tu campo? wa.me/5492314530691`,
    hashtags: `${H} #Ambientes #AgriculturaDePrecision`,
    horario: "8–10 h", pauta: "Sí: Mensajes de WhatsApp. Vende el servicio de ambientación.",
    notas: ["Si hay mapas NDVI reales de algún cliente (con permiso), una segunda versión con el mapa real es oro."] },

  { id: "v06", mes: "dic", semana: "2026-W51", fecha: "vie 18/12", eje: "gente", objeto: "postit", formato: "Placa + historia",
    titulo: "Post-it: antes del 31", estado: "lista", placa: "2026-12-verano-06-postit-parabrisas",
    copy: `La lista que todos tenemos pegada en algún lado antes de fin de año 📌

¿Qué le agregarías vos? Te leemos en los comentarios.

(Y si el último ítem sigue sin tachar: wa.me/5492314530691 😉)`,
    hashtags: `${H} #VidaDeCampo`,
    horario: "18–20 h", pauta: "No. Busca comentarios.",
    notas: ["En historia: sticker de pregunta '¿Qué falta en la lista?'."] },

  { id: "v07", mes: "dic", semana: "2026-W52", fecha: "mar 22/12", eje: "gente", objeto: "pizarron", formato: "Placa",
    titulo: "Pizarrón: cierre 2026 y felices fiestas", estado: "lista", placa: "2026-12-verano-04-pizarron-cierre",
    copy: `Así quedó el pizarrón de la oficina este año.

Gracias a cada productor que nos abrió la tranquera, que nos llamó un domingo por una duda y que nos convidó un mate en el lote. 2027 nos encuentra con más ganas de campo que de oficina.

¡Felices fiestas! 🎄
— El equipo de Henderseeds`,
    hashtags: `${H} #FelicesFiestas`,
    horario: "10–12 h", pauta: "No.",
    completar: ["Opcional: sumar al pizarrón un logro real del año (cantidad de lotes recorridos, productores nuevos, etc.)."] },

  { id: "v08", mes: "dic", semana: "2026-W53", fecha: "lun 28/12", eje: "gente", objeto: "lamina", formato: "Placa + historia",
    titulo: "¿Cuánto llovió en tu campo? (convocatoria)", estado: "lista", placa: "2026-12-verano-07-pluviometro",
    copy: `¿Cuánto llovió en tu campo este mes? 🌧️

Arrancamos algo nuevo: mandanos la foto de tu pluviómetro (de frente, que se lean los milímetros) y la localidad. Juntamos los datos de Henderson, Daireaux, Bolívar y alrededores, y todos los meses publicamos el mapa de lluvias de la zona.

Hecho por los productores, para los productores.
📲 wa.me/5492314530691`,
    hashtags: `${H} #Lluvias #Pluviometro`,
    horario: "8–10 h", pauta: "Sí: Mensajes de WhatsApp, 5 días, radio 60 km. Es la base de una serie mensual.",
    notas: ["Armar una planilla simple (fecha, localidad, campo, mm) para registrar lo que llega.", "No publicar el nombre de nadie sin permiso: en el mapa van solo la localidad y los mm."] },

  { id: "v09", mes: "dic", semana: "2026-W53", fecha: "jue 31/12", eje: "gente", objeto: "almanaque", formato: "Placa",
    titulo: "Almanaque 2027: ¡feliz año!", estado: "lista", placa: "2026-12-verano-09-almanaque-2027",
    copy: `Como el almanaque de siempre, ese que estaba colgado en la cocina de la chacra.

Que el 2027 venga con lluvias a tiempo, buenos precios y lotes parejos. Nosotros ya marcamos el 4 de enero: arranca el monitoreo.

¡Feliz año! 🥂
— El equipo de Henderseeds`,
    hashtags: `${H} #FelizAño`,
    horario: "18–20 h del 31 o 10 h del 1/1", pauta: "No." },

  /* ─────────────── ENERO ─────────────── */
  { id: "v10", mes: "ene", semana: "2027-W01", fecha: "lun 04/01", eje: "lote", objeto: "cuaderno", formato: "Placa",
    titulo: "Diario de lote · Ep. 0: arranca la serie", estado: "lista", placa: "2026-12-verano-11-diario-de-lote-tapa",
    copy: `Abrimos un cuaderno nuevo 📓

Este verano vamos a seguir un lote de la zona desde que nace hasta que entra la cosechadora. Cada 10 días: una foto, el estadío, la lluvia acumulada y lo que vimos. Lo bueno y lo que no salió como esperábamos.

Sin filtro. Es campo.

Activá las notificaciones para no perderte los capítulos.`,
    hashtags: `${H} #DiarioDeLote #Maiz #Girasol`,
    horario: "8–10 h", pauta: "Sí: Alcance/Interacción, 5 días. Es la serie estrella: queremos seguidores.",
    completar: ["Elegir 1 o 2 lotes de clientes que acepten aparecer (maíz y/o girasol) y quién saca las fotos.", "Definir punto fijo de foto en cada lote (siempre el mismo encuadre)."] },

  { id: "v11", mes: "ene", semana: "2027-W01", fecha: "jue 07/01", eje: "gente", objeto: "mapa", formato: "Placa",
    titulo: "Mapa de lluvias de diciembre", estado: "idea",
    copy: `Mapa dibujado de la zona con los milímetros de diciembre que mandaron los productores. Agradecer a quienes participaron y pedir los de enero.`,
    completar: ["Datos reales de pluviómetros (convocatoria del 28/12)."] },

  { id: "v12", mes: "ene", semana: "2027-W02", fecha: "mar 12/01", eje: "mirar", objeto: "chapa", formato: "Placa",
    titulo: "Calor en floración: el maíz no se queja, pero sufre", estado: "lista", placa: "2026-12-verano-12-cartel-calor",
    copy: `Con calor en floración el maíz no se queja. Pero sufre 🌡️🌽

Si un golpe de calor cae justo cuando el maíz está floreciendo, cuesta la polinización y se pierden granos. No se ve en el momento: se ve después.

Qué hacer: unas dos semanas después de la floración, abrí algunas espigas en distintas partes del lote y fijate cuántos granos quedaron. Si tenés dudas, te acompañamos: wa.me/5492314530691`,
    hashtags: `${H} #Maiz #GolpeDeCalor`,
    horario: "8–10 h", pauta: "Opcional: si hay pronóstico de ola de calor, pautar 3 días ese momento.",
    notas: ["Ideal publicarla cuando el pronóstico anuncie calor extremo: se vuelve noticia."] },

  { id: "v13", mes: "ene", semana: "2027-W02", fecha: "jue 14/01", eje: "lote", objeto: "foto", formato: "Carrusel 3",
    titulo: "Diario de lote · Ep. 1: cómo nació", estado: "idea",
    copy: `Foto real del lote desde el punto fijo + anotaciones a mano encima (estadío, plantas/ha contadas, mm acumulados, una observación). 2.º slide: detalle de una planta. 3.º slide: la libreta del día.`,
    completar: ["Fotos reales del lote elegido.", "Datos del recuento (plantas/10 m), estadío, lluvia acumulada."] },

  { id: "v14", mes: "ene", semana: "2027-W03", fecha: "mar 19/01", eje: "mirar", objeto: "libreta", formato: "Placa",
    titulo: "Girasol en floración: qué mirar", estado: "idea",
    copy: `Libreta: checklist de floración del girasol (sanidad de capítulo, plagas, estado hídrico, polinizadores). Nota en rojo sobre lo más importante.`,
    completar: ["Validar el checklist con el técnico."] },

  { id: "v15", mes: "ene", semana: "2027-W03", fecha: "vie 22/01", eje: "numeros", objeto: "ticket", formato: "Carrusel 3",
    titulo: "¿Pesos o dólares? Dos tickets, una decisión", estado: "idea",
    copy: `Dos tickets lado a lado: financiarse en pesos vs. en dólares. El resultado queda en "???" y lleva a la herramienta pesos vs. dólares de la suite financiera.`,
    notas: ["No poner tasas ni condiciones reales: solo la pregunta y la herramienta."] },

  { id: "v16", mes: "ene", semana: "2027-W04", fecha: "lun 25/01", eje: "lote", objeto: "foto", formato: "Carrusel 3",
    titulo: "Diario de lote · Ep. 2", estado: "idea",
    copy: `Mismo punto fijo, 10 días después. Comparar con la foto anterior (antes/después).`,
    completar: ["Fotos y datos del lote."] },

  { id: "v17", mes: "ene", semana: "2027-W04", fecha: "jue 28/01", eje: "servicio", objeto: "reel", formato: "Reel 30–45 s",
    titulo: "Un día de recorrida (reel de celular)", estado: "idea",
    copy: `Grabado con el celular, sin edición pesada: la camioneta, la tranquera, la pala, contar plantas, el mate. Subtítulos siempre. Cierra con "¿Pasamos por tu lote?".`,
    completar: ["Grabar clips reales en una recorrida."] },

  /* ─────────────── FEBRERO ─────────────── */
  { id: "v18", mes: "feb", semana: "2027-W05", fecha: "mar 02/02", eje: "gente", objeto: "mapa", formato: "Placa",
    titulo: "Mapa de lluvias de enero", estado: "idea",
    copy: `Segunda entrega del mapa mensual. Comparar con diciembre.`, completar: ["Datos de pluviómetros de enero."] },

  { id: "v19", mes: "feb", semana: "2027-W05", fecha: "jue 04/02", eje: "numeros", objeto: "libreta", formato: "Carrusel 5",
    titulo: "Estimá tu rinde con una libreta y una birome", estado: "idea",
    copy: `Paso a paso escrito a mano: cuántas espigas en 10 m, granos por espiga (hileras × granos por hilera), peso de los granos y la cuenta final. Cerrar con la calculadora de márgenes.`,
    completar: ["Validar la fórmula y el ejemplo numérico con el técnico (que el ejemplo sea ilustrativo, no una promesa de rinde)."] },

  { id: "v20", mes: "feb", semana: "2027-W06", fecha: "vie 05/02", eje: "gente", objeto: "carton", formato: "Placa + historia",
    titulo: "Carnaval: 'Volvemos el miércoles'", estado: "idea",
    copy: `Cartón escrito con fibrón colgado en la puerta de la oficina: "Cerrado por carnaval (8 y 9/2). Volvemos el miércoles. Urgencias: WhatsApp". Humor y servicio a la vez.`,
    completar: ["Confirmar si la oficina cierra y el horario de guardia por WhatsApp."] },

  { id: "v21", mes: "feb", semana: "2027-W06", fecha: "mié 10/02", eje: "lote", objeto: "foto", formato: "Carrusel 3",
    titulo: "Diario de lote · Ep. 3–4 (floración y llenado)", estado: "idea",
    copy: `Capítulos de febrero: floración del maíz y llenado. Foto anotada + conteo de granos.`, completar: ["Fotos y datos del lote."] },

  { id: "v22", mes: "feb", semana: "2027-W07", fecha: "mar 16/02", eje: "numeros", objeto: "cheque", formato: "Placa",
    titulo: "Descontaste un cheque. ¿Sabés cuánto te costó?", estado: "idea",
    copy: `Cheque dibujado con anotaciones a mano: el monto, la fecha, y un "¿qué tasa pagaste?" en rojo. Lleva a la calculadora de cuotas y cheques (TEA real).`,
    notas: ["Sin tasas ni montos reales de operaciones."] },

  { id: "v23", mes: "feb", semana: "2027-W08", fecha: "lun 22/02", eje: "mirar", objeto: "album", formato: "Carrusel 6",
    titulo: "Álbum del verano 2: enfermedades", estado: "idea",
    copy: `Segunda edición del álbum de figuritas, ahora con enfermedades de maíz y girasol (ej.: roya, tizón, mancha blanca, podredumbres de capítulo).`,
    completar: ["Elegir 4 enfermedades relevantes para la zona con el técnico."] },

  /* ─────────────── MARZO ─────────────── */
  { id: "v24", mes: "mar", semana: "2027-W09", fecha: "lun 01/03", eje: "gente", objeto: "sobre", formato: "Placa + historia",
    titulo: "Expoagro 2027 (9 al 12/3): nos vemos ahí", estado: "idea",
    copy: `Credencial de expositor/visitante dibujada, colgada de una cinta, con "¿Vas a Expoagro? Avisanos y nos tomamos un mate en el stand de Nidera".`,
    completar: ["Confirmar si el equipo va a Expoagro (fechas según sitio oficial: 9 al 12/3/2027, San Nicolás)."] },

  { id: "v25", mes: "mar", semana: "2027-W10", fecha: "mar 09/03", eje: "lote", objeto: "monitor", formato: "Carrusel 3",
    titulo: "Cosecha de girasol: lo que marcó el monitor", estado: "idea",
    copy: `Foto real de la pantalla de la cosechadora con anotaciones en birome: rinde del lote seguido, humedad, y qué ambiente rindió más. El Diario de lote llega a su final.`,
    completar: ["Dato real de rinde del lote seguido (con permiso del productor)."] },

  { id: "v26", mes: "mar", semana: "2027-W11", fecha: "jue 18/03", eje: "numeros", objeto: "ticket", formato: "Placa",
    titulo: "Girasol cosechado: ¿vender o guardar?", estado: "idea",
    copy: `Ticket de balanza con el grano entregado y la pregunta "¿vendo ahora o espero?". Lleva a hacer números con la calculadora / charla por WhatsApp.`,
    notas: ["Sin precios: la pieza plantea la decisión, no la resuelve en público."] },

  { id: "v27", mes: "mar", semana: "2027-W12", fecha: "mar 23/03", eje: "mirar", objeto: "postit", formato: "Placa",
    titulo: "Antes de cosechar: la lista", estado: "idea",
    copy: `Post-it en el tablero de la cosechadora: chequeos antes de entrar al lote (pérdidas de cosecha, humedad, regulación).`,
    completar: ["Validar la lista con el técnico."] },

  /* ─────────────── ABRIL ─────────────── */
  { id: "v28", mes: "abr", semana: "2027-W14", fecha: "mar 06/04", eje: "lote", objeto: "monitor", formato: "Carrusel 4",
    titulo: "Maíz temprano: rindes por ambiente", estado: "idea",
    copy: `Resultados reales del maíz seguido: cuánto rindió la loma, la media loma y el bajo. Cierra el círculo del croquis de diciembre.`,
    completar: ["Datos de rinde por ambiente (monitor/mapa de rinde) con permiso del productor."] },

  { id: "v29", mes: "abr", semana: "2027-W15", fecha: "mié 14/04", eje: "gente", objeto: "carta", formato: "Placa",
    titulo: "Carta de un productor", estado: "idea",
    copy: `Una carta o mensaje real de un productor de la zona, escrita a mano (o transcripta con su firma y permiso). Sin adornos.`,
    completar: ["Testimonio real y autorización escrita."] },

  { id: "v30", mes: "abr", semana: "2027-W16", fecha: "mar 20/04", eje: "servicio", objeto: "foto", formato: "Carrusel 3",
    titulo: "Lo que vimos en la recorrida post-cosecha", estado: "idea",
    copy: `Rastrojo, malezas que quedaron, estado del suelo. Foto anotada. Prepara la conversación de la 27/28.`, completar: ["Fotos reales."] },

  { id: "v31", mes: "abr", semana: "2027-W17", fecha: "lun 26/04", eje: "gente", objeto: "mapa", formato: "Carrusel 2",
    titulo: "Las lluvias del verano, en un solo mapa", estado: "idea",
    copy: `Resumen de dic–abr con los datos que mandaron los productores. Agradecimiento a todos los que participaron.`, completar: ["Datos acumulados de pluviómetros."] },

  /* ─────────────── MAYO ─────────────── */
  { id: "v32", mes: "may", semana: "2027-W19", fecha: "lun 10/05", eje: "gente", objeto: "sobre", formato: "Placa + historia",
    titulo: "Sobre cerrado: precampaña 27/28", estado: "lista", placa: "2026-12-verano-10-sobre-precampana-2728",
    copy: `Ya estamos armando la que viene 📨

Todavía no te podemos contar mucho. Solo que la 27/28 la estamos pensando con lo que aprendimos caminando sus lotes este verano.

Muy pronto, novedades.`,
    hashtags: `${H} #Precampaña2728`,
    horario: "18–20 h", pauta: "Opcional: Alcance, 3 días, para calentar la audiencia antes del lanzamiento.",
    notas: ["Publicar recién cuando haya fecha estimada de lanzamiento de la precampaña con Nidera."] },

  { id: "v33", mes: "may", semana: "2027-W20", fecha: "mar 18/05", eje: "lote", objeto: "revista", formato: "Carrusel 6",
    titulo: "Anuario 26/27: lo que aprendimos", estado: "idea",
    copy: `Tapa de revista + sumario: el Diario de lote completo, el mapa de lluvias, los rindes por ambiente y 3 aprendizajes concretos. Es la base de datos propia para la precampaña.`,
    completar: ["Todos los datos reales de la temporada."] },

  { id: "v34", mes: "may", semana: "2027-W21", fecha: "lun 24/05", eje: "gente", objeto: "pizarron", formato: "Placa",
    titulo: "25 de Mayo", estado: "idea",
    copy: `Pizarrón con escarapela dibujada en tiza y una frase sobre el trabajo en el campo. Sin CTA comercial.` },

  { id: "v35", mes: "may", semana: "2027-W22", fecha: "lun 31/05", eje: "numeros", objeto: "editorial", formato: "Carrusel",
    titulo: "Lanzamiento precampaña 27/28", estado: "idea",
    copy: `Abre la venta. Se apoya en los datos propios de la temporada (Diario de lote + rindes por ambiente).`,
    completar: ["Fecha y condiciones generales de Nidera (sin publicar % ni precios)."] },
  /* ─────── Sumados por el radar de marcas (05/12/2026) ─────── */
  { id: "r01", mes: "dic", semana: "2026-W50", fecha: "sáb 12/12", eje: "mirar", objeto: "recorte", formato: "Placa",
    titulo: "Recorte: yuyo colorado resistente (REM)", estado: "lista", placa: "2026-12-verano-13-recorte-yuyo-colorado",
    copy: `Lo leímos y lo pinchamos en el corcho de la oficina 📌

La REM de Aapresid confirmó el primer caso en el país de yuyo colorado resistente a un preemergente del grupo PPO. La maleza ya está en más de 25 millones de hectáreas.

Qué hacer este verano: recorrer los lotes de maíz y girasol, atacar los escapes cuando son chicos y no depender de un solo control. El que se escapa ahora llena el lote de semilla.

¿Tenés escapes? Mandanos una foto: wa.me/5492314530691`,
    hashtags: `${H} #Malezas #YuyoColorado`,
    horario: "8–10 h", pauta: "Opcional: Mensajes de WhatsApp, 3 días.",
    notas: ["Tema que hoy están empujando REM-Aapresid y los medios agro. Fuente citada en la placa."] },

  { id: "r02", mes: "dic", semana: "2026-W51", fecha: "lun 14/12", eje: "mirar", objeto: "laminaescolar", formato: "Placa",
    titulo: "Lámina escolar: V6 y el nitrógeno en el maíz tardío", estado: "lista", placa: "2026-12-verano-14-lamina-escolar-v6",
    copy: `Como en la escuela, pero para el maíz tardío 🌽

Desde V6 (seis hojas desplegadas) el maíz entra en crecimiento activo y acelera su demanda de nitrógeno. Por eso es un buen momento para medir nitratos en el suelo y ajustar la fertilización, ambiente por ambiente (fuente: INTA).

¿Querés que midamos tu lote antes de decidir? wa.me/5492314530691`,
    hashtags: `${H} #MaizTardio #Nitrogeno`,
    horario: "8–10 h", pauta: "Sí: Mensajes de WhatsApp, 5 días. Es el tema técnico del momento.",
    completar: ["Confirmar si ofrecemos el muestreo de nitratos en V6 (o con qué laboratorio)."] },

  { id: "r03", mes: "dic", semana: "2026-W52", fecha: "mié 23/12", eje: "mirar", objeto: "mapa", formato: "Placa",
    titulo: "Chicharrita: qué dice el último monitoreo", estado: "idea",
    copy: `Mapa dibujado de la región Centro-Sur con lo que informa la Red Nacional de Monitoreo (Maizar / Gobierno) para la zona, y el mensaje: aunque las capturas vengan bajas, el maíz tardío se sigue monitoreando. Link al informe oficial.`,
    completar: ["Datos del informe vigente de la Red Nacional de Monitoreo para la zona Centro-Sur."] },

  { id: "r04", mes: "ene", semana: "2027-W01", fecha: "vie 08/01", eje: "gente", objeto: "carta", formato: "Carrusel 3",
    titulo: "Lo que no se ve: un verano con El Niño", estado: "idea",
    copy: `En la línea de las campañas que humanizan al productor: una nota manuscrita del equipo sobre lo que pesa en un verano con El Niño (mirar el cielo, el pronóstico que cambia, la cabeza en el lote). Cierra con "No estás solo en esto: escribinos". Sin dramatizar ni hablar de productos.`,
    notas: ["Inspirado en el enfoque de Syngenta 'Las otras plagas' (tema, no formato ni marca)."] },

  { id: "r05", mes: "ene", semana: "2027-W03", fecha: "lun 18/01", eje: "mirar", objeto: "chapa", formato: "Placa",
    titulo: "Girasol: en floración se definen los granos", estado: "idea",
    copy: `Cartel pintado: "EN FLORACIÓN EL GIRASOL SE JUEGA LOS GRANOS". Bajada: la floración dura 7 a 10 días y ahí se define cuántos granos fija el capítulo. Cuidar la hoja: defoliación y manchas foliares pegan fuerte. Fuente: INTA / boletines técnicos.`,
    completar: ["Validar texto con el técnico."] },

  { id: "r06", mes: "feb", semana: "2027-W08", fecha: "jue 25/02", eje: "servicio", objeto: "carton", formato: "Placa + historia",
    titulo: "Jornada a campo Henderseeds (convocatoria)", estado: "idea",
    copy: `Como hacen las grandes (Campo Líder, jornadas a campo), pero a nuestra escala: una mañana en un lote de la zona para ver el maíz y el girasol antes de cosechar. Convocatoria escrita a mano en cartón, con mate y facturas.`,
    completar: ["Fecha, lote y si se hace con Nidera / RED.IN."] },

  { id: "r07", mes: "abr", semana: "2027-W15", fecha: "vie 16/04", eje: "lote", objeto: "revista", formato: "Carrusel 5",
    titulo: "Nuestras brechas: dónde se pierde rinde en la zona", estado: "idea",
    copy: `A la manera de los programas de "brechas" de las grandes, pero con datos propios: lo que vimos en el Diario de lote y en las recorridas (densidad, malezas, nitrógeno, fecha). Un aprendizaje por slide.`,
    completar: ["Datos reales de la temporada."] }
];
