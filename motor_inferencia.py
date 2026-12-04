from hechos import FUNCIONES_DOMINIO
from ontologia import ONTOLOGIA
from reglas import BASE_REGLAS


def crear_estado_sistema():
    return {
        'memoria_trabajo': {},
        'reglas_disparadas': [],
    }


def registrar_hecho(estado, clave, valor, origen, regla_id=None):
    estado['memoria_trabajo'][clave] = {
        'valor': valor,
        'origen': origen,
        'regla_id': regla_id,
    }


def comparar_valores(izq, operador, der):
    if isinstance(izq, bool) != isinstance(der, bool):
        if operador == '==':
            return False
        if operador == '!=':
            return True
        return False
    if operador == '==':
        return izq == der
    if operador == '!=':
        return izq != der
    if operador == '>':
        return izq > der
    if operador == '>=':
        return izq >= der
    if operador == '<':
        return izq < der
    if operador == '<=':
        return izq <= der
    raise ValueError(f'Operador no soportado: {operador}')


def _hecho_valido(mt, hecho):
    return hecho in mt and mt[hecho]['origen'] not in ('no_cumplido', 'no_aplica')


def extraer_hechos_condicion(condicion):
    tipo = condicion['tipo']
    if tipo in ['comparacion', 'existe']:
        return [condicion['hecho']]
    if tipo == 'funcion_dominio':
        return list(condicion['argumentos'])
    return []


def evaluar_condicion(condicion, estado):
    mt = estado['memoria_trabajo']
    tipo = condicion['tipo']

    if tipo == 'existe':
        hecho = condicion['hecho']
        return _hecho_valido(mt, hecho)

    if tipo == 'comparacion':
        hecho = condicion['hecho']
        if not _hecho_valido(mt, hecho):
            return False
        return comparar_valores(mt[hecho]['valor'], condicion['operador'], condicion['valor'])

    if tipo == 'funcion_dominio':
        args = []
        for arg in condicion['argumentos']:
            if not _hecho_valido(mt, arg):
                return False
            args.append(mt[arg]['valor'])
        resultado = FUNCIONES_DOMINIO[condicion['funcion']](*args)
        operador = condicion.get('operador', '==')
        return comparar_valores(resultado, operador, condicion['esperado'])

    return False


def ejecutar_conclusiones_regla(regla, estado):
    mt = estado['memoria_trabajo']

    for conc in regla['conclusiones']:
        destino = conc['hecho']
        if conc['tipo'] == 'asignacion':
            valor = conc['valor']
        elif conc['tipo'] == 'calculo':
            args = [mt[a]['valor'] for a in conc['argumentos']]
            valor = FUNCIONES_DOMINIO[conc['funcion']](*args)
        else:
            continue

        registrar_hecho(estado, destino, valor, 'regla', regla['id'])

    estado['reglas_disparadas'].append(regla['id'])


