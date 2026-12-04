ONTOLOGIA = {
    'sexo': {
        'dominio': 'Datos generales',
        'tipo': 'opcion',
        'opciones': ['M', 'F'],
        'pregunta': 'Sexo biológico (M / F): ',
        'precondiciones': [],
        'valor_por_defecto': 'M',
        'en_tamizaje_inicial': True,
    },
    'peso_kg': {
        'dominio': 'Datos generales',
        'tipo': 'float',
        'pregunta': 'Peso actual en kg: ',
        'precondiciones': [],
        'valor_por_defecto': 70.0,
        'minimo': 20.0,
        'maximo': 300.0,
        'en_tamizaje_inicial': True,
    },

    # Tabaquismo
    'fuma_tabaco': {
        'dominio': 'Tabaquismo',
        'tipo': 'bool',
        'pregunta': '¿Fuma cigarros o consume tabaco actualmente? (s/n): ',
        'precondiciones': [],
        'valor_por_defecto': False,
        'en_tamizaje_inicial': True,
    },
    'cigarros_semana': {
        'dominio': 'Tabaquismo',
        'tipo': 'int',
        'pregunta': '¿Cuántos cigarros fuma a la semana en promedio?: ',
        'precondiciones': [
            {'tipo': 'comparacion', 'hecho': 'fuma_tabaco', 'operador': '==', 'valor': True}
        ],
        'valor_por_defecto': 0,
        'minimo': 0,
        'maximo': 700,
        'en_tamizaje_inicial': True,
    },
    'tabaco_ansia_intensa': {
        'dominio': 'Tabaquismo',
        'tipo': 'bool',
        'pregunta': '¿Siente necesidad urgente de fumar en la primera hora al despertar? (s/n): ',
        'precondiciones': [
            {'tipo': 'comparacion', 'hecho': 'fuma_tabaco', 'operador': '==', 'valor': True}
        ],
        'valor_por_defecto': False,
        'en_tamizaje_inicial': True,
    },
    'tabaco_abstinencia': {
        'dominio': 'Tabaquismo',
        'tipo': 'bool',
        'pregunta': '¿Siente irritabilidad o ansiedad si pasa varias horas sin fumar? (s/n): ',
        'precondiciones': [
            {'tipo': 'comparacion', 'hecho': 'fuma_tabaco', 'operador': '==', 'valor': True}
        ],
        'valor_por_defecto': False,
        'en_tamizaje_inicial': True,
    },
    'tabaco_fallo_reducir': {
        'dominio': 'Tabaquismo',
        'tipo': 'bool',
        'pregunta': '¿Ha intentado dejar o reducir el cigarro sin éxito? (s/n): ',
        'precondiciones': [
            {'tipo': 'comparacion', 'hecho': 'fuma_tabaco', 'operador': '==', 'valor': True}
        ],
        'valor_por_defecto': False,
        'en_tamizaje_inicial': True,
    },
    'motivacion_cambio_tabaco': {
        'dominio': 'Tabaquismo',
        'tipo': 'bool',
        'pregunta': '¿Está dispuesto a iniciar un plan para dejar de fumar en los próximos 30 días? (s/n): ',
        'precondiciones': [
            {'tipo': 'comparacion', 'hecho': 'fuma_tabaco', 'operador': '==', 'valor': True}
        ],
        'valor_por_defecto': False,
        'en_tamizaje_inicial': False,
    },

    # Alcoholismo
    'consume_alcohol': {
        'dominio': 'Alcoholismo',
        'tipo': 'bool',
        'pregunta': '¿Consume bebidas alcohólicas actualmente? (s/n): ',
        'precondiciones': [],
        'valor_por_defecto': False,
        'en_tamizaje_inicial': True,
    },
    'bebidas_en_2h': {
        'dominio': 'Alcoholismo',
        'tipo': 'int',
        'pregunta': 'Máximo de bebidas estándar consumidas en 2 horas o menos: ',
        'precondiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True}
        ],
        'valor_por_defecto': 0,
        'minimo': 0,
        'maximo': 30,
        'en_tamizaje_inicial': True,
    },
    'bebidas_semana': {
        'dominio': 'Alcoholismo',
        'tipo': 'int',
        'pregunta': 'Total de bebidas estándar por semana: ',
        'precondiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True}
        ],
        'valor_por_defecto': 0,
        'minimo': 0,
        'maximo': 150,
        'en_tamizaje_inicial': True,
    },
    'alcohol_perdida_control': {
        'dominio': 'Alcoholismo',
        'tipo': 'bool',
        'pregunta': '¿Suele beber más cantidad o más tiempo de lo que planeaba? (s/n): ',
        'precondiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True}
        ],
        'valor_por_defecto': False,
        'en_tamizaje_inicial': True,
    },
    'alcohol_tolerancia_abstinencia': {
        'dominio': 'Alcoholismo',
        'tipo': 'bool',
        'pregunta': '¿Necesita beber más para sentir el mismo efecto o presenta temblor/sudoración al dejarlo? (s/n): ',
        'precondiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True}
        ],
        'valor_por_defecto': False,
        'en_tamizaje_inicial': True,
    },
    'alcohol_descuido_actividades': {
        'dominio': 'Alcoholismo',
        'tipo': 'bool',
        'pregunta': '¿Ha descuidado trabajo, estudios o familia por beber? (s/n): ',
        'precondiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True}
        ],
        'valor_por_defecto': False,
        'en_tamizaje_inicial': True,
    },
    'antecedentes_abstinencia_severa': {
        'dominio': 'Alcoholismo',
        'tipo': 'bool',
        'pregunta': '¿A presentado síntomas temblores en sus manos, alucionaciones, convulsiones o palpitaciones al momento de dejar de consumir alcohol? (s/n): ',
        'precondiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True}
        ],
        'valor_por_defecto': False,
        'en_tamizaje_inicial': False,
    },
    'motivacion_cambio_alcohol': {
        'dominio': 'Alcoholismo',
        'tipo': 'bool',
        'pregunta': '¿Está dispuesto a reducir o cambiar su consumo de alcohol? (s/n): ',
        'precondiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True}
        ],
        'valor_por_defecto': False,
        'en_tamizaje_inicial': False,
    },

    # Hidratación
    'ingesta_agua_ml': {
        'dominio': 'Hidratación',
        'tipo': 'float',
        'pregunta': 'Mililitros de agua simple al día en promedio (ej. 1500): ',
        'precondiciones': [],
        'valor_por_defecto': 1500.0,
        'minimo': 0.0,
        'maximo': 10000.0,
        'en_tamizaje_inicial': True,
    },
    'orina_oscura': {
        'dominio': 'Hidratación',
        'tipo': 'bool',
        'pregunta': '¿Tiene orina de color amarillo oscuro o va muy poco al baño? (s/n): ',
        'precondiciones': [],
        'valor_por_defecto': False,
        'en_tamizaje_inicial': True,
    },
    'boca_seca_fatiga': {
        'dominio': 'Hidratación',
        'tipo': 'bool',
        'pregunta': '¿Siente sed constante, boca seca o cansancio sin motivo claro? (s/n): ',
        'precondiciones': [],
        'valor_por_defecto': False,
        'en_tamizaje_inicial': True,
    },
    'mareos_cefalea': {
        'dominio': 'Hidratación',
        'tipo': 'bool',
        'pregunta': '¿Presenta mareos al levantarse o dolores de cabeza frecuentes? (s/n): ',
        'precondiciones': [],
        'valor_por_defecto': False,
        'en_tamizaje_inicial': True,
    },
    'bebidas_azucaradas_dia': {
        'dominio': 'Hidratación',
        'tipo': 'int',
        'pregunta': '¿Cuántas bebidas azucaradas (refrescos, jugos, tés dulces) toma al día?: ',
        'precondiciones': [],
        'valor_por_defecto': 0,
        'minimo': 0,
        'maximo': 30,
        'en_tamizaje_inicial': True,
    },
    'actividad_fisica_intensa': {
        'dominio': 'Hidratación',
        'tipo': 'bool',
        'pregunta': '¿Hace ejercicio intenso o trabaja en lugares muy calurosos? (s/n): ',
        'precondiciones': [
            {'tipo': 'comparacion', 'hecho': 'estado_hidratacion', 'operador': '!=', 'valor': 'Elevada'}
        ],
        'valor_por_defecto': False,
        'en_tamizaje_inicial': False,
    },
}


OBJETIVOS_BACKWARD = [
    'Requiere_Alerta_Medica',
    'Requiere_Evaluacion_Farmacologica',
    'Aplica_Terapia_Conductual',
    'Recomendar_Cesacion_Cigarro',
    'Recomendar_Entrevista_Motivacional_Tabaco',
    'Recomendar_Agua_Entre_Bebidas',
    'Recomendar_Abstinencia_Total_Alcohol',
    'Recomendar_Rehidratacion_Escalonada',
    'Recomendar_Ajuste_Hidratacion_Actividad',
    'Recomendar_Sustitucion_Bebidas_Azucaradas',
]