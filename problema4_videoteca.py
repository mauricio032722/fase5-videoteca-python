def contar_titulos_destacados(catalogo, calificacion_minima, anio_limite):
    """
    Cuenta cuántos títulos en la matriz cumplen simultáneamente con una
    calificación mayor o igual al umbral y un año mayor o igual al límite.
    """
    contador = 0
    
    # Recorremos cada fila (película/serie) de la matriz
    for titulo in catalogo:
        # Índices: 0 = Título, 1 = Año, 2 = Calificación, 3 = Género
        anio_lanzamiento = titulo[1]
        calificacion = titulo[2]
        
        # Lógica de negocio: cumplir AMBOS criterios simultáneamente
        if calificacion >= calificacion_minima and anio_lanzamiento >= anio_limite:
            contador += 1
            
    return contador

# --- PROGRAMA PRINCIPAL ---
if __name__ == "__main__":
    # 1. Matriz con al menos 7 títulos: [Título, Año, Calificación (1-10), Género]
    catalogo_videoteca = [
        ["Dune: Parte Dos", 2024, 8.8, "Ciencia Ficción"],
        ["El Padrino", 1972, 9.2, "Drama"],
        ["Oppenheimer", 2023, 8.4, "Biografía"],
        ["Spider-Man: A través del Spider-Verso", 2023, 8.6, "Animación"],
        ["Matrix", 1999, 8.7, "Ciencia Ficción"],
        ["Intensa-Mente 2", 2024, 7.8, "Animación"],
        ["Gladiador II", 2024, 6.9, "Acción"],
        ["Parásitos", 2019, 8.5, "Suspenso"]
    ]

    # 2. Definición de criterios (umbral de calificación y año límite)
    umbral_calificacion = 8.0
    anio_establecido = 2020

    # 3. Llamado a la función
    total_cumplen = contar_titulos_destacados(
        catalogo_videoteca, 
        umbral_calificacion, 
        anio_establecido
    )

    # 4. Salida de resultados
    print("--- REPORTE DE CATÁLOGO DIGITAL ---")
    print(f"Criterios: Calificación >= {umbral_calificacion} y Año >= {anio_establecido}")
    print(f"Total de títulos que cumplen ambos criterios: {total_cumplen}")
