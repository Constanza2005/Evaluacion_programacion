from datos import titulo, opcion_invalida
from negocio import consultar_eventos_fecha, mascota_nombre, obtener_mejor_puntaje

def menu_principal():
    print(titulo)
    print('-' * len(titulo))

    while True:
        print('\nSeleccione una opción:')
        print('[1] Consultar eventos por fecha')
        print('[2] Consultar mascota por nombre')
        print('[3] Obtener mejor puntaje de un deportista')
        print('[4] Salir')

        opcion = input('Ingrese el número de opcion: ')

        if opcion == '1':
            fecha = input('Ingrese la fecha en formato DD/MM/AAAA: ')
            tabla_eventos = consultar_eventos_fecha(fecha)
            if tabla_eventos:
                print(tabla_eventos)
            else:
                print('No se encontraron eventos para la fecha ingresada.')

        elif opcion == '2':
            nombre = input('Ingrese el nombre de la mascota: ').capitalize()
            tabla_mascotas = mascota_nombre(nombre)
            if tabla_mascotas:
                print(tabla_mascotas)
            else:
                print('No se encontró ninguna mascota con ese nombre.')

        elif opcion == '3':
            print('\nTabla General de Puntajes:')
            tabla_puntajes, mejor_puntaje = obtener_mejor_puntaje()
            print(tabla_puntajes)
            print(f'\nMejor puntaje!!: {mejor_puntaje["Deportista"]} - {mejor_puntaje["Puntaje"]}')

        elif opcion == '4':
            print('Saliendo del sistema...')
            break
        else:
            print(opcion_invalida)


