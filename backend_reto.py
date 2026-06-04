# --- SIMULACIÓN DE DATOS EN FORMATO JSON (ENTRADA) ---
# En la vida real, este vector de registros vendría desde una app móvil.
datos_recibidos = [
    {"nombre": "Andrea", "nota": 65},
    {"nombre": "Yarden", "nota": 98},
    {"nombre": "Juan David", "nota": 85},
    {"nombre": "Vladimir", "nota": 92}
]

# --- TU FUNCIÓN RECURSIVA ---
def encontrar_mayor_recursivo(estudiantes, n):
    """
    estudiantes: la lista de diccionarios (el vector de registros)
    n: el tamaño actual del vector que estamos analizando (empieza en el tamaño total)
    """
    # 1. CASO BASE: Si solo queda un alumno (n == 1), devuelve ese alumno entero (su registro).
    if n == 1:
        return estudiantes[0]
     
    
    # 2. HIPÓTESIS RECURSIVA: Llamamos a la función con un alumno menos (n - 1)
    # Esto te devolverá al alumno con la nota más alta de todo el grupo anterior.
    mejor_del_resto = encontrar_mayor_recursivo(estudiantes, n - 1)
    
    # 3. COMPARACIÓN: Compara el último alumno actual (estudiantes[n - 1]) 
    # con el 'mejor_del_resto'. Devuelve el diccionario del que tenga la nota mayor.
    ultimo_alumno = estudiantes[n - 1]
    
    # [TU LÓGICA AQUÍ]
    # Escribe un if/else en Python que compare la nota de 'ultimo_alumno' 
    # con la nota de 'mejor_del_resto' y retorne el objeto ganador.
    if ultimo_alumno["nota"] > mejor_del_resto["nota"]:
        return ultimo_alumno
    else:
        return mejor_del_resto


# --- EJECUCIÓN DEL SERVIDOR (PROCESAMIENTO Y SALIDA JSON) ---
# Calculamos el tamaño del vector
total_alumnos = len(datos_recibidos)

# Ejecutamos tu algoritmo
alumno_ganador = encontrar_mayor_recursivo(datos_recibidos, total_alumnos)

# Simulamos la respuesta del Backend enviando un JSON de salida
respuesta_backend_json = {
    "estado": "Exitoso",
    "mensaje": "El mejor alumno fue encontrado correctamente",
    "resultado": alumno_ganador
}

print(respuesta_backend_json)