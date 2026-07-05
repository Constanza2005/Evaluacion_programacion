from datos.datos_mascotas import mascotas
from prettytable import PrettyTable

def mascota_nombre(nombre):
    tabla_mascotas = PrettyTable()
    tabla_mascotas.field_names = ['Nombre','Especie','Edad']

    encontrado = False

    for mascota in mascotas:
        if mascota['Nombre'] == nombre:
            tabla_mascotas.add_row([mascota['Nombre'], mascota['Especie'], mascota['Edad']])
            encontrado = True
    
    if encontrado:
        return tabla_mascotas
    else: 
        return None