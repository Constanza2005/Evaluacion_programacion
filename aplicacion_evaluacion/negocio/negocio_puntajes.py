from datos.datos_puntajes import puntajes
from prettytable import PrettyTable

def obtener_mejor_puntaje():
    tabla_puntajes = PrettyTable()
    tabla_puntajes.field_names = ['Deportista', 'Puntaje']
    for fila in puntajes:
        tabla_puntajes.add_row([fila['Deportista'], fila['Puntaje']])
    mejor_puntaje = max(puntajes, key=lambda x: x['Puntaje'])
    
    return tabla_puntajes, mejor_puntaje 
