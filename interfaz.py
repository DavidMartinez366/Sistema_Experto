from ontologia import ONTOLOGIA, OBJETIVOS_BACKWARD
from motor_inferencia import (
    solicitar_hecho_usuario,
    encadenamiento_adelante,
    encadenamiento_atras,
)


def ejecutar_cuestionario_inicial(estado):
    print('\n Cuestionario inicial ')
    dominio_actual = ''
    for clave, meta in ONTOLOGIA.items():
        if not meta.get('en_tamizaje_inicial', False):
            continue
        if meta['dominio'] != dominio_actual:
            dominio_actual = meta['dominio']
            print(f'\n{dominio_actual}:')
        solicitar_hecho_usuario(clave, estado)


def mostrar_resumen_forward(estado):
    mt = estado['memoria_trabajo']
    print('\n Resultados preliminares ')

    metricas = [
        ('riesgo_consumo_tabaco', 'Riesgo de tabaco'),
        ('total_sintomas_tabaco', 'Síntomas de tabaco (de 3)'),
        ('probable_dependencia_tabaco', 'Probable dependencia de tabaco'),
        ('patron_binge_alcohol', 'Patrón de atracón (alcohol)'),
        ('exceso_semanal_alcohol', 'Exceso semanal de alcohol'),
        ('total_sintomas_alcohol', 'Síntomas de alcohol (de 3)'),
        ('probable_dependencia_alcohol', 'Probable dependencia de alcohol'),
        ('requerimiento_hidrico_ml', 'Requerimiento hídrico diario (ml)'),
        ('porcentaje_hidratacion', 'Porcentaje de hidratación (%)'),
        ('estado_hidratacion', 'Estado de hidratación'),
        ('signos_deshidratacion_activos', 'Signos activos de deshidratación'),
        ('nivel_azucarado', 'Consumo de bebidas azucaradas'),
    ]

    for clave, etiqueta in metricas:
        if clave in mt:
            valor = mt[clave]['valor']
            if isinstance(valor, bool):
                valor = 'Sí' if valor else 'No'
            print(f'- {etiqueta}: {valor}')


def mostrar_plan_terapeutico(estado):
    mt = estado['memoria_trabajo']
    print('\n Recomendaciones ')

    activas = [
        clave for clave in OBJETIVOS_BACKWARD
        if clave in mt and mt[clave]['valor'] is True
    ]

    if not activas:
        print('No se activaron alertas ni intervenciones prioritarias')
        print('Se recomienda mantener los hábitos actuales')
        return

    for i, clave in enumerate(activas, start=1):
        regla_id = mt[clave]['regla_id']
        print(f'{i}. {clave} (regla {regla_id})')


def mostrar_memoria_trabajo(estado):
    mt = estado['memoria_trabajo']
    print('\n Memoria de trabajo ')
    if not mt:
        print('La memoria de trabajo está vacía')
        return
    for clave, info in mt.items():
        origen = info['regla_id'] if info['regla_id'] else info['origen']
        print(f"- {clave} = {info['valor']} ({origen})")


def ejecutar_consulta(estado):
    ejecutar_cuestionario_inicial(estado)
    encadenamiento_adelante(estado)
    mostrar_resumen_forward(estado)

    print('\n Preguntas adicionales (si aplican)')
    for clave in OBJETIVOS_BACKWARD:
        encadenamiento_atras(clave, estado)

    mostrar_plan_terapeutico(estado)