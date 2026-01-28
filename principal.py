from estudiante import Estudiante
from nota import Nota

estudiantes = []
notas = []

def registrar_estudiante():
    id_estudiante = int(input("Ingrese ID del estudiante: "))
    nombre = input("Ingrese nombre del estudiante: ")
    estudiantes.append(Estudiante(id_estudiante, nombre))
    print("Estudiante registrado correctamente")

def registrar_calificacion():
    id_estudiante = int(input("Ingrese ID del estudiante: "))
    aporte = input("Ingrese nombre del aporte (Examen, Tarea): ")
    calificacion = float(input("Ingrese la nota: "))
    notas.append(Nota(id_estudiante, aporte, calificacion))
    print("Nota registrada correctamente")

def notas_por_estudiante():
    id_estudiante = int(input("Ingrese ID del estudiante: "))
    encontrado = False
    for e in estudiantes:
        if e.id_estudiante == id_estudiante:
            print(f"\n Estudiante: {e.nombre}")
            for n in notas:
                if n.id_estudiante == id_estudiante:
                    print(f"Aporte: {n.aporte} | Nota: {n.calificacion}")
            encontrado = True
            break
    if not encontrado:
        print("Estudiante no encontrado")

def notas_por_aporte():
    aporte = input("Ingrese nombre del aporte: ")
    print(f"\n📊 Notas del aporte: {aporte}")
    for n in notas:
        if n.aporte.lower() == aporte.lower():
            print(f"ID Estudiante: {n.id_estudiante} | Nota: {n.calificacion}")

def menu():
    while True:
        print("\n===== MENÚ =====")
        print("1. Estudiantes")
        print("2. Calificaciones")
        print("3. Notas por Estudiante")
        print("4. Notas por Aporte")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_estudiante()
        elif opcion == "2":
            registrar_calificacion()
        elif opcion == "3":
            notas_por_estudiante()
        elif opcion == "4":
            notas_por_aporte()
        elif opcion == "5":
            print("Saliendo del sistema")
            break
        else:
            print("Opción inválida")

menu()