"""Textos legibles para la interfaz gráfica."""

AVISO = (
    'Este sistema ofrece orientación general sobre la planificación de hábitos saludables. '
    'No diagnostica, no receta ni sugiere medicamentos y no sustituye '
    'la consulta con un profesional de la salud. '
    'Si cuenta con embarazo, problemas renales u alguna enfermedad diagnosticada '
    'por un experto de la salud con anterioridad, NO continúe y consulte con un médico directamente. '
)

PRIVACIDAD = 'Sus respuestas no se guardan: solo se usan durante esta consulta.'

BIENVENIDA = (
    'Le haremos algunas preguntas sobre su consumo de tabaco, alcohol y correcta hidratación. '
    'Con sus respuestas, el sistema razona con reglas basadas en recomendaciones '
    'de organismos de salud y expertos en el área de salud y le ofrece orientación para planear cambios. '
    'Tomará unos 3 minutos y puede responder con tranquilidad: no hay respuestas '
    'buenas ni malas.'
)

AYUDA_BEBIDA = (
    'Una bebida estándar equivale a unos 14 g de alcohol puro. Por ejemplo:\n\n'
    '• 1 cerveza de 355 ml (una lata o botella chica)\n'
    '• 1 copa de vino de 150 ml\n'
    '• 1 caballito de tequila, mezcal o whisky de 45 ml\n\n'
    'Un vaso grande, una caguama o un trago preparado pueden contar como '
    'más de una bebida estándar.'
)

AYUDA_AGUA = (
    'Cuente solo agua simple (no refrescos, jugos, café ni té).\n\n'
    'Referencias aproximadas:\n'
    '• 1 vaso = 250 ml\n'
    '• 1 botella chica = 500 ml\n'
    '• 1 botella de 1 litro = 1000 ml\n\n'
    'Si no lo sabe con exactitud, dé su mejor estimación de un día normal.'
)

AYUDA_AZUCARADA = (
    'Cuente como una bebida un vaso, una lata o una botella individual '
    '(unos 250 a 355 ml) de refresco, jugo, té dulce, café con azúcar o '
    'cualquier bebida endulzada.'
)

# texto de ayuda (botón "?")
AYUDAS = {
    'ingesta_agua_ml': AYUDA_AGUA,
    'bebidas_azucaradas_dia': AYUDA_AZUCARADA,
    'bebidas_en_2h': AYUDA_BEBIDA,
    'bebidas_semana': AYUDA_BEBIDA,
    'sexo': 'Se pregunta el sexo biológico porque los límites de consumo de '
            'alcohol recomendados son distintos para hombres y mujeres.',
}

# texto del enlace de ayuda (si no está, se muestra 'Ayuda')
AYUDAS_ETIQUETA = {
    'ingesta_agua_ml': '¿Cómo calcularlo?',
    'bebidas_azucaradas_dia': '¿Qué cuenta como una bebida?',
    'bebidas_en_2h': '¿Qué es una bebida estándar?',
    'bebidas_semana': '¿Qué es una bebida estándar?',
    'sexo': '¿Por qué se pregunta?',
}

# Dominio de ONTOLOGIA (título de la sección, descripción)
SECCIONES = {
    'Datos generales': ('Datos generales', 'Un dato básico para ajustar los límites de referencia.'),
    'Tabaquismo': ('Tabaco', 'Responda pensando en los últimos meses.'),
    'Alcoholismo': ('Alcohol', 'Piense en una semana típica de los últimos meses.'),
    'Hidratación': ('Hidratación', 'Piense en un día normal de los últimos meses.'),
}

# Clave de ONTOLOGIA
OPCIONES = {
    'sexo': {'M': 'Hombre', 'F': 'Mujer'},
}

# Tope máximo para las preguntas numéricas
LIMITES = {
    'cigarros_semana': 700,
    'bebidas_en_2h': 30,
    'bebidas_semana': 150,
    'peso_kg': 300,
    'ingesta_agua_ml': 10000,
    'bebidas_azucaradas_dia': 30,
}
LIMITE_DEFECTO = 1000

# Valor mínimo permitido (por defecto 0)
MINIMOS = {
    'peso_kg': 20,
}

# Unidad mostrada junto a las preguntas decimales
UNIDADES = {
    'peso_kg': 'kg',
    'ingesta_agua_ml': 'ml',
}

