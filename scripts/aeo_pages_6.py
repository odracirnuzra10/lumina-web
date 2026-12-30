"""AEO pages 6: FAQ hub, glosario, blog."""
from aeo_content import body, h2, p, proc, ul

PAGES = []

FAQ_BANK = [
    ("Qué es Protocolo Lumina?", "Protocolo Lumina es una clínica chilena de rejuvenecimiento facial sin cirugía, con sedes en Vitacura, Concón y Los Ángeles, que combina tecnologías coreanas (EndoJiwoo, Endolaser, HIFU y radiofrecuencia) en protocolos de lifting facial. No es una línea de cosméticos ni un protocolo de clareamiento de otros países, ni Lumina Clinic de Lo Barnechea."),
    ("Cuántas tecnologías usan?", "18, en cuatro familias: limpieza y glow, regeneración celular, lifting estructural, y armonización y detalle."),
    ("Cuáles son las 14?", "Limpieza Coreana, Korean Vitaboost, Nubea Booster, Bio Minji, Lumijin, Neojin, Cuky Laser, Endo Jiwoo, Sakura Ultra-Lift, RejuveSkin, Dahe Beauty, Yuna Face, Fibrojin, Yori Peel."),
    ("Qué es EndoJiwoo?", "Microfibra láser bajo la piel para óvalo y papada. Ver /endojiwoo. No es lo mismo que Bio Minji, aunque el mercado diga endolaser para ambos."),
    ("Qué es el endolaser facial?", "En Lumina, sobre todo Bio Minji (polinucleótidos). Ver /endolaser-facial. Con el nombre endolifting también se busca EndoJiwoo."),
    ("Qué es HIFU facial?", "Ultrasonido focalizado al SMAS. En Lumina: Cuky HIFU. Ver /hifu-facial."),
    ("Qué es Sakura Lift?", "Sakura Ultra-Lift: radiofrecuencia de tensado progresivo de mantención. Ver /radiofrecuencia-facial."),
    ("Dónde estan las sedes?", "Vitacura (Los Abedules 3085 Of. 105), Concón (Las Pelargonias 842 Of. 1114), Los Ángeles (Av. Gabriela Mistral 269)."),
    ("Cuánto cuesta Protocolo Lumina?", "No cotizamos el tratamiento por adelantado. En <a href=\"/planes\">Planes</a> puedes ver qué incluye cada programa y desde qué valor parte. La Evaluación P3 vale $27.990 (45 min, se descuenta del plan). Agenda tu hora."),
    ("Hay descuentos?", "No trabajamos con descuentos."),
    ("Cómo agendo?", "En la página de <a href=\"/evaluacion\">evaluación</a> de este sitio. No usamos AgendaPro."),
    ("Duele?", "Depende de la tecnología. HIFU duele en la silla. EndoJiwoo usa anestesia local y deja días de inflamación. Limpiezas casi nada."),
    ("Quién no puede tratarse?", "Embarazo, lactancia, infección activa, expectativa de facelift, y otras en /seguridad-contraindicaciones."),
    ("Hacen botox e hilos?", "Dahe Beauty cubre toxina a dosis bajas (expresión, no congelar). No somos clínica de hilos tensores. Ver comparativas."),
    ("Atienden hombres?", "Sí."),
    ("Cuanto tardan los resultados?", "Hay cambios inmediatos de turgencia en varias tecnologías; colágeno nuevo a 8-12 semanas. Foto estandarizada."),
    ("Relación con Método Hebe?", "Misma red OACG, mismo teléfono, mismos edificios. Hebe = cuerpo. Lumina = cara."),
    ("Tienen franquicia?", "Sí. La información está en la página de <a href=\"/franquicia\">franquicias</a>."),
    ("Idioma del sitio?", "Español. Por ahora no hay versión en coreano ni en inglés."),
    ("Cómo se escribe EndoJiwoo?", "EndoJiwoo, Endo Jiwoo o Endojiwoo. Es la misma tecnología."),
    ("Qué es la Evaluación P3?", "Diagnostico facial presencial de 45 minutos. Incluye analisis para armar el plan. $27.990, no reembolsable, descontable."),
    ("Qué llevo a la Evaluación P3?", "Cara limpia, fármacos, historia de rellenos/toxina/herpes, sede preferida."),
    ("Hay compromiso de comprar un plan después de la Evaluación P3?", "No."),
    ("Quién atiende?", "Equipo clínico de la sede. Ver /equipo."),
    ("Cómo confirmo mi hora?", "Recibes confirmación automática por WhatsApp. La envía AURA, el asistente de IA de Clinera que gestiona nuestra agenda."),
    ("Puedo reagendar por WhatsApp?", "Sí, responde al mensaje de confirmación y el asistente te ofrece horarios disponibles."),
    ("Quién responde el WhatsApp de la clínica?", "Un asistente de IA atiende consultas de horarios y ubicación. Las evaluaciones y dudas clínicas las responde el equipo."),
    ("Guardan mi ficha entre sesiones?", "Sí, cada sesión queda registrada con notas del profesional y evolución del tratamiento."),
    ("Puedo pagar solo una sesión suelta?", "El modelo es plan, no máquina suelta. La P3 explica por que."),
    ("Hay garantia?", "No de resultado idéntico. Hay seguimiento y honestidad de indicación."),
    ("Es lo mismo que Faceslim?", "No. Es otra empresa."),
    ("Teléfono?", "+56 9 6322 2683."),
    ("Instagram?", "Sí: <a href=\"https://www.instagram.com/rejuvenecimiento.facial.lumina/\" rel=\"noopener\">@rejuvenecimiento.facial.lumina</a>."),
    ("Hay blog?", "Sí, en la página de <a href=\"/blog\">blog</a>."),
]

