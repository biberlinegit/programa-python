# Fase 5 - Evaluación Final POA (Problema 5)

Curso **Fundamentos de Programación (213022)** - UNAD.

## Problema
Una matriz registra las horas trabajadas por un equipo durante la semana con el formato
`[Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]`.
El programa calcula el total de horas semanales de cada recurso y clasifica su jornada:

- Más de 40 horas: **Sobretiempo**
- 40 horas o menos: **Horario estándar**

## Ejecución
Requiere Python 3.

```bash
python fase5_horas_trabajadas.py
```

## Estructura de la solución
- `equipo`: matriz con 4 recursos.
- `calcular_jornada(fila)`: suma las horas con un ciclo `for` y retorna el total y la clasificación.
- `mostrar_matriz(matriz)` y `mostrar_informe(matriz)`: muestran los datos y el informe final.
