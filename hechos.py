HECHOS = {
    # Tabaco
    'cigarros_semana_riesgo_alto': 3,
    'sintomas_dependencia_tabaco': 2,
    # Alcohol
    'binge_hombre': 5,
    'binge_mujer': 4,
    'limite_semanal_hombre': 14,
    'limite_semanal_mujer': 7,
    'sintomas_dependencia_alcohol': 2,
    
     #Hidratación
    'requerimiento_ml_por_kg': 35,
    'ingesta_deficiente': 50,
    'ingesta_insuficiente': 80,
    'ingesta_suficiente': 130,
    'azucarado_alto': 1,
    'azucarado_muy_alto': 2,
}


# Tabaco
def riesgo_alto_cigarros(cigarros_semana):
    return cigarros_semana > HECHOS['cigarros_semana_riesgo_alto']


def dependencia_tabaco(sintomas):
    return sintomas >= HECHOS['sintomas_dependencia_tabaco']


def contar_sintomas_tabaco(ansia_intensa, abstinencia, fallo_reducir):
    return int(bool(ansia_intensa)) + int(bool(abstinencia)) + int(bool(fallo_reducir))


# Alcohol
def binge_hombre(bebidas_en_2h):
    return bebidas_en_2h >= HECHOS['binge_hombre']


def binge_mujer(bebidas_en_2h):
    return bebidas_en_2h >= HECHOS['binge_mujer']


def exceso_semanal_hombre(bebidas_semana):
    return bebidas_semana > HECHOS['limite_semanal_hombre']


def exceso_semanal_mujer(bebidas_semana):
    return bebidas_semana > HECHOS['limite_semanal_mujer']


def dependencia_alcohol(sintomas):
    return sintomas >= HECHOS['sintomas_dependencia_alcohol']


def contar_sintomas_alcohol(perdida_control, tolerancia_abstinencia, descuido_actividades):
    return (
        int(bool(perdida_control))
        + int(bool(tolerancia_abstinencia))
        + int(bool(descuido_actividades))
    )

# Hidratación
def requerimiento_hidrico(peso_kg):
    return peso_kg * HECHOS['requerimiento_ml_por_kg']


def porcentaje_ingesta(ingesta_ml, peso_kg):
    req = requerimiento_hidrico(peso_kg)
    if req <= 0:
        return 0.0
    return round((ingesta_ml / req) * 100.0, 2)


def clasificar_hidratacion(porcentaje):
    if porcentaje < HECHOS['ingesta_deficiente']:
        return 'Deficiente'
    elif porcentaje < HECHOS['ingesta_insuficiente']:
        return 'Insuficiente'
    elif porcentaje <= HECHOS['ingesta_suficiente']:
        return 'Suficiente'
    else:
        return 'Elevada'


def azucarado_alto(bebidas_dia):
    return bebidas_dia >= HECHOS['azucarado_alto']


def azucarado_muy_alto(bebidas_dia):
    return bebidas_dia >= HECHOS['azucarado_muy_alto']


def contar_signos_deshidratacion(orina_oscura, boca_seca_fatiga, mareos_cefalea):
    return int(bool(orina_oscura)) + int(bool(boca_seca_fatiga)) + int(bool(mareos_cefalea))

FUNCIONES_DOMINIO = {
    'riesgo_alto_cigarros': riesgo_alto_cigarros,
    'dependencia_tabaco': dependencia_tabaco,
    'contar_sintomas_tabaco': contar_sintomas_tabaco,
    'binge_hombre': binge_hombre,
    'binge_mujer': binge_mujer,
    'exceso_semanal_hombre': exceso_semanal_hombre,
    'exceso_semanal_mujer': exceso_semanal_mujer,
    'dependencia_alcohol': dependencia_alcohol,
    'contar_sintomas_alcohol': contar_sintomas_alcohol,
    'requerimiento_hidrico': requerimiento_hidrico,
    'porcentaje_ingesta': porcentaje_ingesta,
    'clasificar_hidratacion': clasificar_hidratacion,
    'azucarado_alto': azucarado_alto,
    'azucarado_muy_alto': azucarado_muy_alto,
    'contar_signos_deshidratacion': contar_signos_deshidratacion,
}