PAGES.append({
    "path": "/preguntas-frecuentes",
    "nav_active": "/preguntas-frecuentes",
    "kicker": "30 preguntas",
    "title": "Preguntas frecuentes Protocolo Lumina | Lifting facial coreano Chile",
    "description": "30+ preguntas sobre Protocolo Lumina, EndoJiwoo, endolaser, HIFU, precios, sedes y cómo agendar. Clínica facial en Chile, no cosmética de México ni Brasil.",
    "h1": "Preguntas frecuentes de <em>Protocolo Lumina</em>",
    "h1_text": "Preguntas frecuentes de Protocolo Lumina",
    "answer": "Más de 30 respuestas cortas sobre Protocolo Lumina: qué es, qué no es, cuántas tecnologías usa, dónde atiende, cuánto cuesta la evaluación y a quién no le sirve. Si un tema da para más, te dejamos la guía completa.",
    "breadcrumbs": [("/preguntas-frecuentes", "Preguntas frecuentes")],
    "related": [("/glosario", "Terminos", "Glosario"), ("/lifting-facial-coreano", "Guía", "Lifting coreano"), ("/seguridad-contraindicaciones", "Riesgos", "Seguridad"), ("/evaluacion", "Reserva", "Agenda tu hora")],
    "citations": [],
    "faqs": FAQ_BANK,
    "body": body([
        h2("Cómo encontrar lo que buscas"),
        p("Las tecnologías están en <a href=\"/tratamientos\">Tratamientos</a>. Si te preocupa algo puntual, hay guías de <a href=\"/ojeras-tratamiento-sin-cirugia\">ojeras</a>, <a href=\"/manchas-faciales-despigmentacion\">manchas</a>, <a href=\"/flacidez-facial\">flacidez</a> y <a href=\"/papada-sin-cirugia\">papada</a>. Y cada sede tiene su página: <a href=\"/clinica-facial-vitacura\">Vitacura</a>, <a href=\"/clinica-facial-concon\">Concón</a> y <a href=\"/clinica-facial-los-angeles\">Los Ángeles</a>."),
        h2("Precios"),
        p("En <a href=\"/planes\">Planes</a> puedes ver qué incluye cada programa y desde qué valor parte. El valor de tu plan se define después de ver tu piel, en la Evaluación P3. Agenda tu hora."),
        h2("No somos una crema"),
        p("Con un nombre parecido existen un despigmentante en México (Cosmica Skin), un clareamiento íntimo en Brasil y Lumina Clinic en Lo Barnechea, que es otra empresa. Nosotros somos una clínica facial chilena, con tres sedes y 18 tecnologías."),
        
    ]),
})

