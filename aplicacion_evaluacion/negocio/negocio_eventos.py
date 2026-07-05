from datos.datos_eventos import eventos
from prettytable import PrettyTable

def consultar_eventos_fecha(fecha):
    tabla_eventos = PrettyTable()
    tabla_eventos.field_names = ['Nombre','Fecha','Lugar']

    encontrado = False

    for evento in eventos:
        if evento['Fecha'] == fecha:
            tabla_eventos.add_row([evento['Nombre'], evento['Fecha'], evento['Lugar']])
            encontrado = True
    if encontrado:
        return tabla_eventos
    else:
        return None 