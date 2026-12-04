BASE_REGLAS = [
    # Tabaquismo 
    {
        'id': 'R1',
        'nombre': 'Conteo de síntomas de dependencia de tabaco',
        'dominio': 'Tabaquismo',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'fuma_tabaco', 'operador': '==', 'valor': True},
            {'tipo': 'existe', 'hecho': 'tabaco_ansia_intensa'},
            {'tipo': 'existe', 'hecho': 'tabaco_abstinencia'},
            {'tipo': 'existe', 'hecho': 'tabaco_fallo_reducir'},
        ],
        'conclusiones': [
            {
                'tipo': 'calculo',
                'hecho': 'total_sintomas_tabaco',
                'funcion': 'contar_sintomas_tabaco',
                'argumentos': ['tabaco_ansia_intensa', 'tabaco_abstinencia', 'tabaco_fallo_reducir'],
            }
        ],
        'justificacion': 'Suma los síntomas positivos de dependencia al tabaco.',
    },
    {
        'id': 'R2',
        'nombre': 'Riesgo alto por consumo semanal de cigarros',
        'dominio': 'Tabaquismo',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'fuma_tabaco', 'operador': '==', 'valor': True},
            {
                'tipo': 'funcion_dominio',
                'funcion': 'riesgo_alto_cigarros',
                'argumentos': ['cigarros_semana'],
                'operador': '==',
                'esperado': True,
            },
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'riesgo_consumo_tabaco', 'valor': 'Alto'}
        ],
        'justificacion': 'Consume más de 3 cigarros a la semana.',
    },
    {
        'id': 'R3',
        'nombre': 'Riesgo bajo o moderado de consumo de tabaco',
        'dominio': 'Tabaquismo',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'fuma_tabaco', 'operador': '==', 'valor': True},
            {
                'tipo': 'funcion_dominio',
                'funcion': 'riesgo_alto_cigarros',
                'argumentos': ['cigarros_semana'],
                'operador': '==',
                'esperado': False,
            },
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'riesgo_consumo_tabaco', 'valor': 'Bajo_Moderado'}
        ],
        'justificacion': 'Fumador activo con 3 o menos cigarros a la semana.',
    },
    {
        'id': 'R4',
        'nombre': 'No fumador activo',
        'dominio': 'Tabaquismo',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'fuma_tabaco', 'operador': '==', 'valor': False},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'riesgo_consumo_tabaco', 'valor': 'Nulo'},
            {'tipo': 'asignacion', 'hecho': 'probable_dependencia_tabaco', 'valor': False},
            {'tipo': 'asignacion', 'hecho': 'total_sintomas_tabaco', 'valor': 0},
        ],
        'justificacion': 'No consume tabaco actualmente.',
    },
    {
        'id': 'R5',
        'nombre': 'Probable dependencia de tabaco',
        'dominio': 'Tabaquismo',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'fuma_tabaco', 'operador': '==', 'valor': True},
            {
                'tipo': 'funcion_dominio',
                'funcion': 'dependencia_tabaco',
                'argumentos': ['total_sintomas_tabaco'],
                'operador': '==',
                'esperado': True,
            },
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'probable_dependencia_tabaco', 'valor': True}
        ],
        'justificacion': 'Cumple 2 o más criterios de dependencia a la nicotina.',
    },
    {
        'id': 'R6',
        'nombre': 'Sin dependencia establecida de tabaco',
        'dominio': 'Tabaquismo',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'fuma_tabaco', 'operador': '==', 'valor': True},
            {
                'tipo': 'funcion_dominio',
                'funcion': 'dependencia_tabaco',
                'argumentos': ['total_sintomas_tabaco'],
                'operador': '==',
                'esperado': False,
            },
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'probable_dependencia_tabaco', 'valor': False}
        ],
        'justificacion': 'Presenta menos de 2 criterios de dependencia.',
    },

    # Alcoholismo 
    {
        'id': 'R7',
        'nombre': 'Conteo de síntomas de dependencia de alcohol',
        'dominio': 'Alcoholismo',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True},
            {'tipo': 'existe', 'hecho': 'alcohol_perdida_control'},
            {'tipo': 'existe', 'hecho': 'alcohol_tolerancia_abstinencia'},
            {'tipo': 'existe', 'hecho': 'alcohol_descuido_actividades'},
        ],
        'conclusiones': [
            {
                'tipo': 'calculo',
                'hecho': 'total_sintomas_alcohol',
                'funcion': 'contar_sintomas_alcohol',
                'argumentos': [
                    'alcohol_perdida_control',
                    'alcohol_tolerancia_abstinencia',
                    'alcohol_descuido_actividades',
                ],
            }
        ],
        'justificacion': 'Suma los criterios positivos de dependencia al alcohol.',
    },
    {
        'id': 'R8',
        'nombre': 'Sin consumo de alcohol',
        'dominio': 'Alcoholismo',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': False},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'patron_binge_alcohol', 'valor': False},
            {'tipo': 'asignacion', 'hecho': 'exceso_semanal_alcohol', 'valor': False},
            {'tipo': 'asignacion', 'hecho': 'probable_dependencia_alcohol', 'valor': False},
            {'tipo': 'asignacion', 'hecho': 'consumo_riesgoso_alcohol', 'valor': False},
            {'tipo': 'asignacion', 'hecho': 'total_sintomas_alcohol', 'valor': 0},
        ],
        'justificacion': 'No consume bebidas alcohólicas actualmente.',
    },
    {
        'id': 'R9',
        'nombre': 'Patrón de atracón (binge) en hombre',
        'dominio': 'Alcoholismo',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'sexo', 'operador': '==', 'valor': 'M'},
            {
                'tipo': 'funcion_dominio',
                'funcion': 'binge_hombre',
                'argumentos': ['bebidas_en_2h'],
                'operador': '==',
                'esperado': True,
            },
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'patron_binge_alcohol', 'valor': True}
        ],
        'justificacion': 'Consume 5 o más bebidas en 2 horas o menos (umbral masculino).',
    },
    {
        'id': 'R10',
        'nombre': 'Patrón de atracón (binge) en mujer',
        'dominio': 'Alcoholismo',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'sexo', 'operador': '==', 'valor': 'F'},
            {
                'tipo': 'funcion_dominio',
                'funcion': 'binge_mujer',
                'argumentos': ['bebidas_en_2h'],
                'operador': '==',
                'esperado': True,
            },
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'patron_binge_alcohol', 'valor': True}
        ],
        'justificacion': 'Consume 4 o más bebidas en 2 horas o menos (umbral femenino).',
    },
    {
        'id': 'R11',
        'nombre': 'Sin patrón de atracón en hombre consumidor activo',
        'dominio': 'Alcoholismo',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'sexo', 'operador': '==', 'valor': 'M'},
            {
                'tipo': 'funcion_dominio',
                'funcion': 'binge_hombre',
                'argumentos': ['bebidas_en_2h'],
                'operador': '==',
                'esperado': False,
            },
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'patron_binge_alcohol', 'valor': False}
        ],
        'justificacion': 'No alcanza el umbral masculino de atracón en 2 horas.',
    },
    {
        'id': 'R12',
        'nombre': 'Sin patrón de atracón en mujer consumidora activa',
        'dominio': 'Alcoholismo',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'sexo', 'operador': '==', 'valor': 'F'},
            {
                'tipo': 'funcion_dominio',
                'funcion': 'binge_mujer',
                'argumentos': ['bebidas_en_2h'],
                'operador': '==',
                'esperado': False,
            },
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'patron_binge_alcohol', 'valor': False}
        ],
        'justificacion': 'No alcanza el umbral femenino de atracón en 2 horas.',
    },
    {
        'id': 'R13',
        'nombre': 'Exceso semanal de alcohol en hombre',
        'dominio': 'Alcoholismo',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'sexo', 'operador': '==', 'valor': 'M'},
            {
                'tipo': 'funcion_dominio',
                'funcion': 'exceso_semanal_hombre',
                'argumentos': ['bebidas_semana'],
                'operador': '==',
                'esperado': True,
            },
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'exceso_semanal_alcohol', 'valor': True}
        ],
        'justificacion': 'Supera las 14 bebidas por semana en hombres.',
    },
    {
        'id': 'R14',
        'nombre': 'Exceso semanal de alcohol en mujer',
        'dominio': 'Alcoholismo',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'sexo', 'operador': '==', 'valor': 'F'},
            {
                'tipo': 'funcion_dominio',
                'funcion': 'exceso_semanal_mujer',
                'argumentos': ['bebidas_semana'],
                'operador': '==',
                'esperado': True,
            },
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'exceso_semanal_alcohol', 'valor': True}
        ],
        'justificacion': 'Supera las 7 bebidas por semana en mujeres.',
    },
    {
        'id': 'R15',
        'nombre': 'Probable dependencia de alcohol',
        'dominio': 'Alcoholismo',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True},
            {
                'tipo': 'funcion_dominio',
                'funcion': 'dependencia_alcohol',
                'argumentos': ['total_sintomas_alcohol'],
                'operador': '==',
                'esperado': True,
            },
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'probable_dependencia_alcohol', 'valor': True}
        ],
        'justificacion': 'Cumple 2 o más criterios de dependencia al alcohol.',
    },
    {
        'id': 'R16',
        'nombre': 'Consumo riesgoso de alcohol por patrón de atracón',
        'dominio': 'Alcoholismo',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'patron_binge_alcohol', 'operador': '==', 'valor': True},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'consumo_riesgoso_alcohol', 'valor': True}
        ],
        'justificacion': 'Presenta patrón de atracón en el consumo de alcohol.',
    },
    {
        'id': 'R17',
        'nombre': 'Consumo riesgoso de alcohol por exceso semanal',
        'dominio': 'Alcoholismo',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'exceso_semanal_alcohol', 'operador': '==', 'valor': True},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'consumo_riesgoso_alcohol', 'valor': True}
        ],
        'justificacion': 'Supera el límite semanal recomendado de alcohol.',
    },
    {
        'id': 'R18',
        'nombre': 'Consumo riesgoso de alcohol por probable dependencia',
        'dominio': 'Alcoholismo',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'probable_dependencia_alcohol', 'operador': '==', 'valor': True},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'consumo_riesgoso_alcohol', 'valor': True}
        ],
        'justificacion': 'Presenta criterios de probable dependencia al alcohol.',
    },

    # Hidratación 
    {
        'id': 'R19',
        'nombre': 'Cálculo de requerimiento hídrico y porcentaje de ingesta',
        'dominio': 'Hidratación',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'peso_kg', 'operador': '>', 'valor': 0},
            {'tipo': 'comparacion', 'hecho': 'ingesta_agua_ml', 'operador': '>=', 'valor': 0},
        ],
        'conclusiones': [
            {
                'tipo': 'calculo',
                'hecho': 'requerimiento_hidrico_ml',
                'funcion': 'requerimiento_hidrico',
                'argumentos': ['peso_kg'],
            },
            {
                'tipo': 'calculo',
                'hecho': 'porcentaje_hidratacion',
                'funcion': 'porcentaje_ingesta',
                'argumentos': ['ingesta_agua_ml', 'peso_kg'],
            },
        ],
        'justificacion': 'Calcula la meta diaria de agua (35 ml/kg) y el porcentaje cubierto.',
    },
    {
        'id': 'R20',
        'nombre': 'Clasificación del estado de hidratación',
        'dominio': 'Hidratación',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'existe', 'hecho': 'porcentaje_hidratacion'},
        ],
        'conclusiones': [
            {
                'tipo': 'calculo',
                'hecho': 'estado_hidratacion',
                'funcion': 'clasificar_hidratacion',
                'argumentos': ['porcentaje_hidratacion'],
            }
        ],
        'justificacion': 'Clasifica en Deficiente (<50%), Insuficiente (50-79%), Suficiente (80-130%) o Elevada (>130%).',
    },
    {
        'id': 'R21',
        'nombre': 'Signos activos de deshidratación por múltiples síntomas',
        'dominio': 'Hidratación',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'existe', 'hecho': 'orina_oscura'},
            {'tipo': 'existe', 'hecho': 'boca_seca_fatiga'},
            {'tipo': 'existe', 'hecho': 'mareos_cefalea'},
            {'tipo': 'existe', 'hecho': 'estado_hidratacion'},
            {
                'tipo': 'funcion_dominio',
                'funcion': 'contar_signos_deshidratacion',
                'argumentos': ['orina_oscura', 'boca_seca_fatiga', 'mareos_cefalea'],
                'operador': '>=',
                'esperado': 2,
            },
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'signos_deshidratacion_activos', 'valor': True},
        ],
        'justificacion': 'Presenta 2 o más signos clínicos de deshidratación.',
    },
    {
        'id': 'R22',
        'nombre': 'Signos activos de deshidratación por ingesta deficiente y síntoma',
        'dominio': 'Hidratación',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'existe', 'hecho': 'orina_oscura'},
            {'tipo': 'existe', 'hecho': 'boca_seca_fatiga'},
            {'tipo': 'existe', 'hecho': 'mareos_cefalea'},
            {'tipo': 'comparacion', 'hecho': 'estado_hidratacion', 'operador': '==', 'valor': 'Deficiente'},
            {
                'tipo': 'funcion_dominio',
                'funcion': 'contar_signos_deshidratacion',
                'argumentos': ['orina_oscura', 'boca_seca_fatiga', 'mareos_cefalea'],
                'operador': '==',
                'esperado': 1,
            },
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'signos_deshidratacion_activos', 'valor': True},
        ],
        'justificacion': 'Ingesta de agua deficiente (<50%) acompañada de 1 signo de deshidratación.',
    },
    {
        'id': 'R23',
        'nombre': 'Sin signos relevantes de deshidratación (1 signo aislado sin déficit severo)',
        'dominio': 'Hidratación',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'existe', 'hecho': 'orina_oscura'},
            {'tipo': 'existe', 'hecho': 'boca_seca_fatiga'},
            {'tipo': 'existe', 'hecho': 'mareos_cefalea'},
            {'tipo': 'existe', 'hecho': 'estado_hidratacion'},
            {
                'tipo': 'funcion_dominio',
                'funcion': 'contar_signos_deshidratacion',
                'argumentos': ['orina_oscura', 'boca_seca_fatiga', 'mareos_cefalea'],
                'operador': '==',
                'esperado': 1,
            },
            {'tipo': 'comparacion', 'hecho': 'estado_hidratacion', 'operador': '!=', 'valor': 'Deficiente'},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'signos_deshidratacion_activos', 'valor': False},
        ],
        'justificacion': 'Presenta solo 1 signo clínico aislado y sin ingesta deficiente.',
    },
    {
        'id': 'R24',
        'nombre': 'Sin signos clínicos de deshidratación',
        'dominio': 'Hidratación',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'existe', 'hecho': 'orina_oscura'},
            {'tipo': 'existe', 'hecho': 'boca_seca_fatiga'},
            {'tipo': 'existe', 'hecho': 'mareos_cefalea'},
            {'tipo': 'existe', 'hecho': 'estado_hidratacion'},
            {
                'tipo': 'funcion_dominio',
                'funcion': 'contar_signos_deshidratacion',
                'argumentos': ['orina_oscura', 'boca_seca_fatiga', 'mareos_cefalea'],
                'operador': '==',
                'esperado': 0,
            },
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'signos_deshidratacion_activos', 'valor': False},
        ],
        'justificacion': 'No presenta signos clínicos de deshidratación.',
    },
    {
        'id': 'R25',
        'nombre': 'Consumo muy alto de bebidas azucaradas',
        'dominio': 'Hidratación',
        'modo': 'forward',
        'condiciones': [
            {
                'tipo': 'funcion_dominio',
                'funcion': 'azucarado_muy_alto',
                'argumentos': ['bebidas_azucaradas_dia'],
                'operador': '==',
                'esperado': True,
            },
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'nivel_azucarado', 'valor': 'Muy_Alto'}
        ],
        'justificacion': 'Consume 2 o más bebidas azucaradas al día.',
    },
    {
        'id': 'R26',
        'nombre': 'Consumo alto de bebidas azucaradas',
        'dominio': 'Hidratación',
        'modo': 'forward',
        'condiciones': [
            {
                'tipo': 'funcion_dominio',
                'funcion': 'azucarado_alto',
                'argumentos': ['bebidas_azucaradas_dia'],
                'operador': '==',
                'esperado': True,
            },
            {
                'tipo': 'funcion_dominio',
                'funcion': 'azucarado_muy_alto',
                'argumentos': ['bebidas_azucaradas_dia'],
                'operador': '==',
                'esperado': False,
            },
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'nivel_azucarado', 'valor': 'Alto'}
        ],
        'justificacion': 'Consume 1 bebida azucarada al día.',
    },
    {
        'id': 'R27',
        'nombre': 'Consumo bajo o nulo de bebidas azucaradas',
        'dominio': 'Hidratación',
        'modo': 'forward',
        'condiciones': [
            {
                'tipo': 'funcion_dominio',
                'funcion': 'azucarado_alto',
                'argumentos': ['bebidas_azucaradas_dia'],
                'operador': '==',
                'esperado': False,
            },
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'nivel_azucarado', 'valor': 'Bajo'}
        ],
        'justificacion': 'Consume menos de 1 bebida azucarada al día.',
    },

    # Recomendaciones y alertas (Backward)
    {
        'id': 'R28',
        'nombre': 'Alerta médica por abstinencia severa de alcohol',
        'dominio': 'Alerta',
        'modo': 'backward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'probable_dependencia_alcohol', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'antecedentes_abstinencia_severa', 'operador': '==', 'valor': True},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'Requiere_Alerta_Medica', 'valor': True}
        ],
        'justificacion': 'Dependencia al alcohol con antecedentes de abstinencia severa.',
    },
    {
        'id': 'R29',
        'nombre': 'Evaluación farmacológica para tabaquismo',
        'dominio': 'Tabaquismo',
        'modo': 'backward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'probable_dependencia_tabaco', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'riesgo_consumo_tabaco', 'operador': '==', 'valor': 'Alto'},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'Requiere_Evaluacion_Farmacologica', 'valor': True}
        ],
        'justificacion': 'Dependencia y consumo alto de tabaco.',
    },
    {
        'id': 'R30',
        'nombre': 'Evaluación farmacológica para alcoholismo',
        'dominio': 'Alcoholismo',
        'modo': 'backward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'probable_dependencia_alcohol', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'consumo_riesgoso_alcohol', 'operador': '==', 'valor': True},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'Requiere_Evaluacion_Farmacologica', 'valor': True}
        ],
        'justificacion': 'Dependencia activa de alcohol que requiere valoración médica.',
    },
    {
        'id': 'R31',
        'nombre': 'Terapia conductual para tabaquismo por dependencia',
        'dominio': 'Tabaquismo',
        'modo': 'backward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'fuma_tabaco', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'probable_dependencia_tabaco', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'motivacion_cambio_tabaco', 'operador': '==', 'valor': True},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'Aplica_Terapia_Conductual', 'valor': True}
        ],
        'justificacion': 'Fumador con dependencia dispuesto al cambio.',
    },
    {
        'id': 'R32',
        'nombre': 'Terapia conductual para tabaquismo por riesgo alto',
        'dominio': 'Tabaquismo',
        'modo': 'backward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'fuma_tabaco', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'riesgo_consumo_tabaco', 'operador': '==', 'valor': 'Alto'},
            {'tipo': 'comparacion', 'hecho': 'motivacion_cambio_tabaco', 'operador': '==', 'valor': True},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'Aplica_Terapia_Conductual', 'valor': True}
        ],
        'justificacion': 'Fumador de riesgo alto dispuesto al cambio.',
    },
    {
        'id': 'R33',
        'nombre': 'Terapia conductual para alcoholismo',
        'dominio': 'Alcoholismo',
        'modo': 'backward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'consumo_riesgoso_alcohol', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'motivacion_cambio_alcohol', 'operador': '==', 'valor': True},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'Aplica_Terapia_Conductual', 'valor': True}
        ],
        'justificacion': 'Consumo riesgoso de alcohol con disposición para cambiar el hábito.',
    },
    {
        'id': 'R34',
        'nombre': 'Recomendación de plan de cesación de cigarro (riesgo alto)',
        'dominio': 'Tabaquismo',
        'modo': 'backward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'fuma_tabaco', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'riesgo_consumo_tabaco', 'operador': '==', 'valor': 'Alto'},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'Recomendar_Cesacion_Cigarro', 'valor': True}
        ],
        'justificacion': 'Fumador activo con riesgo alto: se recomienda plan para dejar el tabaco.',
    },
    {
        'id': 'R35',
        'nombre': 'Recomendación de plan de cesación de cigarro (riesgo bajo o moderado)',
        'dominio': 'Tabaquismo',
        'modo': 'backward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'fuma_tabaco', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'riesgo_consumo_tabaco', 'operador': '==', 'valor': 'Bajo_Moderado'},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'Recomendar_Cesacion_Cigarro', 'valor': True}
        ],
        'justificacion': 'Fumador activo con riesgo bajo o moderado: se recomienda plan para dejar el tabaco.',
    },
    {
        'id': 'R36',
        'nombre': 'Recomendación de intervención motivacional en tabaco',
        'dominio': 'Tabaquismo',
        'modo': 'backward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'fuma_tabaco', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'motivacion_cambio_tabaco', 'operador': '==', 'valor': False},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'Recomendar_Entrevista_Motivacional_Tabaco', 'valor': True}
        ],
        'justificacion': 'Fumador que aún no está listo para dejar de fumar.',
    },
    {
        'id': 'R37',
        'nombre': 'Recomendación de intercalar agua entre bebidas por atracón',
        'dominio': 'Alcoholismo',
        'modo': 'backward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'patron_binge_alcohol', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'probable_dependencia_alcohol', 'operador': '==', 'valor': False},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'Recomendar_Agua_Entre_Bebidas', 'valor': True}
        ],
        'justificacion': 'Consumo en atracón sin dependencia.',
    },
    {
        'id': 'R38',
        'nombre': 'Recomendación de intercalar agua entre bebidas por exceso semanal',
        'dominio': 'Alcoholismo',
        'modo': 'backward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'exceso_semanal_alcohol', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'probable_dependencia_alcohol', 'operador': '==', 'valor': False},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'Recomendar_Agua_Entre_Bebidas', 'valor': True}
        ],
        'justificacion': 'Consumo semanal excesivo sin dependencia.',
    },
    {
        'id': 'R39',
        'nombre': 'Recomendación de abstinencia total de alcohol',
        'dominio': 'Alcoholismo',
        'modo': 'backward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'probable_dependencia_alcohol', 'operador': '==', 'valor': True},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'Recomendar_Abstinencia_Total_Alcohol', 'valor': True}
        ],
        'justificacion': 'Probable dependencia de alcohol.',
    },
    {
        'id': 'R40',
        'nombre': 'Recomendación de rehidratación gradual por ingesta deficiente',
        'dominio': 'Hidratación',
        'modo': 'backward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'estado_hidratacion', 'operador': '==', 'valor': 'Deficiente'},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'Recomendar_Rehidratacion_Escalonada', 'valor': True}
        ],
        'justificacion': 'Consumo de agua por debajo del 50% de su requerimiento diario.',
    },
    {
        'id': 'R41',
        'nombre': 'Recomendación de rehidratación gradual por ingesta insuficiente',
        'dominio': 'Hidratación',
        'modo': 'backward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'estado_hidratacion', 'operador': '==', 'valor': 'Insuficiente'},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'Recomendar_Rehidratacion_Escalonada', 'valor': True}
        ],
        'justificacion': 'Consumo de agua por debajo del 80% de su requerimiento diario.',
    },
    {
        'id': 'R42',
        'nombre': 'Recomendación de rehidratación gradual por signos de deshidratación',
        'dominio': 'Hidratación',
        'modo': 'backward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'signos_deshidratacion_activos', 'operador': '==', 'valor': True},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'Recomendar_Rehidratacion_Escalonada', 'valor': True}
        ],
        'justificacion': 'Presenta signos clínicos activos de deshidratación.',
    },
    {
        'id': 'R43',
        'nombre': 'Recomendación de ajuste hídrico por actividad física',
        'dominio': 'Hidratación',
        'modo': 'backward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'estado_hidratacion', 'operador': '!=', 'valor': 'Elevada'},
            {'tipo': 'comparacion', 'hecho': 'actividad_fisica_intensa', 'operador': '==', 'valor': True},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'Recomendar_Ajuste_Hidratacion_Actividad', 'valor': True}
        ],
        'justificacion': 'Hace ejercicio intenso o trabaja con calor y requiere agua adicional.',
    },
    {
        'id': 'R44',
        'nombre': 'Recomendación de sustituir bebidas azucaradas (consumo alto)',
        'dominio': 'Hidratación',
        'modo': 'backward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'nivel_azucarado', 'operador': '==', 'valor': 'Alto'},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'Recomendar_Sustitucion_Bebidas_Azucaradas', 'valor': True}
        ],
        'justificacion': 'Consume 1 bebida azucarada al día.',
    },
    {
        'id': 'R45',
        'nombre': 'Recomendación de sustituir bebidas azucaradas (consumo muy alto)',
        'dominio': 'Hidratación',
        'modo': 'backward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'nivel_azucarado', 'operador': '==', 'valor': 'Muy_Alto'},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'Recomendar_Sustitucion_Bebidas_Azucaradas', 'valor': True}
        ],
        'justificacion': 'Consume 2 o más bebidas azucaradas al día.',
    },
    # Alcoholismo (Forward - casos negativos para completitud de memoria de trabajo)
    {
        'id': 'R46',
        'nombre': 'Sin exceso semanal de alcohol en hombre',
        'dominio': 'Alcoholismo',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'sexo', 'operador': '==', 'valor': 'M'},
            {
                'tipo': 'funcion_dominio',
                'funcion': 'exceso_semanal_hombre',
                'argumentos': ['bebidas_semana'],
                'operador': '==',
                'esperado': False,
            },
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'exceso_semanal_alcohol', 'valor': False}
        ],
        'justificacion': 'No supera las 14 bebidas por semana en hombres.',
    },
    {
        'id': 'R47',
        'nombre': 'Sin exceso semanal de alcohol en mujer',
        'dominio': 'Alcoholismo',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'sexo', 'operador': '==', 'valor': 'F'},
            {
                'tipo': 'funcion_dominio',
                'funcion': 'exceso_semanal_mujer',
                'argumentos': ['bebidas_semana'],
                'operador': '==',
                'esperado': False,
            },
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'exceso_semanal_alcohol', 'valor': False}
        ],
        'justificacion': 'No supera las 7 bebidas por semana en mujeres.',
    },
    {
        'id': 'R48',
        'nombre': 'Sin dependencia establecida de alcohol',
        'dominio': 'Alcoholismo',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True},
            {
                'tipo': 'funcion_dominio',
                'funcion': 'dependencia_alcohol',
                'argumentos': ['total_sintomas_alcohol'],
                'operador': '==',
                'esperado': False,
            },
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'probable_dependencia_alcohol', 'valor': False}
        ],
        'justificacion': 'Presenta menos de 2 criterios de dependencia al alcohol.',
    },
    {
        'id': 'R49',
        'nombre': 'Consumo no riesgoso de alcohol',
        'dominio': 'Alcoholismo',
        'modo': 'forward',
        'condiciones': [
            {'tipo': 'comparacion', 'hecho': 'consume_alcohol', 'operador': '==', 'valor': True},
            {'tipo': 'comparacion', 'hecho': 'patron_binge_alcohol', 'operador': '==', 'valor': False},
            {'tipo': 'comparacion', 'hecho': 'exceso_semanal_alcohol', 'operador': '==', 'valor': False},
            {'tipo': 'comparacion', 'hecho': 'probable_dependencia_alcohol', 'operador': '==', 'valor': False},
        ],
        'conclusiones': [
            {'tipo': 'asignacion', 'hecho': 'consumo_riesgoso_alcohol', 'valor': False}
        ],
        'justificacion': 'Consumidor sin atracón, sin exceso semanal y sin probable dependencia.',
    },
]