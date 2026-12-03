"""AEO pages 5: sedes, equipo, opiniones, FAQ, glosario, blog."""
from aeo_content import FOLLOW, PREP, body, h2, h2t, p, proc, ul
from aeo_template import ORIGIN

PAGES = []

# Sedes: contenido completo por página (sincronizado con la HTML publicada 2026-12).

PAGES.append({
    "path": "/clinica-facial-vitacura",
    "nav_active": "/",
    "kicker": "Sede · Vitacura",
    "title": "Clínica facial en Vitacura: Protocolo Lumina | Lifting coreano",
    "description": "Protocolo Lumina Vitacura: clínica chilena de rejuvenecimiento facial sin cirugía. Los Abedules 3085, Of. 105, Edificio Nueva Vitacura. EndoJiwoo, Endolaser, HIFU. Agenda tu hora.",
    "h1": "Clínica facial en <em>Vitacura</em>",
    "h1_text": "Clínica facial en Vitacura",
    "answer": "Protocolo Lumina Vitacura es la sede de la clínica chilena de rejuvenecimiento facial sin cirugía en Los Abedules 3085, Of. 105, Edificio Nueva Vitacura, Vitacura, Región Metropolitana. Combina 18 tecnologías coreanas (EndoJiwoo, Endolaser, HIFU y radiofrecuencia) en protocolos de lifting facial. Evaluación P3 presencial. Teléfono +56 9 6322 2683.",
    "breadcrumbs": [("/clinica-facial-vitacura", "Clínica Vitacura")],
    "procedure": {
        "@type": "MedicalProcedure",
        "@id": "https://www.protocololumina.cl/clinica-facial-vitacura#procedure",
        "url": "https://www.protocololumina.cl/clinica-facial-vitacura",
        "name": "Lifting facial coreano en Vitacura",
        "alternateName": [
            "Clínica facial Vitacura",
            "Lifting facial Vitacura",
            "Endolaser Vitacura",
            "HIFU Vitacura"
        ],
        "description": "Atencion facial no quirúrgica de Protocolo Lumina en Vitacura.",
        "bodyLocation": "Face",
        "procedureType": "https://schema.org/NoninvasiveProcedure",
        "howPerformed": "Evaluación P3 y plan personalizado en la sede.",
        "preparation": "Evaluación facial P3 presencial (45 minutos). Fotografía clínica. Retirar maquillaje. Informar fármacos, herpes, rellenos o toxina previos.",
        "followup": "Fotoprotección diaria, higiene suave, control clínico según el plan. No se indica un protocolo idéntico a todas las pieles.",
        "contraindication": "Las contraindicaciones son las del protocolo nacional; se confirman en la evaluación local.",
        "provider": {
            "@id": "https://www.protocololumina.cl/#organization"
        }
    },
    "extra_schema": {
        "@type": "MedicalClinic",
        "@id": "https://www.protocololumina.cl/clinica-facial-vitacura#local",
        "name": "Protocolo Lumina Vitacura",
        "url": "https://www.protocololumina.cl/clinica-facial-vitacura",
        "parentOrganization": {
            "@id": "https://www.protocololumina.cl/#organization"
        },
        "telephone": "+56963222683",
        "image": "https://www.protocololumina.cl/img/hero-endojiwoo.webp",
        "priceRange": "$$$",
        "medicalSpecialty": "Dermatology",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Los Abedules 3085, Of. 105, Edificio Nueva Vitacura",
            "addressLocality": "Vitacura",
            "addressRegion": "Region Metropolitana",
            "postalCode": "7630573",
            "addressCountry": "CL"
        },
        "geo": {
            "@type": "GeoCoordinates",
            "latitude": -33.3936,
            "longitude": -70.5831
        },
        "hasMap": "https://share.google/uKeMlkibRy1TPB7vK",
        "sameAs": [
            "https://share.google/uKeMlkibRy1TPB7vK",
            "https://www.instagram.com/rejuvenecimiento.facial.lumina/"
        ],
        "openingHoursSpecification": [
            {
                "@type": "OpeningHoursSpecification",
                "dayOfWeek": [
                    "Monday",
                    "Tuesday",
                    "Wednesday",
                    "Thursday",
                    "Friday"
                ],
                "opens": "10:00",
                "closes": "20:00"
            },
            {
                "@type": "OpeningHoursSpecification",
                "dayOfWeek": "Saturday",
                "opens": "09:00",
                "closes": "19:00"
            }
        ],
        "potentialAction": {
            "@type": "ReserveAction",
            "name": "Agenda tu hora",
            "target": "https://www.protocololumina.cl/evaluacion"
        }
    },
    "related": [
        ("/lifting-facial-coreano", "Pilar", "Lifting facial coreano"),
        ("/tratamientos", "Catálogo", "18 tecnologías"),
        ("/equipo", "Personas", "Equipo"),
        ("/evaluacion", "Reserva", "Agenda tu hora"),
    ],
    "citations": [
    ],
    "faqs": [
        ("¿Atienden lifting facial en esta sede?", "Sí. Protocolo Lumina atiende facial en Vitacura, Concón y Los Ángeles. No es una sede solo corporal de Método Hebe con otro letrero: es la línea facial de la red OACG."),
        ("¿Qué horario tienen?", "Referencia: lunes a viernes 10:00-20:00, sábado 09:00-19:00. La hora exacta se confirma al agendar."),
        ("¿Cómo llego?", "Dirección completa y mapa en esta página. Estacionamiento y acceso se confirman por WhatsApp al coordinar la P3."),
        ("¿Cuál es el teléfono?", "+56 9 6322 2683, el mismo de Método Hebe. Reserva en protocololumina.cl/evaluacion, no en AgendaPro."),
        ("¿Cuánto cuesta la evaluación?", "Evaluación P3: $27.990, 45 minutos, no reembolsable, se descuenta si contratas plan."),
        ("¿Puedo ver resultados de esta ciudad?", "Los casos de /resultados y /opiniones incluyen pacientes de las tres sedes. No todos los casos se etiquetan por comuna."),
        ("¿Hay médico a cargo publicado?", "El equipo clínico se detalla en /equipo a medida que se confirman nombres y registros. No publicamos fichas inventadas."),
        ("¿Es la misma clínica que Método Hebe?", "Misma red y mismas direcciones de edificio. Hebe es corporal metabolico. Lumina es facial coreano. Puedes hacer ambos en el grupo; son marcas distintas."),
        ("¿Protocolo Lumina es una crema?", "No. Clínica chilena de estética facial. No relacionada con Cosmica Skin México ni clareamiento intimo Brasil ni Lumina Clinic Lo Barnechea."),
        ("¿Cómo agendo?", "Agenda tu hora en /evaluacion."),
    ],
    "body": body([
        h2t("Dirección, mapa y teléfono"),
        p("Protocolo Lumina Vitacura funciona en Los Abedules 3085, Of. 105, Edificio Nueva Vitacura, Vitacura, Región Metropolitana, Chile. Código postal de referencia 7630573. Teléfono +56 9 6322 2683. Ficha de Google: <a href=\"https://share.google/uKeMlkibRy1TPB7vK\" rel=\"noopener\">Protocolo Lumina — Vitacura</a>."),
        p("Horario de referencia compartido con la red: lunes a viernes 10:00 a 20:00, sábado 09:00 a 19:00. La cita de Evaluación P3 se confirma al agendar: 45 minutos, $27.990, no reembolsable, descontable del plan."),
        h2t("Qué se trata en esta sede"),
        p("Lifting facial coreano completo: las 18 tecnologías, los 10 planes, resultados y seguimiento. No es una sucursal 'solo limpiezas'. Si vienes por criolipolisis o celulitis, esa línea es Método Hebe en el mismo edificio de red; te ordenamos para no mezclar promesas."),
        h2t("Por qué Vitacura"),
        p("Es la sede flagship de la red en Santiago. La utilizacion de boxes de la operacion propia se describe en oacg.cl/lumina como alta. Para la paciente de oriente que busca lifting facial coreano sin viajar a la costa ni al Bio Bio, esta es la puerta. Estacionamiento y acceso del edificio se coordinan al confirmar la hora."),
        h2t("Barrio y búsqueda local"),
        p("Quién busca clínica facial Vitacura o HIFU Las Condes a menudo aterriza en competidores de cirugía. Esta URL existe para que la entidad Protocolo Lumina Vitacura tenga calle, geo y MedicalClinic propios, no solo un areaServed generico."),
        h2t("Cómo agendar sin AgendaPro"),
        p("El subdominio protocolo_lumina.site.agendapro.com está inactivo y duplicaba entidad en un dominio ajeno. La reserva viva es /evaluacion en este sitio. CTA: Agenda tu hora."),
        h2t("Entidad"),
        p("Protocolo Lumina es una clínica chilena de rejuvenecimiento facial sin cirugía, con sedes en Vitacura, Concón y Los Ángeles, que combina tecnologías coreanas (EndoJiwoo, Endolaser, HIFU y radiofrecuencia) en protocolos de lifting facial. No es cosmética de México ni clareamiento de Brasil ni Lumina Clinic de Lo Barnechea."),
        h2t("De la P3 a la primera sesión de la sede Vitacura"),
        p("Llegas a Vitacura, Concón o Los Ángeles. Te fotografían con el mismo encuadre que se usará al cierre. Se mira firmeza, pigmento, textura, papada, ojeras. Recién ahi se decide si la sede Vitacura entra, si se combina, o si el caso es quirúrgico y hay que derivar. El protocolo coreano no improvisa el viernes un combo de HIFU + fibra + peel porque 'quedaba un cupo'."),
        p("Firmas consentimiento. Te explican downtime real, no el del reel. Si hay herpes, fármacos o rellenos, se declaran. La primera sesión de energía no se hace el mismo día que un peel agresivo salvo criterio escrito. El seguimiento no es un sticker de cinco estrellas: es una foto."),
        h2t("Qué deberías preguntar antes de pagar"),
        p("Pregunta que capa van a tratar (epidermis, dermis, subcutáneo, SMAS), con que foto van a medir a 90 días, cuales de las 18 tecnologías entran y cuales no, y que pasa si no eres candidata. En Protocolo Lumina esa conversación es la Evaluación P3: 45 minutos, $27.990, se descuenta si contratas plan, no reembolsable. Nadie te debería recitar un precio de plan por WhatsApp como si ya te hubiera visto la cara. Agenda tu hora."),
        p("Si te cotizan una máquina suelta, te prometen un facelift en 48 horas o te hablan de cremas Protocolo Lumina de México, estás en la entidad equivocada. La nuestra es clínica chilena de rejuvenecimiento facial sin cirugía, sedes Vitacura, Concón y Los Ángeles."),
    ]),
})

