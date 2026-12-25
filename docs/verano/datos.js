/* ============================================================================
   Temporada de lote · Verano 26/27 — datos de la página
   Fuente de verdad del plan de diciembre 2026 a mayo 2027.
   - estado: "lista" (placa hecha, copy listo) · "idea" (en el banco, falta producir)
             · "publicada" (cuando salga: cambiar y poner fecha real en `publicado`)
   - placa: nombre base del HTML en docs/placas/ (sin .html). Las imágenes las
     genera GitHub Actions en docs/placas/img/ al publicar.
   - completar: datos que NO se inventan y hay que cargar antes de publicar.
   - fecha "comodín": sale solo si se da la condición que dicen sus notas.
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
  /* Línea "Dos tintas": papel de color + tinta navy + una segunda tinta */
  cultivo:   { nombre: "Afiche de cultivo",     tipo: "Dos tintas · planta gigante + Anton", uso: "Momentos clave del cultivo.", ejemplo: "2026-12-verano-15-maiz-30-dias" },
  trampa:    { nombre: "Trampa amarilla",       tipo: "Dos tintas · grilla de la trampa pegajosa", uso: "Informe de chicharrita cada 15 días.", ejemplo: "2026-12-verano-16-chicharrita-96" },
  tarjeta:   { nombre: "Tarjeta ilustrada",     tipo: "Dos tintas · escena de noche", uso: "Navidad, efemérides con escena de campo.", ejemplo: "2026-12-verano-17-navidad-trillando" },
  remate:    { nombre: "Afiche de remate",      tipo: "Dos tintas · imprenta de pueblo (Alfa Slab)", uso: "Humor, listas, convocatorias.", ejemplo: "2026-12-verano-18-remate-inocentes" },
  ruta:      { nombre: "Cartel de ruta",        tipo: "Dos tintas · señal vial (Overpass)", uso: "Fechas y números que cambian: retenciones, plazos.", ejemplo: "2026-12-verano-19-retenciones-enero" },
  prode:     { nombre: "Boleta de Prode",       tipo: "Dos tintas · boleta de juego", uso: "Juegos de pronóstico: lluvia, rinde, fecha de cosecha.", ejemplo: "2027-01-verano-20-prode-lluvia" },
  recetario: { nombre: "Recetario",             tipo: "Dos tintas · receta con birome", uso: "Sanidad: qué buscar y en qué momento.", ejemplo: "2027-01-verano-21-girasol-turno" },
  naipes:    { nombre: "Naipes",                tipo: "Dos tintas · baraja española", uso: "Decisiones comerciales: vender, esperar, financiar.", ejemplo: "2027-01-verano-22-trigo-truco" },
  reel:      { nombre: "Reel de celular",       tipo: "Vertical, sin editar, con subtítulos", uso: "Un día de recorrida, cosecha, la oficina.", ejemplo: null }
};