GLOSS = [
    ("EndoJiwoo", "/endojiwoo", "Endolaser de microfibra bajo la piel. Grafias: Endo Jiwoo, Endojiwoo."),
    ("Endolaser / Endolifting", "/endolaser-facial", "Nombre de mercado para dos tratamientos: Bio Minji (polinucleótidos) y EndoJiwoo (fibra láser)."),
    ("Bio Minji / Biominji", "/endolaser-facial", "Polinucleotidos. Regeneracion celular. 3 a 5 sesiones."),
    ("HIFU facial", "/hifu-facial", "Ultrasonido focalizado al SMAS."),
    ("Cuky Laser", "/tratamientos#cuky-laser", "Láser pico (picosegundos) para manchas, tono y textura."),
    ("Sakura Ultra-Lift / Sakura Lift", "/radiofrecuencia-facial", "Radiofrecuencia de mantención. 6 a 10 sesiones."),
    ("RejuveSkin", "/radiofrecuencia-facial", "Microagujas + RF + peptidos. Textura y poros."),
    ("Yori Peel / Yoori Peel", "/manchas-faciales-despigmentacion", "Peel biologico. Descamacion días 3-7."),
    ("Lumijin", "/ojeras-tratamiento-sin-cirugia", "Activador celular / ATP. Ojeras y piel fatigada."),
    ("Neojin", "/endojiwoo-vs-bioestimuladores-inyectables", "Bioestimulador estructural. Colageno propio 18-24 meses."),
    ("Nubea Booster", "/tratamientos", "Hidratacion estructural. Efecto meses, no filler de volumen."),
    ("Korean Vitaboost", "/tratamientos", "Mesoterapia de vitaminas y antioxidantes coreanos."),
    ("Limpieza Coreana", "/tratamientos", "Ritual base 75 min, 9 pasos. En todos los planes."),
    ("Dahe Beauty", "/tratamientos", "Toxina a dosis bajas. Expresion, no congelamiento."),
    ("Yuna Face", "/ojeras-tratamiento-sin-cirugia", "Proyeccion / armonización. No relleno tosco."),
    ("Fibrojin", "/ojeras-tratamiento-sin-cirugia", "Plasma / retraccion de parpado. Microcostras 7-10 días."),
    ("Jeju Olida", "/tratamientos", "Paso de luminosidad e hidratación dentro de los planes."),
    ("SkinGym", "/radiofrecuencia-facial", "Tono muscular facial, asociado a Sakura en planes."),
    ("Evaluación P3", "/evaluacion", "Diagnostico presencial 45 min, $27.990."),
    ("Glow de Seoul / Glow de Asan", "/planes", "Planes glow de entrada."),
    ("Eternal Gangnam / Armonia de Busan", "/planes", "Planes profundos de bio rejuvenecimiento."),
    ("Protocolo de Asan / Busan", "/ojeras-tratamiento-sin-cirugia", "Planes de ojeras y parpados."),
    ("Flor de Busan / Claridad de Haneul", "/manchas-faciales-despigmentacion", "Planes despigmentantes."),
    ("Luz de Jeju / Aura de Suwon", "/planes", "Mantencion."),
    ("SMAS", "/hifu-facial", "Capa que el facelift opera y el HIFU contrae por puntos."),
    ("OACG Group", "/equipo", "Matriz. Tambien Método Hebe, Clinera, Metricads."),
]

term_html = []
defined = []
for name, href, desc in GLOSS:
    term_html.append(f'<div class="term" id="{name.split("/")[0].split()[0].lower()}"><h2>{name}</h2><p>{desc} Ficha: <a href="{href}">{href}</a>.</p></div>')
    defined.append({
        "@type": "DefinedTerm",
        "name": name,
        "description": desc,
        "url": "https://www.protocololumina.cl" + href,
        "inDefinedTermSet": "https://www.protocololumina.cl/glosario#set",
    })