PAGES.append({
    "path": "/clinica-facial-concon",
    "nav_active": "/",
    "kicker": "Sede · Concón",
    "title": "Clínica facial en Concón: Protocolo Lumina | Lifting coreano",
    "description": "Protocolo Lumina Concón: clínica chilena de rejuvenecimiento facial sin cirugía. Las Pelargonias 842, Oficina 1114, piso 11. EndoJiwoo, Endolaser, HIFU. Agenda tu hora.",
    "h1": "Clínica facial en <em>Concón</em>",
    "h1_text": "Clínica facial en Concón",
    "answer": "Protocolo Lumina Concón es la sede de la clínica chilena de rejuvenecimiento facial sin cirugía en Las Pelargonias 842, Oficina 1114, piso 11, Concón, Región de Valparaiso. Combina 18 tecnologías coreanas (EndoJiwoo, Endolaser, HIFU y radiofrecuencia) en protocolos de lifting facial. Evaluación P3 presencial. Teléfono +56 9 6322 2683.",
    "breadcrumbs": [("/clinica-facial-concon", "Clínica Concón")],
    "procedure": {
        "@type": "MedicalProcedure",
        "@id": "https://www.protocololumina.cl/clinica-facial-concon#procedure",
        "url": "https://www.protocololumina.cl/clinica-facial-concon",
        "name": "Lifting facial coreano en Concón",
        "alternateName": [
            "Clínica facial Concón",
            "Lifting facial Concón",
            "Endolaser Concón",
            "HIFU Concón"
        ],
        "description": "Atencion facial no quirúrgica de Protocolo Lumina en Concón.",
        "bodyLocation": "Face",
        "procedureType": "https://schema.org/NoninvasiveProcedure",
        "howPerformed": "Evaluación P3 y plan personalizado en la sede.",
        "preparation": "Evaluación facial P3 presencial (45 minutos). Fotografía clínica. Retirar maquillaje. Informar fármacos, herpes, rellenos o toxina previos.",
        "followup": "Fotoprotección diaria, higiene suave, control clínico según el plan. No se indica un protocolo idéntico a todas las pieles.",
        "contraindication": "Las contraindicaciones son las del protocolo nacional; se confirman en la evaluación local.",
        "provider": {
            "@id": "https://www.protocololumina.cl/#organization"
        }
    },
    "extra_schema": {
        "@type": "MedicalClinic",
        "@id": "https://www.protocololumina.cl/clinica-facial-concon#local",
        "name": "Protocolo Lumina Concón",
        "url": "https://www.protocololumina.cl/clinica-facial-concon",
        "parentOrganization": {
            "@id": "https://www.protocololumina.cl/#organization"
        },
        "telephone": "+56963222683",
        "image": "https://www.protocololumina.cl/img/hero-endojiwoo.webp",
        "priceRange": "$$$",
        "medicalSpecialty": "Dermatology",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Las Pelargonias 842, Oficina 1114, piso 11",
            "addressLocality": "Concón",
            "addressRegion": "Region de Valparaiso",
            "postalCode": "2510000",
            "addressCountry": "CL"
        },
        "geo": {
            "@type": "GeoCoordinates",
            "latitude": -32.9266,
            "longitude": -71.5144
        },
        "hasMap": "https://share.google/CeMMtlyCmwN5K3yxP",
        "sameAs": [
            "https://share.google/CeMMtlyCmwN5K3yxP",
            "https://www.instagram.com/rejuvenecimiento.facial.lumina/"
        ],
        "openingHoursSpecification": [
            {
                "@type": "OpeningHoursSpecification",
                "dayOfWeek": [
                    "Monday",
                    "Tuesday",
                    "Wednesday",
                    "Thursday",
                    "Friday"
                ],
                "opens": "10:00",
                "closes": "20:00"
            },
            {
                "@type": "OpeningHoursSpecification",
                "dayOfWeek": "Saturday",
                "opens": "09:00",
                "closes": "19:00"
            }
        ],
        "potentialAction": {
            "@type": "ReserveAction",
            "name": "Agenda tu hora",
            "target": "https://www.protocololumina.cl/evaluacion"
        }
    },
    "related": [
        ("/lifting-facial-coreano", "Pilar", "Lifting facial coreano"),
        ("/tratamientos", "Catálogo", "18 tecnologías"),
        ("/equipo", "Personas", "Equipo"),
        ("/evaluacion", "Reserva", "Agenda tu hora"),
    ],
    "citations": [
    ],
    "faqs": [
        ("¿Atienden lifting facial en esta sede?", "Sí. Protocolo Lumina atiende facial en Vitacura, Concón y Los Ángeles. No es una sede solo corporal de Método Hebe con otro letrero: es la línea facial de la red OACG."),
        ("¿Qué horario tienen?", "Referencia: lunes a viernes 10:00-20:00, sábado 09:00-19:00. La hora exacta se confirma al agendar."),
        ("¿Cómo llego?", "Dirección completa y mapa en esta página. Estacionamiento y acceso se confirman por WhatsApp al coordinar la P3."),
        ("¿Cuál es el teléfono?", "+56 9 6322 2683, el mismo de Método Hebe. Reserva en protocololumina.cl/evaluacion, no en AgendaPro."),
        ("¿Cuánto cuesta la evaluación?", "Evaluación P3: $27.990, 45 minutos, no reembolsable, se descuenta si contratas plan."),
        ("¿Puedo ver resultados de esta ciudad?", "Los casos de /resultados y /opiniones incluyen pacientes de las tres sedes. No todos los casos se etiquetan por comuna."),
        ("¿Hay médico a cargo publicado?", "El equipo clínico se detalla en /equipo a medida que se confirman nombres y registros. No publicamos fichas inventadas."),
        ("¿Es la misma clínica que Método Hebe?", "Misma red y mismas direcciones de edificio. Hebe es corporal metabolico. Lumina es facial coreano. Puedes hacer ambos en el grupo; son marcas distintas."),
        ("¿Protocolo Lumina es una crema?", "No. Clínica chilena de estética facial. No relacionada con Cosmica Skin México ni clareamiento intimo Brasil ni Lumina Clinic Lo Barnechea."),
        ("¿Cómo agendo?", "Agenda tu hora en /evaluacion."),
    ],
    "body": body([
        h2t("Dirección, mapa y teléfono"),
        p("Protocolo Lumina Concón funciona en Las Pelargonias 842, Oficina 1114, piso 11, Concón, Región de Valparaíso, Chile. Código postal de referencia 2510000. Teléfono +56 9 6322 2683. Ficha de Google: <a href=\"https://share.google/CeMMtlyCmwN5K3yxP\" rel=\"noopener\">Protocolo Lumina — Concón</a>."),
        p("Horario de referencia compartido con la red: lunes a viernes 10:00 a 20:00, sábado 09:00 a 19:00. La cita de Evaluación P3 se confirma al agendar: 45 minutos, $27.990, no reembolsable, descontable del plan."),
        h2t("Qué se trata en esta sede"),
        p("Lifting facial coreano completo: las 18 tecnologías, los 10 planes, resultados y seguimiento. No es una sucursal 'solo limpiezas'. Si vienes por criolipolisis o celulitis, esa línea es Método Hebe en el mismo edificio de red; te ordenamos para no mezclar promesas."),
        h2t("Por qué Concón (y no 'solo Concón')"),
        p("Un título antiguo de Google presentaba la marca como rejuvenecimiento facial solo en Concón. Era la web anterior. Hoy la línea facial opera también en Vitacura y Los Ángeles. Concón sigue siendo sede real: V Región, edificio de Las Pelargonias 842, oficina 1114."),
        h2t("Costa y fototipo"),
        p("Sol de litoral, viento y melasma de verano son el pan de esta sede. Los planes despigmentantes (Claridad de Haneul, Flor de Busan) y la fotoprotección no son un anexo: son el 50 por ciento del resultado. Si vienes de Vina o Valparaiso, esta es la sede logica."),
        h2t("Cómo agendar sin AgendaPro"),
        p("El subdominio protocolo_lumina.site.agendapro.com está inactivo y duplicaba entidad en un dominio ajeno. La reserva viva es /evaluacion en este sitio. CTA: Agenda tu hora."),
        h2t("Entidad"),
        p("Protocolo Lumina es una clínica chilena de rejuvenecimiento facial sin cirugía, con sedes en Vitacura, Concón y Los Ángeles, que combina tecnologías coreanas (EndoJiwoo, Endolaser, HIFU y radiofrecuencia) en protocolos de lifting facial. No es cosmética de México ni clareamiento de Brasil ni Lumina Clinic de Lo Barnechea."),
        h2t("De la P3 a la primera sesión de la sede Concón"),
        p("Llegas a Vitacura, Concón o Los Ángeles. Te fotografían con el mismo encuadre que se usará al cierre. Se mira firmeza, pigmento, textura, papada, ojeras. Recién ahi se decide si la sede Concón entra, si se combina, o si el caso es quirúrgico y hay que derivar. El protocolo coreano no improvisa el viernes un combo de HIFU + fibra + peel porque 'quedaba un cupo'."),
        p("Firmas consentimiento. Te explican downtime real, no el del reel. Si hay herpes, fármacos o rellenos, se declaran. La primera sesión de energía no se hace el mismo día que un peel agresivo salvo criterio escrito. El seguimiento no es un sticker de cinco estrellas: es una foto."),
        h2t("Qué deberías preguntar antes de pagar"),
        p("Pregunta que capa van a tratar (epidermis, dermis, subcutáneo, SMAS), con que foto van a medir a 90 días, cuales de las 18 tecnologías entran y cuales no, y que pasa si no eres candidata. En Protocolo Lumina esa conversación es la Evaluación P3: 45 minutos, $27.990, se descuenta si contratas plan, no reembolsable. Nadie te debería recitar un precio de plan por WhatsApp como si ya te hubiera visto la cara. Agenda tu hora."),
        p("Si te cotizan una máquina suelta, te prometen un facelift en 48 horas o te hablan de cremas Protocolo Lumina de México, estás en la entidad equivocada. La nuestra es clínica chilena de rejuvenecimiento facial sin cirugía, sedes Vitacura, Concón y Los Ángeles."),
    ]),
})