# Niveles visuales
NIVELES = {
    'alerta':   {'etiqueta': 'ALERTA',     'bg': '#ffffff', 'borde': '#b3261e', 'texto': '#b3261e'},
    'atencion': {'etiqueta': 'ATENCIÓN',   'bg': '#f7f7f7', 'borde': '#ececec', 'texto': '#8a6500'},
    'info':     {'etiqueta': 'SUGERENCIA', 'bg': '#f7f7f7', 'borde': '#ececec', 'texto': '#767676'},
    'ok':       {'etiqueta': 'TODO BIEN',  'bg': '#f7f7f7', 'borde': '#ececec', 'texto': '#3f7a52'},
}
ORDEN_NIVEL = {'alerta': 0, 'atencion': 1, 'info': 2}

# Objetivo de OBJETIVOS_BACKWARD texto de la recomendación
RECOMENDACIONES = {
    'Requiere_Alerta_Medica': {
        'nivel': 'alerta',
        'titulo': 'Consulte a un profesional de la salud',
        'texto': (
            'Se identificó un alto consumo de alcohol.'
            'Por lo que se recomienda consultar a un experto en el área de la salud (médico) para proporcionarle '
            'información adecuada y lograr dejar este hábito'
            'Si presenta temblor fuerte, alucinaciones o convulsiones, acuda de inmediato '
            'a un servicio de urgencias con un experto en el área de la salud para una atención oportuna.'
        ),
    },
    'Requiere_Evaluacion_Farmacologica': {
        'nivel': 'atencion',
        'titulo': 'Se recomienda una valoración con un profesional de la salud',
        'texto': (
            'Sus respuestas sugieren que podría beneficiarse de una valoración médica para '
            'revisar opciones de apoyo adecuadas para su caso. Solo un profesional puede '
            'evaluar y decidir cualquier tratamiento; este sistema no receta ni sugiere medicamentos.'
        ),
    },
    'Recomendar_Abstinencia_Total_Alcohol': {
        'nivel': 'atencion',
        'titulo': 'Lo más recomendable es evitar el alcohol, con acompañamiento profesional',
        'texto': (
            'Sus respuestas muestran indicios de dependencia al alcohol. Lo más conveniente es '
            'no consumirlo, pero suspenderlo de golpe puede ser riesgoso en algunos casos, así '
            'que se recomienda hacerlo con la orientación de un experto de la salud.'
        ),
    },
    'Aplica_Terapia_Conductual': {
        'nivel': 'info',
        'titulo': 'Considere acompañamiento psicológico o conductual',
        'texto': (
            'Como está dispuesto a hacer un cambio, la terapia conductual, la consejería o los '
            'grupos de apoyo pueden ayudarle a identificar qué situaciones disparan el hábito, '
            'construir nuevas rutinas y sostener el cambio en el tiempo.'
        ),
    },
    'Recomendar_Cesacion_Cigarro': {
        'nivel': 'info',
        'titulo': 'Plan para dejar de fumar',
        'texto': (
            'Elija una fecha para dejar de fumar, identifique las situaciones que le dan ganas '
            'de fumar y prepare alternativas para esos momentos. Avise a personas cercanas para '
            'que lo apoyen. Un profesional de la salud puede ayudarle a diseñar el plan.'
        ),
    },
    'Recomendar_Entrevista_Motivacional_Tabaco': {
        'nivel': 'info',
        'titulo': 'Explore sus motivos para cambiar',
        'texto': (
            'No pasa nada si todavía no se siente listo.'
            'Cuando decida dar el siguiente puede acudir con un profesional para orientarlo.'
        ),
    },
    'Recomendar_Agua_Entre_Bebidas': {
        'nivel': 'info',
        'titulo': 'Intercale agua entre bebidas alcohólicas',
        'texto': (
            'Tomar un vaso de agua entre una bebida alcohólica y otra, no beber con el estómago '
            'vacío y fijarse un límite antes de salir ayudan a bajar el ritmo y la cantidad de '
            'alcohol que consume.'
        ),
    },
    'Recomendar_Rehidratacion_Escalonada': {
        'nivel': 'info',
        'titulo': 'Aumente su consumo de agua poco a poco',
        'texto': (
            'Distribuya el agua a lo largo del día (por ejemplo, un vaso al despertar, uno con '
            'cada comida y otro entre comidas) y suba la cantidad de forma gradual hasta '
            'acercarse a su meta diaria. Si las señales como orina oscura, mareos o dolor de '
            'cabeza continúan aunque tome suficiente agua, consulte a un profesional de la salud. '
            'Si un profesional de la salud le indicó limitar los líquidos por una condición de salud, siga sus recomendaciones.'
        ),
    },
    'Recomendar_Ajuste_Hidratacion_Actividad': {
        'nivel': 'info',
        'titulo': 'Ajuste su consumo de agua según su actividad',
        'texto': (
            'Si hace ejercicio intenso o trabaja en lugares calurosos, su cuerpo necesita más '
            'agua de la habitual. Tome líquidos antes, durante y después de la actividad, sin '
            'esperar a sentir sed. Si un profesional de la salud le indicó limitar los líquidos por una condición de salud, siga sus indicaciones.'
        ),
    },
    'Recomendar_Sustitucion_Bebidas_Azucaradas': {
        'nivel': 'info',
        'titulo': 'Cambie poco a poco las bebidas azucaradas por agua',
        'texto': (
            'Una forma sencilla de empezar es reemplazar una bebida azucarada al día por agua '
            'simple, o por agua con rodajas de fruta y sin azúcar añadida. Así reduce el azúcar '
            'líquida y el agua se vuelve parte de su rutina.'
        ),
    },
}

