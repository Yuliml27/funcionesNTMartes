#Función para crear una lista de diccionarios
def crear_lista_de_diccionarios(id,documento,nombres,esBecado,cantidasEstudiantes):
    estudiantes=[]
    for _ in range(cantidasEstudiantes):
        estudiante={}
        estudiante["id"]=input("id: ")
        estudiante["documento"]=input("documento: ")
        estudiante["esBecado"]=input("Es becado?: ")
        estudiante["nombres"]=input("Nombres: ")
        estudiantes.append(estudiante)
    return estudiantes