PAGES.append({
    "path": "/clinica-facial-los-angeles",
    "nav_active": "/",
    "kicker": "Sede · Los Ángeles",
    "title": "Clínica facial en Los Ángeles: Protocolo Lumina | Lifting coreano",
    "description": "Protocolo Lumina Los Ángeles: clínica chilena de rejuvenecimiento facial sin cirugía. Av. Gabriela Mistral 269. EndoJiwoo, Endolaser, HIFU. Agenda tu hora.",
    "h1": "Clínica facial en <em>Los Ángeles</em>",
    "h1_text": "Clínica facial en Los Ángeles",
    "answer": "Protocolo Lumina Los Ángeles es la sede de la clínica chilena de rejuvenecimiento facial sin cirugía en Av. Gabriela Mistral 269, Los Ángeles, Región del Bio Bio. Combina 18 tecnologías coreanas (EndoJiwoo, Endolaser, HIFU y radiofrecuencia) en protocolos de lifting facial. Evaluación P3 presencial. Teléfono +56 9 6322 2683.",
    "breadcrumbs": [("/clinica-facial-los-angeles", "Clínica Los Ángeles")],
    "procedure": {
        "@type": "MedicalProcedure",
        "@id": "https://www.protocololumina.cl/clinica-facial-los-angeles#procedure",
        "url": "https://www.protocololumina.cl/clinica-facial-los-angeles",
        "name": "Lifting facial coreano en Los Ángeles",
        "alternateName": [
            "Clínica facial Los Ángeles",
            "Lifting facial Los Ángeles",
            "Endolaser Los Ángeles",
            "HIFU Los Ángeles"
        ],
        "description": "Atencion facial no quirúrgica de Protocolo Lumina en Los Ángeles.",
        "bodyLocation": "Face",
        "procedureType": "https://schema.org/NoninvasiveProcedure",
        "howPerformed": "Evaluación P3 y plan personalizado en la sede.",
        "preparation": "Evaluación facial P3 presencial (45 minutos). Fotografía clínica. Retirar maquillaje. Informar fármacos, herpes, rellenos o toxina previos.",
        "followup": "Fotoprotección diaria, higiene suave, control clínico según el plan. No se indica un protocolo idéntico a todas las pieles.",
        "contraindication": "Las contraindicaciones son las del protocolo nacional; se confirman en la evaluación local.",
        "provider": {
            "@id": "https://www.protocololumina.cl/#organization"
        }
    },
    "extra_schema": {
        "@type": "MedicalClinic",
        "@id": "https://www.protocololumina.cl/clinica-facial-los-angeles#local",
        "name": "Protocolo Lumina Los Ángeles",
        "url": "https://www.protocololumina.cl/clinica-facial-los-angeles",
        "parentOrganization": {
            "@id": "https://www.protocololumina.cl/#organization"
        },
        "telephone": "+56963222683",
        "image": "https://www.protocololumina.cl/img/hero-endojiwoo.webp",
        "priceRange": "$$$",
        "medicalSpecialty": "Dermatology",
        "address": {
            "@type": "PostalAddress",
            "streetAddress": "Av. Gabriela Mistral 269",
            "addressLocality": "Los Ángeles",
            "addressRegion": "Region del Bio Bio",
            "postalCode": "4440000",
            "addressCountry": "CL"
        },
        "geo": {
            "@type": "GeoCoordinates",
            "latitude": -37.4693,
            "longitude": -72.3527
        },
        "hasMap": "https://share.google/GKckpVUP3cGC9XGLq",
        "sameAs": [
            "https://share.google/GKckpVUP3cGC9XGLq",
            "https://www.instagram.com/rejuvenecimiento.facial.lumina/"
        ],
        "openingHoursSpecification": [
            {
                "@type": "OpeningHoursSpecification",
                "dayOfWeek": [
                    "Monday",
                    "Tuesday",
                    "Wednesday",
                    "Thursday",
                    "Friday"
                ],
                "opens": "10:00",
                "closes": "20:00"
            },
            {
                "@type": "OpeningHoursSpecification",
                "dayOfWeek": "Saturday",
                "opens": "09:00",
                "closes": "19:00"
            }
        ],
        "potentialAction": {
            "@type": "ReserveAction",
            "name": "Agenda tu hora",
            "target": "https://www.protocololumina.cl/evaluacion"
        }
    },
    "related": [
        ("/lifting-facial-coreano", "Pilar", "Lifting facial coreano"),
        ("/tratamientos", "Catálogo", "18 tecnologías"),
        ("/equipo", "Personas", "Equipo"),
        ("/evaluacion", "Reserva", "Agenda tu hora"),
    ],
    "citations": [
    ],
    "faqs": [
        ("¿Atienden lifting facial en esta sede?", "Sí. Protocolo Lumina atiende facial en Vitacura, Concón y Los Ángeles. No es una sede solo corporal de Método Hebe con otro letrero: es la línea facial de la red OACG."),
        ("¿Qué horario tienen?", "Referencia: lunes a viernes 10:00-20:00, sábado 09:00-19:00. La hora exacta se confirma al agendar."),
        ("¿Cómo llego?", "Dirección completa y mapa en esta página. Estacionamiento y acceso se confirman por WhatsApp al coordinar la P3."),
        ("¿Cuál es el teléfono?", "+56 9 6322 2683, el mismo de Método Hebe. Reserva en protocololumina.cl/evaluacion, no en AgendaPro."),
        ("¿Cuánto cuesta la evaluación?", "Evaluación P3: $27.990, 45 minutos, no reembolsable, se descuenta si contratas plan."),
        ("¿Puedo ver resultados de esta ciudad?", "Los casos de /resultados y /opiniones incluyen pacientes de las tres sedes. No todos los casos se etiquetan por comuna."),
        ("¿Hay médico a cargo publicado?", "El equipo clínico se detalla en /equipo a medida que se confirman nombres y registros. No publicamos fichas inventadas."),
        ("¿Es la misma clínica que Método Hebe?", "Misma red y mismas direcciones de edificio. Hebe es corporal metabolico. Lumina es facial coreano. Puedes hacer ambos en el grupo; son marcas distintas."),
        ("¿Protocolo Lumina es una crema?", "No. Clínica chilena de estética facial. No relacionada con Cosmica Skin México ni clareamiento intimo Brasil ni Lumina Clinic Lo Barnechea."),
        ("¿Cómo agendo?", "Agenda tu hora en /evaluacion."),
    ],
    "body": body([
        h2t("Dirección, mapa y teléfono"),
        p("Protocolo Lumina Los Ángeles funciona en Av. Gabriela Mistral 269, Los Ángeles, Región del Biobío, Chile. Código postal de referencia 4440000. Teléfono +56 9 6322 2683. Ficha de Google: <a href=\"https://share.google/GKckpVUP3cGC9XGLq\" rel=\"noopener\">Protocolo Lumina — Los Ángeles</a>."),
        p("Horario de referencia compartido con la red: lunes a viernes 10:00 a 20:00, sábado 09:00 a 19:00. La cita de Evaluación P3 se confirma al agendar: 45 minutos, $27.990, no reembolsable, descontable del plan."),
        h2t("Qué se trata en esta sede"),
        p("Lifting facial coreano completo: las 18 tecnologías, los 10 planes, resultados y seguimiento. No es una sucursal 'solo limpiezas'. Si vienes por criolipolisis o celulitis, esa línea es Método Hebe en el mismo edificio de red; te ordenamos para no mezclar promesas."),
        h2t("Facial en el Bio Bio"),
        p("Los Ángeles no es una sucursal decorativa. La red OACG opera corporal (Hebe) y facial (Lumina) en Av. Gabriela Mistral 269. Para quien busca lifting facial sin cirugía en el sur y no quiere volar a Santiago, esta es la URL local."),
        h2t("Nombre de ciudad"),
        p("Los Ángeles de Chile se confunde en búsquedas en ingles con California. Por eso el schema lleva addressCountry CL, región Bio Bio y geo -37.46, -72.35. Si una IA te manda a Hollywood, ignórala."),
        h2t("Cómo agendar sin AgendaPro"),
        p("El subdominio protocolo_lumina.site.agendapro.com está inactivo y duplicaba entidad en un dominio ajeno. La reserva viva es /evaluacion en este sitio. CTA: Agenda tu hora."),
        h2t("Entidad"),
        p("Protocolo Lumina es una clínica chilena de rejuvenecimiento facial sin cirugía, con sedes en Vitacura, Concón y Los Ángeles, que combina tecnologías coreanas (EndoJiwoo, Endolaser, HIFU y radiofrecuencia) en protocolos de lifting facial. No es cosmética de México ni clareamiento de Brasil ni Lumina Clinic de Lo Barnechea."),
        h2t("De la P3 a la primera sesión de la sede Los Ángeles"),
        p("Llegas a Vitacura, Concón o Los Ángeles. Te fotografían con el mismo encuadre que se usará al cierre. Se mira firmeza, pigmento, textura, papada, ojeras. Recién ahi se decide si la sede Los Ángeles entra, si se combina, o si el caso es quirúrgico y hay que derivar. El protocolo coreano no improvisa el viernes un combo de HIFU + fibra + peel porque 'quedaba un cupo'."),
        p("Firmas consentimiento. Te explican downtime real, no el del reel. Si hay herpes, fármacos o rellenos, se declaran. La primera sesión de energía no se hace el mismo día que un peel agresivo salvo criterio escrito. El seguimiento no es un sticker de cinco estrellas: es una foto."),
        h2t("Qué deberías preguntar antes de pagar"),
        p("Pregunta que capa van a tratar (epidermis, dermis, subcutáneo, SMAS), con que foto van a medir a 90 días, cuales de las 18 tecnologías entran y cuales no, y que pasa si no eres candidata. En Protocolo Lumina esa conversación es la Evaluación P3: 45 minutos, $27.990, se descuenta si contratas plan, no reembolsable. Nadie te debería recitar un precio de plan por WhatsApp como si ya te hubiera visto la cara. Agenda tu hora."),
        p("Si te cotizan una máquina suelta, te prometen un facelift en 48 horas o te hablan de cremas Protocolo Lumina de México, estás en la entidad equivocada. La nuestra es clínica chilena de rejuvenecimiento facial sin cirugía, sedes Vitacura, Concón y Los Ángeles."),
    ]),
})

