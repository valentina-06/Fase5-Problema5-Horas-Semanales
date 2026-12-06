# -*- coding: utf-8 -*-
"""
Fundamentos de Programación (213022) - Fase 5 - Evaluación Final POA
Problema 5: Horas trabajadas por un equipo durante la semana
Estudiante: Valentina Quintero Valencia

Descripción:
    A partir de una matriz con las horas trabajadas de lunes a viernes por
    cuatro recursos, el programa calcula el total de horas semanales de cada
    uno y clasifica su jornada laboral:
        - Más de 40 horas      -> "Sobretiempo"
        - 40 horas o menos     -> "Horario estándar"
"""

# Constante de negocio: límite de horas semanales de la jornada estándar
UMBRAL_HORAS = 40


def calcular_total_horas(horas_dias):
    """Suma las horas trabajadas en los días de la semana.

    Parámetro:
        horas_dias (list): horas de lunes a viernes (valores numéricos).
    Retorna:
        float | int: total de horas de la semana.
    """
    total = 0
    for horas in horas_dias:      # estructura repetitiva: recorre los 5 días
        total = total + horas     # acumulador
    return total


def clasificar_jornada(total_horas):
    """Clasifica la jornada según el total de horas semanales.

    Parámetro:
        total_horas (float | int): total de horas de la semana.
    Retorna:
        str: "Sobretiempo" si supera el umbral; "Horario estándar" en otro caso.
    """
    if total_horas > UMBRAL_HORAS:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def procesar_equipo(matriz):
    """Recorre la matriz y calcula el total y la clasificación de cada recurso.

    Parámetro:
        matriz (list): filas con formato
                       [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes].
    Retorna:
        list: filas con formato [Nombre, Total de horas, Clasificación].
    """
    resultados = []
    for fila in matriz:                       # estructura repetitiva: cada recurso
        nombre = fila[0]
        horas_dias = fila[1:]                 # las horas de los 5 días
        total = calcular_total_horas(horas_dias)
        clasificacion = clasificar_jornada(total)
        resultados.append([nombre, total, clasificacion])
    return resultados


def mostrar_informe(resultados):
    """Imprime el informe con nombre, total de horas y clasificación."""
    print("=" * 56)
    print("   INFORME DE HORAS SEMANALES POR RECURSO")
    print("=" * 56)
    print(f"{'Recurso':<18}{'Total horas':>12}   {'Jornada':<18}")
    print("-" * 56)
    for nombre, total, clasificacion in resultados:
        print(f"{nombre:<18}{total:>12}   {clasificacion:<18}")
    print("-" * 56)
    print(f"Umbral de jornada estándar: {UMBRAL_HORAS} horas semanales")


def main():
    # Matriz de datos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
    matriz_horas = [
        ["Ana Torres",    8, 8, 9, 8, 9],
        ["Carlos Ruiz",   8, 8, 8, 8, 8],
        ["Laura Gómez",   7, 8, 6, 8, 7],
        ["Andrés Peña",   9, 10, 8, 9, 8],
    ]

    resultados = procesar_equipo(matriz_horas)
    mostrar_informe(resultados)


if __name__ == "__main__":
    main()
