# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 5: Horas trabajadas por un equipo durante la semana.

Descripción:
    Una matriz registra las horas trabajadas por cada recurso con el formato:
    [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    El programa calcula el total de horas semanales de cada recurso y
    clasifica su jornada laboral:
        - Total > 40 horas  -> "Sobretiempo"
        - Total <= 40 horas -> "Horario estándar"
"""

# ---------------------------------------------------------------------------
# Constantes
# ---------------------------------------------------------------------------
UMBRAL_HORAS = 40  # Límite de horas semanales de la jornada estándar
DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

# ---------------------------------------------------------------------------
# Datos iniciales: matriz con 4 recursos
# Formato de cada fila: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
# ---------------------------------------------------------------------------
equipo = [
    ["Ana Torres",   8, 8, 8,   8, 8],
    ["Carlos Ruiz",  9, 10, 9,  8, 9],
    ["Laura Gómez",  7, 8, 6,   8, 7],
    ["Pedro Díaz",  10, 9, 8.5, 9, 7],
]


# ---------------------------------------------------------------------------
# Módulos (funciones)
# ---------------------------------------------------------------------------
def calcular_jornada(fila):
    """
    Recibe una fila de la matriz y retorna dos valores:
        total_horas   -> suma de las horas trabajadas de lunes a viernes.
        clasificacion -> "Sobretiempo" si total_horas > UMBRAL_HORAS,
                         de lo contrario "Horario estándar".
    """
    total_horas = 0
    # Recorre las columnas 1 a 5 (los días); la columna 0 es el nombre
    for columna in range(1, len(fila)):
        total_horas = total_horas + fila[columna]

    if total_horas > UMBRAL_HORAS:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def mostrar_matriz(matriz):
    """Muestra la matriz de horas registradas por día."""
    print("HORAS REGISTRADAS POR DÍA")
    encabezado = f"{'Recurso':<15}"
    for dia in DIAS:
        encabezado = encabezado + f"{dia:>11}"
    print(encabezado)
    print("-" * len(encabezado))

    for fila in matriz:
        linea = f"{fila[0]:<15}"
        for columna in range(1, len(fila)):
            linea = linea + f"{fila[columna]:>11g}"
        print(linea)
    print()


def mostrar_informe(matriz):
    """Recorre la matriz y muestra el informe de horas y clasificación."""
    print("INFORME SEMANAL DE JORNADA LABORAL")
    print(f"(Umbral de jornada estándar: {UMBRAL_HORAS} horas)")
    print(f"{'Recurso':<15}{'Total horas':>12}   {'Clasificación'}")
    print("-" * 47)

    for fila in matriz:
        total, clasificacion = calcular_jornada(fila)
        print(f"{fila[0]:<15}{total:>12g}   {clasificacion}")
    print("-" * 47)


# ---------------------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------------------
def main():
    print("=" * 62)
    print("  CONTROL DE HORAS TRABAJADAS - FASE 5 EVALUACIÓN FINAL POA")
    print("=" * 62)
    print()
    mostrar_matriz(equipo)
    mostrar_informe(equipo)


if __name__ == "__main__":
    main()