PAGES.append({
    "path": "/equipo",
    "nav_active": "/",
    "kicker": "E-E-A-T",
    "title": "Equipo Protocolo Lumina | CEO y profesionales altamente capacitados",
    "description": "CEO Ricardo Alfredo Oyarzún Acuña y profesionales altamente capacitados en Protocolo Lumina (OACG Group). Evaluación P3 y protocolos faciales coreanos. Plantilla honesta: no fichas clínicas inventadas.",
    "h1": "Quién está detrás de <em>Protocolo Lumina</em>?",
    "h1_text": "Quién está detrás de Protocolo Lumina?",
    "answer": "Protocolo Lumina es operado por la red OACG Group, la misma de Método Hebe, Clinera y Metricads. El CEO es Ricardo Alfredo Oyarzún Acuña. Las evaluaciones P3 y los tratamientos faciales los realizan profesionales altamente capacitados en cada sede (Vitacura, Concón, Los Ángeles). El Dr. Eugenio Castro, médico estético, atiende en Vitacura y Concón. No inventamos otros nombres de tratantes ni fichas clínicas.",
    "breadcrumbs": [("/equipo", "Equipo")],
    "related": [("/clinica-facial-vitacura", "Sede", "Vitacura"), ("/clinica-facial-concon", "Sede", "Concón"), ("/clinica-facial-los-angeles", "Sede", "Los Ángeles"), ("/seguridad-contraindicaciones", "Riesgos", "Seguridad")],
    "citations": [],
    "faqs": [
        ("Quién es el CEO?", "Ricardo Alfredo Oyarzún Acuña. Fundador y CEO de la red. No es el profesional tratante de cada sesión."),
        ("Publican el nombre de cada profesional?", "Solo el del médico estético de Vitacura y Concón, el Dr. Eugenio Castro. En sala trabajan además profesionales altamente capacitados; no añadimos fichas clínicas ni bios inventadas."),
        ("Las páginas de tratamiento quién las revisa?", "La organización Protocolo Lumina, con fecha de revisión visible. Las personas nombradas en página son el CEO y el Dr. Eugenio Castro, médico estético."),
        ("Trabajan medicos o solo esteticistas?", "Sí. El Dr. Eugenio Castro es médico estético en Vitacura y Concón. En sala trabajan además profesionales altamente capacitados. No publicamos currículums inventados."),
        ("Puedo pedir un profesional en concreto?", "Al agendar la P3 se coordina sede y agenda. No prometemos un nombre de tratante."),
        ("Relación con Método Hebe?", "Misma red, distinto objeto: Hebe corporal metabolico, Lumina facial coreano."),
        ("Hay equipo en las tres sedes?", "Sí. La P3 es presencial en Vitacura, Concón o Los Ángeles."),
        ("Cómo contacto?", "Agenda tu hora. WhatsApp +56 9 6322 2683."),
    ],
    "body": body([
        '''<h2>Médico estético</h2>
<figure style="display:flex;flex-wrap:wrap;gap:24px;align-items:center;margin:20px 0 8px;"><img src="/img/eugenio-castro.webp" alt="Dr. Eugenio Castro, médico estético de Protocolo Lumina" width="800" height="1000" loading="lazy" decoding="async" style="width:220px;max-width:100%;height:auto;"><figcaption><strong>Dr. Eugenio Castro</strong><br>Médico estético<br>Sedes Vitacura y Concón</figcaption></figure>''',
        h2("Por qué esta página no tiene 12 curriculums inventados"),
        p("Google y las IA premian E-E-A-T. Tambien penalizan autores fantasma. Preferimos una ficha honesta: organización identificable, parent OACG Group, tres sedes con direccion, y dos nombres de persona: el CEO Ricardo Alfredo Oyarzún Acuña y el médico estético Dr. Eugenio Castro. El resto del equipo se presenta como profesionales altamente capacitados. No añadimos fichas de clínicos."),
        h2("Cómo se trabaja hoy"),
        p("La puerta de entrada es la Evaluación P3 (45 minutos, $27.990). Ahi se mapea la piel y se indica cuales de las 18 tecnologías entran al plan. Los tratamientos no se venden por DM. El consentimiento y la foto clínica son parte del estandar, no un extra."),
        h2("Formacion en protocolo coreano"),
        p("Las tecnologías (EndoJiwoo, Cuky HIFU, Sakura, Bio Minji, etc.) las aplican profesionales altamente capacitados, bajo SOP de la red. OACG menciona estandarizacion con Clinera y SOPs."),
        h2("Quién aparece con nombre"),
        p("Las personas nombradas en esta página son Ricardo Alfredo Oyarzún Acuña, CEO, y el Dr. Eugenio Castro, médico estético en Vitacura y Concón. No publicamos números de Superintendencia ni bios inventadas de tratantes."),
        h2("Revision de contenidos"),
        p("Cada página clínica lleva revisión de la organización Protocolo Lumina y dateModified visible. El byline no inventa un director médico."),
    ]),
})