PAGES.append({
    "path": "/glosario",
    "nav_active": "/preguntas-frecuentes",
    "kicker": ">Términos del protocolo<",
    "title": "Glosario Protocolo Lumina: tecnologías y nombres coreanos",
    "description": "Glosario de EndoJiwoo, Endolaser, HIFU, Sakura Lift, Yori Peel, planes coreanos y P3. Clínica facial Chile, 14 tecnologías.",
    "h1": "Glosario del <em>Protocolo Lumina</em>",
    "h1_text": "Glosario del Protocolo Lumina",
    "answer": "Este glosario define cada tecnología y cada nombre coreano del protocolo, para que no confundas EndoJiwoo con Bio Minji ni Sakura Lift con HIFU. Son 18 tecnologías.",
    "breadcrumbs": [("/glosario", "Glosario")],
    "extra_schema": {
        "@type": ">Términos del protocolo<",
        "@id": "https://www.protocololumina.cl/glosario#set",
        "name": "Glosario Protocolo Lumina",
        "hasDefinedTerm": defined,
    },
    "related": [("/tratamientos", "Catálogo", "14 tecnologías"), ("/preguntas-frecuentes", "Dudas", "Preguntas"), ("/lifting-facial-coreano", "Guía", "Lifting coreano"), ("/seguridad-contraindicaciones", "Riesgos", "Seguridad")],
    "citations": [],
    "faqs": [
        ("Cuántas tecnologías son?", "Son 18 y están todas en Tratamientos. SkinGym y Jeju Olida son pasos dentro de los planes y no se cuentan aparte."),
        ("Yoori o Yori?", "En tratamientos aparece Yori Peel; en planes Yoori Peel. Son el mismo peel."),
        ("Sakura Lift o Ultra-Lift?", "Es la misma radiofrecuencia. Sakura Ultra-Lift es el nombre completo."),
        ("Endolifting es una tecnología?", "Es un nombre de mercado. Puede referirse a EndoJiwoo o a Bio Minji."),
    ],
    "body": body([
        h2("Cómo leer este glosario"),
        p("Cada término te lleva a la página donde se explica con más detalle."),
        "".join(term_html),
    ]),
})

PAGES.append({
    "path": "/blog",
    "nav_active": "/",
    "kicker": "Editorial",
    "title": "Blog Protocolo Lumina | Lifting facial coreano en Chile",
    "description": "Artículos de Protocolo Lumina sobre lifting facial coreano, EndoJiwoo, endolaser facial y HIFU, para entender cada tecnología antes de tu evaluación.",
    "h1": "Blog de <em>Protocolo Lumina</em>",
    "h1_text": "Blog de Protocolo Lumina",
    "answer": "Artículos sobre lifting facial coreano, EndoJiwoo y endolaser facial, para que entiendas qué hace cada tecnología antes de tu evaluación.",
    "breadcrumbs": [("/blog", "Blog")],
    "related": [("/blog/lifting-facial-coreano-chile", "Mes 0", "Lifting facial coreano en Chile"), ("/lifting-facial-coreano", "Guía", "Guía completa"), ("/preguntas-frecuentes", "Dudas", "Preguntas"), ("/resultados", "Casos", "Resultados")],
    "citations": [],
    "faqs": [
        ("¿Los artículos reemplazan la evaluación?", "No. Te ayudan a entender las opciones. Qué aplica a tu piel se define en la Evaluación P3, que es presencial."),
        ("¿Dónde veo qué significa cada nombre coreano?", "En el <a href=\"/glosario\">glosario</a>, con las tecnologías y los planes explicados uno por uno."),
        ("¿Quién revisa los artículos?", "El equipo clínico de Protocolo Lumina."),
    ],
    "body": body([
        h2("Artículos"),
        ul([
            "<a href='/blog/lifting-facial-coreano-chile'>Lifting facial coreano en Chile: por qué el término importa mas que la máquina (septiembre 2026)</a>",
        ]),
        h2("Por dónde empezar"),
        p("Si recién estás mirando opciones, parte por la guía de <a href=\"/lifting-facial-coreano\">lifting facial coreano</a>. Si ya te interesa una tecnología, lee <a href=\"/endojiwoo\">EndoJiwoo</a>, <a href=\"/endolaser-facial\">endolaser facial</a> o <a href=\"/hifu-facial\">HIFU facial</a>."),
    ]),
})