def solicitar_hecho_usuario(clave_hecho, estado):
    mt = estado['memoria_trabajo']
    if clave_hecho in mt:
        return mt[clave_hecho]['valor']

    info = ONTOLOGIA.get(clave_hecho)
    if not info:
        return None

    for precond in info.get('precondiciones', []):
        for h_pre in extraer_hechos_condicion(precond):
            if h_pre not in mt:
                asegurar_hecho(h_pre, estado, [])
        if not evaluar_condicion(precond, estado):
            valor_def = info['valor_por_defecto']
            registrar_hecho(estado, clave_hecho, valor_def, 'no_aplica')
            return valor_def

    tipo = info['tipo']
    minimo = info.get('minimo', 0)
    maximo = info.get('maximo')

    preguntar = estado.get('preguntar')
    if preguntar is not None:
        valor = preguntar(clave_hecho, info)
        registrar_hecho(estado, clave_hecho, valor, 'usuario')
        return valor

    while True:
        entrada = input(info['pregunta']).strip()

        if tipo == 'bool':
            resp = entrada.lower()
            if resp in ['s', 'si', 'sí']:
                valor = True
                break
            if resp in ['n', 'no']:
                valor = False
                break
            print("Responde con 's' o 'n'.")

        elif tipo == 'int':
            try:
                valor = int(entrada)
                if valor >= minimo and (maximo is None or valor <= maximo):
                    break
                if maximo is not None:
                    print(f'Ingresa un número entre {int(minimo)} y {int(maximo)}.')
                else:
                    print(f'Ingresa un número mayor o igual a {int(minimo)}.')
            except ValueError:
                print('Ingresa un número entero válido.')

        elif tipo == 'float':
            try:
                valor = float(entrada.replace(',', '.'))
                if valor >= minimo and (maximo is None or valor <= maximo):
                    break
                if maximo is not None:
                    print(f'Ingresa un valor entre {minimo:g} y {maximo:g}.')
                else:
                    print(f'Ingresa un valor mayor o igual a {minimo:g}.')
            except ValueError:
                print('Ingresa un número válido (ej. 70.5).')

        elif tipo == 'opcion':
            resp = entrada.upper()
            if resp in info['opciones']:
                valor = resp
                break
            print(f"Opción inválida. Usa: {' / '.join(info['opciones'])}.")

    registrar_hecho(estado, clave_hecho, valor, 'usuario')
    return valor


def encadenamiento_adelante(estado):
    reglas_forward = [r for r in BASE_REGLAS if r['modo'] == 'forward']

    hubo_cambios = True
    while hubo_cambios:
        hubo_cambios = False
        for regla in reglas_forward:
            if regla['id'] in estado['reglas_disparadas']:
                continue
            if all(evaluar_condicion(c, estado) for c in regla['condiciones']):
                ejecutar_conclusiones_regla(regla, estado)
                hubo_cambios = True


def reglas_que_concluyen(hecho_objetivo):
    candidatas = []
    for regla in BASE_REGLAS:
        for conc in regla['conclusiones']:
            if conc['hecho'] == hecho_objetivo:
                candidatas.append(regla)
                break
    return candidatas


def asegurar_hecho(hecho, estado, objetivos_activos):
    if hecho in estado['memoria_trabajo']:
        return
    if reglas_que_concluyen(hecho):
        encadenamiento_atras(hecho, estado, objetivos_activos)
    elif hecho in ONTOLOGIA:
        solicitar_hecho_usuario(hecho, estado)


def evaluar_condicion_backward(condicion, estado, objetivos_activos):
    tipo = condicion['tipo']

    if tipo in ['comparacion', 'existe']:
        asegurar_hecho(condicion['hecho'], estado, objetivos_activos)
        return evaluar_condicion(condicion, estado)

    if tipo == 'funcion_dominio':
        for arg in condicion['argumentos']:
            asegurar_hecho(arg, estado, objetivos_activos)
        return evaluar_condicion(condicion, estado)

    return False


def encadenamiento_atras(objetivo, estado, objetivos_activos=None):
    if objetivos_activos is None:
        objetivos_activos = []

    mt = estado['memoria_trabajo']
    if objetivo in mt:
        return mt[objetivo]['valor']

    if objetivo in objetivos_activos:
        return False

    objetivos_activos.append(objetivo)
    for regla in reglas_que_concluyen(objetivo):
        if regla['id'] in estado['reglas_disparadas']:
            if objetivo in mt:
                objetivos_activos.remove(objetivo)
                return mt[objetivo]['valor']
            continue

        cumple = True
        for cond in regla['condiciones']:
            if not evaluar_condicion_backward(cond, estado, objetivos_activos):
                cumple = False
                break

        if cumple:
            ejecutar_conclusiones_regla(regla, estado)
            objetivos_activos.remove(objetivo)
            return mt[objetivo]['valor']

    objetivos_activos.remove(objetivo)
    if objetivo not in mt:
        registrar_hecho(estado, objetivo, False, 'no_cumplido')
    return mt[objetivo]['valor']