SIN_RECOMENDACIONES = {
    'titulo': 'No se activaron alertas ni intervenciones prioritarias',
    'texto': 'Según sus respuestas, se recomienda mantener sus hábitos actuales.',
}

# Indicadores del resumen
INDICADORES = [
    ('riesgo_consumo_tabaco', 'Riesgo por consumo de tabaco'),
    ('total_sintomas_tabaco', 'Señales de dependencia al tabaco (de 3)'),
    ('probable_dependencia_tabaco', 'Indicios de dependencia al tabaco'),
    ('patron_binge_alcohol', 'Consumo excesivo en una sola ocasión'),
    ('exceso_semanal_alcohol', 'Consumo semanal por encima del límite'),
    ('total_sintomas_alcohol', 'Señales de dependencia al alcohol (de 3)'),
    ('probable_dependencia_alcohol', 'Indicios de dependencia al alcohol'),
    ('requerimiento_hidrico_ml', 'Meta diaria de agua (35 ml por kg)'),
    ('porcentaje_hidratacion', 'Porcentaje de la meta que cubre'),
    ('estado_hidratacion', 'Nivel de ingesta de agua'),
    ('signos_deshidratacion_activos', 'Señales de deshidratación'),
    ('nivel_azucarado', 'Consumo de bebidas azucaradas'),
]

NIVEL_TEXTO = {'ok': 'Sin señales de riesgo', 'atencion': 'Atención', 'alerta': 'Requiere atención'}
NIVEL_COLOR = {'ok': '#3f7a52', 'atencion': '#b58900', 'alerta': '#b3261e'}

_VALORES_TEXTO = {
    'Alto': 'Alto', 'Bajo_Moderado': 'Bajo o moderado', 'Nulo': 'Sin consumo',
    'Muy_Alto': 'Muy alto', 'Bajo': 'Bajo',
    'Deficiente': 'Deficiente', 'Insuficiente': 'Insuficiente',
    'Suficiente': 'Suficiente', 'Elevada': 'Elevada',
}


def nivel_indicador(clave, valor):
    """Devuelve 'ok', 'atencion', 'alerta' o None (indicador informativo, sin semáforo)."""
    if clave == 'riesgo_consumo_tabaco':
        return {'Alto': 'alerta', 'Bajo_Moderado': 'atencion'}.get(valor, 'ok')
    if clave.startswith('total_sintomas'):
        return 'alerta' if valor >= 2 else ('atencion' if valor == 1 else 'ok')
    if clave.startswith('probable_dependencia'):
        return 'alerta' if valor else 'ok'
    if clave == 'estado_hidratacion':
        return {'Deficiente': 'alerta', 'Insuficiente': 'atencion'}.get(valor, 'ok')
    if clave == 'signos_deshidratacion_activos':
        return 'atencion' if valor else 'ok'
    if clave == 'nivel_azucarado':
        return {'Alto': 'atencion', 'Muy_Alto': 'atencion'}.get(valor, 'ok')
    if clave in ('requerimiento_hidrico_ml', 'porcentaje_hidratacion'):
        return None
    return 'atencion' if valor else 'ok'


def formatear_valor(clave, valor):
    if clave == 'requerimiento_hidrico_ml':
        return f'{valor:,.0f} ml'
    if clave == 'porcentaje_hidratacion':
        return f'{valor:.0f} %'
    if isinstance(valor, bool):
        return 'Sí' if valor else 'No'
    return _VALORES_TEXTO.get(valor, str(valor))