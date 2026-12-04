from motor_inferencia import crear_estado_sistema
from interfaz import (
    ejecutar_consulta,
    mostrar_memoria_trabajo,
)


def main():
    estado = crear_estado_sistema()

# Ciclo infinito para el menú principal
    while True:
        print('\nSistema experto de hábitos saludables')
        print('1) Iniciar consulta')
        print('2) Ver memoria de trabajo')
        print('3) Reiniciar datos')
        print('4) Salir')

        try:
            opcion = input('Elige una opción: ').strip()
        except (EOFError, KeyboardInterrupt):
            print('\nCerrando sistema')
            break

        if opcion == '1':
            estado = crear_estado_sistema()
            ejecutar_consulta(estado)
        elif opcion == '2':
            mostrar_memoria_trabajo(estado)
        elif opcion == '3':
            estado = crear_estado_sistema()
            print('\nDatos reiniciados')
        elif opcion == '4':
            print('\nCerrando sistema')
            break
        else:
            print('\nOpción inválida, elige un número del 1 al 4')


if __name__ == '__main__':
    main()