window.MESES = [
  { id: "dic", temas: ["Maíz tardío: cerró la ventana de siembra; foco en nitrógeno desde V6 y monitoreo temprano","Chicharrita: informe 56, 96% de las localidades del Centro-Sur sin capturas (2 al 15/12)","Período crítico del maíz temprano","Yuyo colorado: primera resistencia a un preemergente PPO (REM-Aapresid)","El Niño: el SMN espera más lluvia que lo normal en el oeste bonaerense (dic–feb)","Retenciones: nueva baja para maíz y girasol desde el 1/1/2027","Girasol récord: 3 M ha (Bolsa de Cereales)","Cosecha de trigo con el precio en mínimos de diez meses: vender o guardar"], nombre: "Diciembre", anio: 2026, momento: "Implantación y primeros estadíos. Cosecha de trigo. Cierre de año.", foco: "Abrir la temporada: pasamos de vender la bolsa a estar en el lote." },
  { id: "ene", temas: ["Girasol en año Niño: cancro del tallo en botón floral, roya negra en floración (INTA)","Golpe de calor en floración del maíz temprano","Monitoreo semanal de plagas desde V3","Nitrógeno tardío si hay humedad"], nombre: "Enero", anio: 2027, momento: "Floración del maíz temprano. Girasol en botón y floración. Calor y plagas.", foco: "Ser útiles: qué mirar, qué hacer. Arranca el Diario de lote." },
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

  { id: "v07", mes: "dic", semana: "2026-W52", fecha: "jue 24/12", eje: "gente", objeto: "pizarron", formato: "Historia",
    titulo: "Pizarrón: cierre 2026 y felices fiestas", estado: "lista", placa: "2026-12-verano-04-pizarron-cierre",
    copy: `Así quedó el pizarrón de la oficina este año.

Gracias a cada productor que nos abrió la tranquera, que nos llamó un domingo por una duda y que nos convidó un mate en el lote. 2027 nos encuentra con más ganas de campo que de oficina.

¡Felices fiestas! 🎄
— El equipo de Henderseeds`,
    hashtags: `${H} #FelicesFiestas`,
    horario: "18 h, solo en historias", pauta: "No.",
    notas: ["El reel de Papá Noel (rl0) sale en el feed el 25/12. Esta va de historia y de estado de WhatsApp."],
    completar: ["Opcional: sumar al pizarrón un logro real del año (cantidad de lotes recorridos, productores nuevos, etc.)."] },

  { id: "v09", mes: "dic", semana: "2026-W53", fecha: "jue 31/12", eje: "gente", objeto: "almanaque", formato: "Placa",
    titulo: "Almanaque 2027: ¡feliz año!", estado: "lista", placa: "2026-12-verano-09-almanaque-2027",
    copy: `Como el almanaque de siempre, ese que estaba colgado en la cocina de la chacra.

Que el 2027 venga con lluvias a tiempo, buenos precios y lotes parejos. Nosotros ya marcamos el 4 de enero: arranca el monitoreo.

¡Feliz año! 🥂
— El equipo de Henderseeds`,
    hashtags: `${H} #FelizAño`,
    horario: "18–20 h del 31 o 10 h del 1/1", pauta: "No." },

  /* ─────── Línea "Dos tintas" · 22/12/2026 → 07/01/2027 (brand/linea-dos-tintas.md) ─────── */
  { id: "t01", mes: "dic", semana: "2026-W52", fecha: "mar 22/12", eje: "mirar", objeto: "cultivo", formato: "Carrusel 4",
    titulo: "El maíz se juega los granos en 30 días", estado: "lista", placa: "2026-12-verano-15-maiz-30-dias", slides: 4,
    copy: `Al maíz temprano le toca rendir justo para las fiestas 🌽

Desde 15 días antes de que salga la barba hasta unos 15 días después, la planta define cuántos granos va a cargar. Lo que le falte en esos 30 días (agua, nitrógeno, hoja sana) después casi no se recupera.

Si esta semana pasás por el lote, mirá esto:
✅ Que la barba salga junto con el polen.
✅ Que la hoja de la espiga y las de arriba estén verdes y sin manchas.
✅ Los bajos. Donde quedó agua, la raíz no respira y no toma nitrógeno. Si amarillea, anotá dónde.

A las dos semanas abrí la chala y contá: hileras × granos por hilera × espigas por m². Guardá ese número, que en febrero te mostramos cómo pasarlo a quintales.

¿Ves algo raro en la espiga? Mandanos la foto: wa.me/5492314530691

Fuente del período crítico: INTA`,
    hashtags: `${H} #Maiz #MaizTemprano`,
    horario: "19–21 h", pauta: "No. Primero medir guardados y compartidos.",
    notas: ["Mandarlo también a los grupos y al estado de WhatsApp: es de los que se reenvían.", "Se continúa el 04/02 con 'Estimá tu rinde' (v19)."] },

  { id: "t02", mes: "dic", semana: "2026-W52", fecha: "mié 23/12", eje: "mirar", objeto: "trampa", formato: "Placa + historia",
    titulo: "Chicharrita: 96 de cada 100 localidades, sin capturas", estado: "lista", placa: "2026-12-verano-16-chicharrita-96",
    copy: `Una buena noticia para brindar tranquilo 🌽

Salió el último informe de la Red Nacional de Monitoreo, con datos del 2 al 15 de diciembre. En el Centro-Sur, que incluye Buenos Aires y La Pampa, el 96% de las localidades no capturó ni una chicharrita.

Tranquilos, pero no dormidos: en verano la población crece, y el maíz tardío está en las primeras hojas, que es cuando más hay que cuidarlo. Mirá el cogollo una vez por semana. Es chiquita, color paja, con dos puntos negros entre los ojos.

¿Encontraste un bicho y no sabés qué es? Mandanos la foto: wa.me/5492314530691

Fuente: Red Nacional de Monitoreo de Dalbulus maidis, informe 56`,
    hashtags: `${H} #Maiz #Chicharrita`,
    horario: "8–10 h", pauta: "No. Es noticia: vale por salir rápido.",
    notas: ["Repetirla cada vez que sale un informe nuevo: se cambia el número y los cuadraditos rojos. Sale cada 15 días aprox."] },

  { id: "rl0", mes: "dic", semana: "2026-W52", fecha: "vie 25/12", eje: "gente", objeto: "reel", formato: "Reel 40 s",
    titulo: "Reel: Papá Noel llega a Henderson", estado: "lista",
    copy: `¿Viste eso en el cielo de Henderson? 🎅

Pasó por arriba de los que están trillando y, despacito, por arriba de tu casa. Bajó en la plaza, pasó por el galpón y siguió viaje.

Mandáselo al que este año no pudo venir. Y contanos: ¿encontraste tu casa?

Feliz Navidad de parte de todo el equipo de Henderseeds.`,
    hashtags: `#Henderseeds #Henderson #HipolitoYrigoyen #FelizNavidad`,
    horario: "10–12 h", pauta: "No.",
    notas: ["Video y portada en reels/2026-12-24-papa-noel-henderson/. Se sube con su propia música."] },

  { id: "t03", mes: "dic", semana: "2026-W52", fecha: "jue 24/12", eje: "gente", objeto: "tarjeta", formato: "Placa + historia",
    titulo: "Feliz Navidad, también a los que están trillando", estado: "lista", placa: "2026-12-verano-17-navidad-trillando",
    copy: `Hay mesas que hoy van a arrancar tarde porque falta terminar un lote 🌾

Al que está arriba de la máquina, al que lleva el gasoil, al que espera con la comida tapada: feliz Navidad.

Y gracias a cada productor de Henderson, Daireaux y Bolívar que este año nos abrió la tranquera.

— El equipo de Henderseeds`,
    hashtags: `${H} #FelizNavidad`,
    horario: "10–12 h", pauta: "No.",
    notas: ["El feed del 24/12 lo ocupa el reel de Papá Noel: esta va en historias.", "Si ese día hay un cliente trillando y se deja sacar una foto, subila en historias después de esta."] },

  { id: "t04", mes: "dic", semana: "2026-W53", fecha: "lun 28/12", eje: "gente", objeto: "remate", formato: "Placa + historia",
    titulo: "Remate de mentiras de campo (Día de los Inocentes)", estado: "lista", placa: "2026-12-verano-18-remate-inocentes",
    copy: `Hoy, 28 de diciembre, salen a remate las mentiras más dichas del campo 🔨

Sin base, al mejor postor y sin devolución.

¿Cuál escuchaste esta semana? ¿Y cuál dijiste vos? El lote 6 lo ponen ustedes: el mejor de los comentarios sale mañana en historias.

Etiquetá al que siempre está a cinco minutos.`,
    hashtags: `${H} #DiaDeLosInocentes #HumorDeCampo`,
    horario: "8–10 h", pauta: "No. Busca comentarios y reenvíos.",
    notas: ["Solo sirve ese día.", "Contestar todos los comentarios la primera hora.", "Al otro día, historia con el lote 6 ganador."] },

  { id: "t05", mes: "dic", semana: "2026-W53", fecha: "mié 30/12", eje: "numeros", objeto: "ruta", formato: "Carrusel 4",
    titulo: "El 1° de enero bajan las retenciones. ¿Cuánto es?", estado: "lista", placa: "2026-12-verano-19-retenciones-enero", slides: 4,
    copy: `El 1° de enero bajan las retenciones del maíz y del girasol. Hicimos la cuenta de cuánto es por hectárea 👇

📉 Maíz: pasa de 8,5% a 8,25% y baja cada tres meses hasta llegar a 7,5% en octubre.
📉 Girasol: pasa de 4,5% a 4,25%, y a 4% desde julio.

Con un maíz de 80 quintales y US$ 200 la tonelada FOB, si la baja llega entera al precio, son unos US$ 4 por hectárea desde enero y US$ 16 desde octubre. Más o menos lo que vale un quintal.

Suma. Y un quintal también se gana o se pierde en el lote.

Cargá tus números: margen.henderseeds.com
¿La hacemos juntos? wa.me/5492314530691

Es una cuenta de ejemplo, no un pronóstico de precio. Fuente: Decreto 423/2026.`,
    hashtags: `${H} #Retenciones #Maiz #Girasol`,
    horario: "12–14 h", pauta: "No hace falta: el tema se mueve solo.",
    notas: ["El cronograma se confirmó cruzando tres medios (DataPortuaria, Infobae, Ruralnet). No se pudo abrir el anexo oficial.", "No opinar de política en los comentarios: responder siempre con la cuenta."],
    completar: ["Antes de publicar, mirar que no haya salido un decreto nuevo en la última semana."] },

  { id: "t06", mes: "ene", semana: "2027-W01", fecha: "lun 04/01", eje: "gente", objeto: "prode", formato: "Placa + historia",
    titulo: "Prode de la lluvia: enero 2027", estado: "lista", placa: "2027-01-verano-20-prode-lluvia",
    copy: `¿Cuánto va a llover en enero en Henderson? Jugá tu boleta 🌧️

Escribila en los comentarios así: 2 – 3 – 137
El primer número es el total del mes, el segundo es la tormenta más grande y el último son los milímetros exactos, para desempatar.

Se juega hasta el viernes 8. El 2 de febrero publicamos el resultado, y el que más se acerque queda como Pronosticador Oficial 2027. No hay premio: hay derecho a cargar a los amigos todo el año.

Pasáselo al que en la familia sabe de lluvias.

¿Anotás los milímetros de tu campo? Mandanos los de enero y armamos el mapa de la zona: wa.me/5492314530691`,
    hashtags: `${H} #Lluvias #ProdeDeLaLluvia`,
    horario: "8–10 h", pauta: "Opcional: Interacción, 3 días, radio 60 km.",
    notas: ["Sin premio a propósito: un sorteo o concurso con premio puede necesitar autorización.", "Hacer una captura de los comentarios el viernes 8 a la noche."],
    completar: ["De quién es el pluviómetro que cuenta como oficial en Henderson, y avisarlo en el primer comentario."] },

  { id: "t07", mes: "ene", semana: "2027-W01", fecha: "mar 05/01", eje: "mirar", objeto: "recetario", formato: "Carrusel 5",
    titulo: "El girasol pidió turno: dos controles en año Niño", estado: "lista", placa: "2027-01-verano-21-girasol-turno", slides: 5,
    copy: `En un año Niño el girasol necesita dos controles 🌻

1️⃣ Con el botón a la vista (R1): buscá una mancha marrón donde la hoja se une al tallo. Es cancro, y termina quebrando la planta.

2️⃣ En floración (R5): da vuelta la hoja. Si tiene puntitos color canela que te manchan el dedo, es roya negra.

Y un dato para la próxima siembra: en la Red Nacional de Girasol, el híbrido explicó el 12% de la variación del rinde y el fungicida, el 4%. La sanidad se empieza a elegir con la bolsa.

¿Viste una mancha? Mandanos la foto y la miramos: wa.me/5492314530691

Fuentes: INTA Marcos Juárez (dic. 2026) y marbetes oficiales Nidera 26/27. Si hay que aplicar, siempre con receta de tu ingeniero agrónomo.`,
    hashtags: `${H} #Girasol #SanidadVegetal`,
    horario: "19–21 h", pauta: "Sí, es la única de la tanda: Mensajes de WhatsApp, 7 días. Brief: meta-ads/briefs/2027-W01-girasol-turno.md",
    notas: ["Tener definido quién contesta las fotos por WhatsApp mientras corre la pauta."],
    completar: ["Que el técnico lea los slides 2, 3 y 5 antes de publicar."] },

  { id: "t08", mes: "ene", semana: "2027-W01", fecha: "jue 07/01", eje: "numeros", objeto: "naipes", formato: "Carrusel 4",
    titulo: "Trigo: ¿quiero o no quiero?", estado: "lista", placa: "2027-01-verano-22-trigo-truco", slides: 4,
    copy: `¿Vender el trigo o esperar? Antes de cantar, hacé esta cuenta 🃏

Lo que vale hoy + la tasa de los meses que vas a esperar + lo que cuesta guardarlo. Ese es el precio que tenés que ver para salir empatado.

Un ejemplo con base 100: 2 por mes durante 4 meses son 8, más 3 de bolsa y movimiento. Para empatar necesitás 111.

¿Creés que llega? Quiero. ¿No te parece? No quiero. Y también se puede partir la mano: vendés lo que hace falta para pagar y guardás el resto con un precio anotado de antemano.

Mandanos tus números y hacemos la cuenta juntos: wa.me/5492314530691`,
    hashtags: `${H} #Trigo #Silobolsa`,
    horario: "12–14 h", pauta: "No. Si anda bien orgánico, pautar en la segunda quincena.",
    notas: ["Los números son de ejemplo, no hay precio ni tasa real publicados.", "En historias: encuesta 'Quiero / No quiero'."] },

  { id: "rl1", mes: "dic", semana: "2026-W53", fecha: "mar 29/12", eje: "lote", objeto: "reel", formato: "Reel 25 s",
    titulo: "Reel: así está el lote hoy", estado: "idea",
    copy: `Guion completo y caption en reels/2026-W53-reel-asi-esta-el-lote.md. Se graba en 10 minutos con el celular, en cualquier maíz de un cliente. Es la pieza que más falta hace: una cara, una voz y un lote de la zona.`,
    completar: ["Quién sale a cámara y en qué lote (con permiso del dueño)."] },

  { id: "rl2", mes: "ene", semana: "2027-W02", fecha: "mié 13/01", eje: "mirar", objeto: "reel", formato: "Reel 30 s",
    titulo: "Reel: abrí la chala y contá", estado: "idea",
    copy: `Guion completo y caption en reels/2027-W02-reel-abri-la-chala.md. Continúa el carrusel del 22/12: a dos semanas de la barba, contar hileras y granos en la mano.`,
    completar: ["Quién sale a cámara y en qué lote (con permiso del dueño)."] },

  /* ─────────────── ENERO ─────────────── */
  { id: "v10", mes: "ene", semana: "2027-W02", fecha: "lun 11/01", eje: "lote", objeto: "cuaderno", formato: "Placa",
    titulo: "Diario de lote · Ep. 0: arranca la serie", estado: "lista", placa: "2026-12-verano-11-diario-de-lote-tapa",
    copy: `Abrimos un cuaderno nuevo 📓

Este verano vamos a seguir un lote de la zona desde que nace hasta que entra la cosechadora. Cada 10 días: una foto, el estadío, la lluvia acumulada y lo que vimos. Lo bueno y lo que no salió como esperábamos.

Sin filtro. Es campo.

Activá las notificaciones para no perderte los capítulos.`,
    hashtags: `${H} #DiarioDeLote #Maiz #Girasol`,
    horario: "8–10 h", pauta: "Sí: Alcance/Interacción, 5 días. Es la serie estrella: queremos seguidores.",
    completar: ["Elegir 1 o 2 lotes de clientes que acepten aparecer (maíz y/o girasol) y quién saca las fotos.", "Definir punto fijo de foto en cada lote (siempre el mismo encuadre)."] },

  { id: "v12", mes: "ene", semana: "2027-W02", fecha: "comodín", eje: "mirar", objeto: "chapa", formato: "Placa",
    titulo: "Calor en floración: el maíz no se queja, pero sufre", estado: "lista", placa: "2026-12-verano-12-cartel-calor",
    copy: `Con calor en floración el maíz no se queja. Pero sufre 🌡️🌽

Si un golpe de calor cae justo cuando el maíz está floreciendo, cuesta la polinización y se pierden granos. No se ve en el momento: se ve después.

Qué hacer: unas dos semanas después de la floración, abrí algunas espigas en distintas partes del lote y fijate cuántos granos quedaron. Si tenés dudas, te acompañamos: wa.me/5492314530691`,
    hashtags: `${H} #Maiz #GolpeDeCalor`,
    horario: "8–10 h", pauta: "Opcional: si hay pronóstico de ola de calor, pautar 3 días ese momento.",
    notas: ["Comodín: publicarla solo si el pronóstico anuncia ola de calor, y ese día corre a lo que estaba previsto. El SMN espera un verano más fresco que lo normal en el oeste bonaerense, así que puede no usarse."] },

  { id: "v13", mes: "ene", semana: "2027-W03", fecha: "jue 21/01", eje: "lote", objeto: "foto", formato: "Carrusel 3",
    titulo: "Diario de lote · Ep. 1: cómo nació", estado: "idea",
    copy: `Foto real del lote desde el punto fijo + anotaciones a mano encima (estadío, plantas/ha contadas, mm acumulados, una observación). 2.º slide: detalle de una planta. 3.º slide: la libreta del día.`,
    completar: ["Fotos reales del lote elegido.", "Datos del recuento (plantas/10 m), estadío, lluvia acumulada."] },

  { id: "v15", mes: "ene", semana: "2027-W03", fecha: "vie 22/01", eje: "numeros", objeto: "ticket", formato: "Carrusel 3",
    titulo: "¿Pesos o dólares? Dos tickets, una decisión", estado: "idea",
    copy: `Dos tickets lado a lado: financiarse en pesos vs. en dólares. El resultado queda en "???" y lleva a la herramienta pesos vs. dólares de la suite financiera.`,
    notas: ["No poner tasas ni condiciones reales: solo la pregunta y la herramienta."] },

  { id: "v16", mes: "feb", semana: "2027-W05", fecha: "lun 01/02", eje: "lote", objeto: "foto", formato: "Carrusel 3",
    titulo: "Diario de lote · Ep. 2", estado: "idea",
    copy: `Mismo punto fijo, 10 días después. Comparar con la foto anterior (antes/después).`,
    completar: ["Fotos y datos del lote."] },

  { id: "v17", mes: "ene", semana: "2027-W04", fecha: "jue 28/01", eje: "servicio", objeto: "reel", formato: "Reel 30–45 s",
    titulo: "Un día de recorrida (reel de celular)", estado: "idea",
    copy: `Grabado con el celular, sin edición pesada: la camioneta, la tranquera, la pala, contar plantas, el mate. Subtítulos siempre. Cierra con "¿Pasamos por tu lote?".`,
    completar: ["Grabar clips reales en una recorrida."] },

  { id: "v08", mes: "ene", semana: "2027-W04", fecha: "vie 29/01", eje: "gente", objeto: "lamina", formato: "Placa + historia",
    titulo: "¿Cuánto llovió en tu campo? (convocatoria)", estado: "lista", placa: "2026-12-verano-07-pluviometro",
    copy: `¿Cuánto llovió en tu campo este mes? 🌧️

Arrancamos algo nuevo: mandanos la foto de tu pluviómetro (de frente, que se lean los milímetros) y la localidad. Juntamos los datos de Henderson, Daireaux, Bolívar y alrededores, y todos los meses publicamos el mapa de lluvias de la zona.

Hecho por los productores, para los productores.
📲 wa.me/5492314530691`,
    hashtags: `${H} #Lluvias #Pluviometro`,
    horario: "8–10 h", pauta: "Sí: Mensajes de WhatsApp, 5 días, radio 60 km. Es la base de una serie mensual.",
    notas: ["Se movió del 28/12: junta los datos de enero para el resultado del Prode y el primer mapa (02/02).", "Armar una planilla simple (fecha, localidad, campo, mm) para registrar lo que llega.", "No publicar el nombre de nadie sin permiso: en el mapa van solo la localidad y los mm."] },

  /* ─────────────── FEBRERO ─────────────── */
  { id: "v18", mes: "feb", semana: "2027-W05", fecha: "mar 02/02", eje: "gente", objeto: "mapa", formato: "Carrusel 2",
    titulo: "Resultado del Prode + mapa de lluvias de enero", estado: "idea",
    copy: `Primero el ganador del Prode (nombre y boleta, con su permiso), después el mapa dibujado de la zona con los milímetros que mandaron los productores.`, completar: ["Milímetros de enero del pluviómetro oficial y los que manden los productores."] },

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

  { id: "r04", mes: "ene", semana: "2027-W02", fecha: "vie 15/01", eje: "gente", objeto: "carta", formato: "Carrusel 3",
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