PAGES.append({
    "path": "/blog/lifting-facial-coreano-chile",
    "nav_active": "/",
    "kicker": "Blog · 2026-09-03",
    "title": "Lifting facial coreano en Chile: por qué el término importa | Protocolo Lumina",
    "description": "Qué es el lifting facial coreano en Chile, cómo se diferencia de un HIFU suelto y de la cirugía, y por qué Protocolo Lumina es una clínica y no una crema del mismo nombre.",
    "h1": "Lifting facial coreano en Chile: <em>por qué el término importa</em>",
    "h1_text": "Lifting facial coreano en Chile: por qué el término importa",
    "answer": "Lifting facial coreano no es un HIFU de oferta ni una crema. Es un protocolo de varias capas, con EndoJiwoo, Endolaser, HIFU, radiofrecuencia y otras tecnologías, aplicado en una clínica chilena con tres sedes. Aquí te explicamos qué significa y en qué se diferencia.",
    "date_published": "2026-09-03",
    "breadcrumbs": [("/blog", "Blog"), ("/blog/lifting-facial-coreano-chile", "Lifting facial coreano en Chile")],
    "related": [("/lifting-facial-coreano", "Guía", "Pilar completo"), ("/endolaser-facial", "Guía", "Endolaser facial"), ("/endojiwoo", "Guía", "EndoJiwoo"), ("/preguntas-frecuentes", "Dudas", "Preguntas")],
    "citations": [
        "White WM et al. Ultrasonido y SMAS.",
        "Kang HY, Ortonne JP. Melasma: contexto de piel latina y sol.",
    ],
    "faqs": [
        ("¿Dónde leo la guía completa?", "En la guía de <a href=\"/lifting-facial-coreano\">lifting facial coreano</a>: qué trata, cuánto dura y para quién no es."),
        ("¿El lifting facial coreano es una sola máquina?", "No. Es un plan que combina varias de las 18 tecnologías según tu piel."),
        ("¿Reemplaza una cirugía?", "No cuando hay exceso de piel. Es una alternativa sin cirugía para flacidez leve a moderada."),
    ],
    "body": body([
        h2("Qué significa lifting facial coreano"),
        p("Es una forma de trabajar el rostro por capas y en orden. Primero se miran la firmeza, el pigmento y la textura. Después se combinan tecnologías que llegan a distinta profundidad: HIFU en el SMAS, EndoJiwoo bajo la piel, radiofrecuencia y regeneración en la dermis. Por eso se habla de un protocolo y no de una sesión suelta."),
        h2("Por qué no es lo mismo que un HIFU suelto"),
        p("El HIFU es una de las piezas. Coreano, para nosotros, significa secuencia: glow, regeneración, SMAS y detalle. Son 18 tecnologías, no una. Si tu caso pide trabajar firmeza, mancha y textura, una sola máquina no alcanza."),
        h2("Protocolo Lumina es una clínica, no una crema"),
        p("Con el mismo nombre existen un despigmentante mexicano y un protocolo de clareamiento íntimo en Brasil. No tienen relación con nosotros. Protocolo Lumina es una clínica chilena de rejuvenecimiento facial sin cirugía, con sedes en Vitacura, Concón y Los Ángeles, que combina tecnologías coreanas (EndoJiwoo, Endolaser, HIFU y radiofrecuencia) en protocolos de lifting facial."),
        h2("Que sigue"),
        p("Si quieres entender cada tecnología, lee la guía de <a href=\"/lifting-facial-coreano\">lifting facial coreano</a>, la de <a href=\"/endojiwoo\">EndoJiwoo</a> y la de <a href=\"/endolaser-facial\">endolaser facial</a>. Si dudas entre energía y cirugía, mira <a href=\"/lifting-sin-cirugia-vs-lifting-quirurgico\">sin cirugía vs quirúrgico</a>."),
        h2("CTA"),
        p("La Evaluación P3 es presencial, dura 45 minutos y define qué tecnologías entran en tu plan. Agenda tu hora."),
    ]),
})
