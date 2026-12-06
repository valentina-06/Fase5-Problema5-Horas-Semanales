# Problema 5 – Horas semanales por recurso

**Curso:** Fundamentos de Programación (213022) – UNAD
**Actividad:** Fase 5 – Evaluación Final POA
**Estudiante:** Valentina Quintero Valencia
**Tutor:** Fernando Rojas Rojas

## Descripción
Programa en Python que recibe una matriz con las horas trabajadas de lunes a viernes por 4 recursos de un equipo, calcula el total semanal de cada uno y clasifica su jornada:

- Más de 40 horas → **Sobretiempo**
- 40 horas o menos → **Horario estándar**

## Estructura del programa
| Función | Qué hace |
|---|---|
| `calcular_total_horas(horas_dias)` | Suma las horas de los 5 días con un ciclo `for`. |
| `clasificar_jornada(total_horas)` | Compara el total con `UMBRAL_HORAS` (40). |
| `procesar_equipo(matriz)` | Recorre la matriz y arma la lista de resultados. |
| `mostrar_informe(resultados)` | Imprime nombre, total y clasificación. |

## Cómo ejecutarlo
python Problema_05_ValentinaQuintero.py

## Resultado esperado
| Recurso | Total horas | Jornada |
|---|---|---|
| Ana Torres | 42 | Sobretiempo |
| Carlos Ruiz | 40 | Horario estándar |
| Laura Gómez | 36 | Horario estándar |
| Andrés Peña | 44 | Sobretiempo |
