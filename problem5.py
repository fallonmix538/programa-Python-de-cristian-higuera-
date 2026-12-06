def procesar_horas_semanales(matriz_horas):
    """
    Calcula el total de horas semanales por recurso y clasifica su jornada.
    Umbral estándar: hasta 40 horas semanales.
    """
    resultados = []

    for fila in matriz_horas:
        nombre = fila[0]
        horas_dias = fila[1:]  # Lunes a Viernes
        total_horas = sum(horas_dias)

        if total_horas > 40:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario estándar"

        resultados.append({
            "nombre": nombre,
            "total_horas": total_horas,
            "clasificacion": clasificacion
        })

    return resultados


def mostrar_reporte(resultados):
    print("Reporte Semanal de Jornada Laboral")
    print("-" * 55)
    for item in resultados:
        print(
            f"Recurso: {item['nombre']:<12} | "
            f"Total: {item['total_horas']:>5} h | "
            f"Jornada: {item['clasificacion']}"
        )


# Matriz de 4 recursos: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
matriz_equipo = [
    ["Ana", 8, 8, 8, 8, 8],       # 40 horas -> Horario estándar
    ["Carlos", 9, 8, 9, 8, 8],    # 42 horas -> Sobretiempo
    ["Lucía", 7.5, 8, 8, 7.5, 8], # 39 horas -> Horario estándar
    ["Mateo", 10, 8, 8, 9, 6],    # 41 horas -> Sobretiempo
]

reporte = procesar_horas_semanales(matriz_equipo)
mostrar_reporte(reporte)

