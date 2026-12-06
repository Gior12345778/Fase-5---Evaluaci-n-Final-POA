# Fase 5 - Problema 5: Horas trabajadas por recurso
# Fundamentos de Programacion - UNAD
# Grupo: 213022_745
# GIORYETH ARTUNDUAGA ROJAS

def solicitar_cantidad_recursos():
    """Solicita la cantidad de personas que se van a registrar."""
    while True:
        try:
            cantidad = int(input("¿Cuantas personas desea registrar?: "))
            if cantidad > 0:
                return cantidad
            else:
                print("Debe ingresar al menos una persona.")
        except ValueError:
            print("Ingrese un numero entero valido.")


def ingresar_recursos(cantidad):
    """Registra el nombre y las horas de cada persona."""
    matriz = []
    dias = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes"]

    print("\nREGISTRO DE HORAS TRABAJADAS")
    print("Ingrese los datos de cada persona.\n")

    for numero in range(cantidad):
        print("Persona", numero + 1)
        nombre = input("Nombre del recurso: ").strip()

        while nombre == "":
            print("El nombre no puede estar vacio.")
            nombre = input("Nombre del recurso: ").strip()

        registro = [nombre]

        for dia in dias:
            while True:
                try:
                    horas = float(input("Horas trabajadas el " + dia + ": "))
                    if horas < 0:
                        print("Las horas no pueden ser negativas.")
                    else:
                        registro.append(horas)
                        break
                except ValueError:
                    print("Ingrese un numero valido.")

        matriz.append(registro)
        print()

    return matriz


def calcular_total_horas(recurso):
    """Calcula la suma de horas trabajadas de lunes a viernes."""
    total = 0
    for posicion in range(1, 6):
        total = total + recurso[posicion]
    return total


def clasificar_jornada(total):
    """Clasifica la jornada segun el total semanal."""
    if total > 40:
        return "Sobretiempo"
    else:
        return "Horario estandar"


def mostrar_informe(matriz):
    """Muestra el total semanal y la clasificacion de cada persona."""
    print("\nINFORME SEMANAL DE HORAS")
    print("-" * 58)
    print("{:<20} {:<18} {}".format(
        "Nombre", "Total de horas", "Clasificacion"))
    print("-" * 58)

    for recurso in matriz:
        total = calcular_total_horas(recurso)
        clasificacion = clasificar_jornada(total)
        print("{:<20} {:<18.2f} {}".format(
            recurso[0], total, clasificacion))

    print("-" * 58)


def main():
    cantidad = solicitar_cantidad_recursos()
    matriz_recursos = ingresar_recursos(cantidad)
    mostrar_informe(matriz_recursos)


if __name__ == "__main__":
    main()