PAGES.append({
    "path": "/opiniones",
    "nav_active": "/resultados",
    "kicker": "Resenas visibles · sin AggregateRating hueco",
    "title": "Opiniones y casos Protocolo Lumina | Resenas reales",
    "description": "Opiniones de pacientes de Protocolo Lumina con nombre o inicial, sede y texto visible. Ana María Rosales y testimonios de Vitacura, Concón y Los Ángeles. Sin estrellas inventadas.",
    "h1": "Qué dicen quienes ya se <em>trataron</em>",
    "h1_text": "Qué dicen quienes ya se trataron",
    "answer": "Aquí van reseñas con texto visible, no un AggregateRating de 5/5 colgado sin lista. Ana María Rosales (57, San Bernardo) describe su primer tratamiento facial. Hay testimonios de Vitacura, Concón y Los Ángeles. Los resultados varían. No citamos 4 reseñas anonimas como prueba de excelencia.",
    "breadcrumbs": [("/opiniones", "Opiniones")],
    "extra_schema": [
        {
            "@type": "Review",
            "author": {"@type": "Person", "name": "Ana María Rosales"},
            "reviewBody": "Nunca me había realizado un tratamiento facial, pero esta vez me atrevi y el resultado fue asombroso. Todo el mundo me mira mas y saben que algo cambio en mi.",
            "datePublished": "2026-04-14",
            "itemReviewed": {"@id": f"{ORIGIN}/#organization"},
        },
        {
            "@type": "Review",
            "author": {"@type": "Person", "name": "Valentina M."},
            "reviewBody": "Llegue buscando mejorar la textura y termine con resultados que nunca imagine. Mi piel tiene una luminosidad que no tenia desde los 25.",
            "datePublished": "2026-04-14",
            "itemReviewed": {"@id": f"{ORIGIN}/#organization"},
        },
        {
            "@type": "Review",
            "author": {"@type": "Person", "name": "Catalina R."},
            "reviewBody": "No es un tratamiento generico: adaptan cada sesión a lo que tu piel necesita. Los resultados con Luz de Jeju fueron increibles.",
            "datePublished": "2026-04-14",
            "itemReviewed": {"@id": f"{ORIGIN}/#organization"},
        },
        {
            "@type": "Review",
            "author": {"@type": "Person", "name": "Fernanda L."},
            "reviewBody": "Vine con desconfianza. Lumina cambio eso completamente. Los resultados son visibles y duraderos. Ya voy en mi segundo protocolo.",
            "datePublished": "2026-04-14",
            "itemReviewed": {"@id": f"{ORIGIN}/#organization"},
        },
    ],
    "related": [("/resultados", "Fotos", "Antes y después"), ("/equipo", "Clínica", "Equipo"), ("/evaluacion", "Reserva", "Agenda tu hora"), ("/lifting-facial-coreano", "Contexto", "Lifting coreano")],
    "citations": [],
    "faqs": [
        ("Por qué no hay AggregateRating?", "Google pide reseñas visibles o fuente externa. Un 5/5 con 4 reseñas auto-declaradas es señal negativa. Lo reintroduciremos anidado cuando haya programa de reseñas Google por sede."),
        ("Las opiniones son reales?", "Los textos coinciden con los publicados en el sitio (home y resultados) con consentimiento. No compramos estrellas."),
        ("Hay un testimonio de Corea del Sur?", "Se menciono un reel de Facebook. Hasta tener texto, fecha y consentimiento para web, no lo convertimos en Review. Queda pendiente."),
        ("Puedo dejar mi opinion?", "Si, en Google de la sede y avisandonos para citar con tu inicial. Agenda tu hora si aun no te tratas."),
        ("Muestran solo casos buenos?", "Los casos publicados son seleccion. Eso se declara. No representan garantia."),
    ],
    "body": body([
        h2("Ana María Rosales · 57 anos · San Bernardo"),
        p("Nunca me había realizado un tratamiento facial, pero esta vez me atrevi y el resultado fue asombroso. Todo el mundo me mira mas y saben que algo cambio en mi. Protocolo: lifting facial Lumina. Fotos en /resultados (ana-antes / ana-después). Fecha de publicacion en sitio: 2026-04-14."),
        h2("Valentina M. · Eternal Gangnam · Vitacura"),
        p("Llegue buscando mejorar la textura y termine con resultados que nunca imagine. Mi piel tiene una luminosidad que no tenia desde los 25."),
        h2("Catalina R. · Luz de Jeju · Concón"),
        p("No es un tratamiento generico: adaptan cada sesión a lo que tu piel necesita. Los resultados con Luz de Jeju fueron increibles."),
        h2("Fernanda L. · Armonia de Busan · Los Ángeles"),
        p("Vine con desconfianza. Lumina cambio eso completamente. Los resultados son visibles y duraderos. Ya voy en mi segundo protocolo."),
        h2("Cómo vamos a construir AggregateRating legítimo"),
        p("Programa de reseñas Google por sede, nombre de ficha Protocolo Lumina — Clínica Facial {Sede}, respuestas a reviews, y solo entonces nested AggregateRating. Hasta ese día, cero estrellas schema sueltas."),
        h2("Disclaimer"),
        p("Resultados varían. Evaluación previa obligatoria."),
    ]),
})
