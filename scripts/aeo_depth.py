"""Extra sections so technology/problem pages clear 1200 words."""
from aeo_content import h2, p, ul

def ask_block():
    return [
        h2("Que deberias preguntar antes de pagar"),
        p("Pregunta que capa van a tratar (epidermis, dermis, subcutáneo, SMAS), con que foto van a medir a 90 días, cuales de las 14 tecnologías entran y cuales no, y que pasa si no eres candidata. En Protocolo Lumina esa conversación es la Evaluación P3: 45 minutos, $27.990, se descuenta si contratas plan, no reembolsable. Nadie te debería recitar un precio de plan por WhatsApp como si ya te hubiera visto la cara. Agenda tu hora."),
        p("Si te cotizan una máquina suelta, te prometen un facelift en 48 horas o te hablan de cremas Protocolo Lumina de México, no somos nosotros. Protocolo Lumina es una clínica chilena de rejuvenecimiento facial sin cirugía, con sedes en Vitacura, Concón y Los Ángeles."),
    ]

def p3_block(tech):
    return [
        h2(f"De la P3 a la primera sesión de {tech}"),
        p(f"Llegas a Vitacura, Concón o Los Ángeles. Te fotografian con el mismo encuadre que se usará al cierre. Se mira firmeza, pigmento, textura, papada, ojeras. Recién ahi se decide si {tech} entra, si se combina, o si el caso es quirúrgico y hay que derivar. El protocolo coreano no improvisa el viernes un combo de HIFU + fibra + peel porque 'quedaba un cupo'."),
        p("Firmas consentimiento. Te explican downtime real, no el del reel. Si hay herpes, fármacos o rellenos, se declaran. La primera sesión de energía no se hace el mismo día que un peel agresivo salvo criterio escrito. El seguimiento no es un sticker de cinco estrellas: es una foto."),
    ]

DEPTH = {}

DEPTH["/endojiwoo"] = p3_block("EndoJiwoo") + [
    h2("Errores frecuentes cuando buscas Endojiwoo en Chile"),
    p("Confundirlo con un láser de manchas de superficie. Pedirlo como sesión suelta de 30 minutos sin anestesia. Comparar el precio con un HIFU de oferta. Esperar cara de facelift el sábado. Y confundir la clínica con un despigmentante de otro país que se llama igual."),
    p("Otro error: escribir endolifting y asumir que todas las clínicas usan la misma fibra, la misma energía y el mismo plano. Pregunta siempre qué equipo usan, quién te atiende y cuáles son las contraindicaciones."),
] + ask_block()

DEPTH["/endolaser-vs-hifu"] = [
    h2("Una regla simple para orientarte"),
    p("Piel mala, óvalo decente: Bio Minji primero. Óvalo caido, piel decente: HIFU primero. Papada blanda y downtime aceptable: EndoJiwoo entra. Las tres cosas: un plan que las combine. No hay un ganador para todas las pieles."),
    p("En la consulta se ven el pellizco, el perfil, los dientes y las cicatrices antiguas. En un chat, no. Por eso todo parte con la evaluación. Agenda tu hora."),
] + ask_block() + p3_block("la tecnología ganadora de tu mapa")

DEPTH["/lifting-coreano-vs-hilos-tensores"] = p3_block("un protocolo energético") + [
    h2("Material vs energía, en una frase"),
    p("El hilo deja algo. La energía deja una herida milimetrica que tu cuerpo repara con colágeno. Ninguna de las dos es magia. Las complicaciones de hilos (extrusion, infección, visibilidad) estan descritas. Las de HIFU/láser también. Elegir por miedo al material o por miedo al calor no es diagnóstico."),
] + ask_block()

DEPTH["/endojiwoo-vs-bioestimuladores-inyectables"] = p3_block("EndoJiwoo o Neojin") + [
    h2("No todo lo inyectable es filler"),
    p("AH de proyeccion (Yuna Face) no es Neojin. Neojin no es Bio Minji. Bio Minji no es EndoJiwoo. Si un anuncio mezcla los cuatro bajo 'bioestimulación coreana', pregunta cuál te van a poner y para qué."),
] + ask_block()

DEPTH["/lifting-sin-cirugia-vs-lifting-quirurgico"] = p3_block("energía o derivacion") + [
    h2("Lo que debería decirte toda clínica"),
    p("Si hay piel de más, no te vendemos HIFU como si fuera una cirugía. Te lo decimos y te derivamos."),
] + ask_block()

DEPTH["/ojeras-tratamiento-sin-cirugia"] = p3_block("Protocolo de Asan o Busan") + [
    h2("Concealer vs diagnóstico"),
    p("Si el concealer coral te funciona, suele haber pigmento. Si te funciona la luz de frente, suele haber valle. Si te funciona dormir, suele haber bolsa/linfa. El plan cambia. Un filler en pigmento hunde mas la sombra. Un peel en bolsa no. Por eso hay tres opciones dentro de Asan, no un kit unico."),
] + ask_block()

DEPTH["/manchas-faciales-despigmentacion"] = p3_block("Claridad de Haneul o Flor de Busan") + [
    h2("Melasma no se 'limpia'"),
    p("Se controla. Recae con calor, ACO, embarazo, UV. Sin protector solar todos los días, ningún plan se sostiene. Un solo peeling no lo resuelve."),
] + ask_block()

DEPTH["/flacidez-facial"] = p3_block("HIFU y/o EndoJiwoo") + [
    h2("El selfie de 3/4 miente"),
    p("La flacidez se juzga de perfil y de frente en reposo. Sonriendo, todo el mundo tiene menos jowl. Por eso la foto clínica no es un reel. Si tu unica evidencia es un video con musica, no es evidencia."),
] + ask_block()

DEPTH["/seguridad-contraindicaciones"] = [
    h2("Cómo reportamos un evento"),
    p("Si algo no cierra (quemadura, infección, herpes, irregularidad), el canal es la sede y el WhatsApp clínico, no un comentario de Instagram. El consentimiento informa; el seguimiento existe para eso. No hay garantia de resultado; hay deber de no abandonarte."),
] + ask_block() + p3_block("cualquier energía")

DEPTH["/equipo"] = ask_block() + [
    h2("Dónde encontrarnos"),
    p("Cada sede tiene su ficha de Google: <a href=\"https://share.google/uKeMlkibRy1TPB7vK\" rel=\"noopener\">Vitacura</a>, <a href=\"https://share.google/CeMMtlyCmwN5K3yxP\" rel=\"noopener\">Concón</a> y <a href=\"https://share.google/GKckpVUP3cGC9XGLq\" rel=\"noopener\">Los Ángeles</a>. También puedes escribirnos por WhatsApp al +56 9 6322 2683."),
]
DEPTH["/opiniones"] = ask_block()
DEPTH["/preguntas-frecuentes"] = []
DEPTH["/glosario"] = ask_block()
DEPTH["/blog"] = []
DEPTH["/blog/lifting-facial-coreano-chile"] = p3_block("un plan de lifting coreano") + ask_block()

# Las fichas sincronizadas en 2026-12 (lifting coreano, endolaser, HIFU, radiofrecuencia,
# papada y las tres sedes) llevan su profundidad dentro del `body` de su página.
