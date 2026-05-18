# =====================================================================
# FASE 5 - EVALUACIÓN FINAL POA
# CURSO: FUNDAMENTOS DE PROGRAMACIÓN
# ESTUDIANTE: VÍCTOR ALFONSO SÁNCHEZ MARTÍNEZ
# PROBLEMA SELECCIONADO: PROBLEMA 1 - COMPROMISO DE CLIENTES
# =====================================================================

# 1. DATOS INICIALES: Matriz con los datos de las sesiones de los clientes
# Formato de cada fila: [ID Cliente, Duración (segundos), Eventos Clicks]
matriz_clientes = [
    [101, 200, 12],  # Caso ALTO (Duración > 180 y Clicks > 8)
    [102, 45, 5],    # Caso BAJO (Duración < 60)
    [103, 120, 2],   # Caso BAJO (Clicks < 3)
    [104, 150, 6],   # Caso MEDIO (Cualquier otro caso)
    [105, 190, 4]    # Caso MEDIO (Buen tiempo, pero pocos clics)
]


# 2. MÓDULOS: Función para calcular la clasificación de una sesión
def clasificar_compromiso(duracion, clics):
    # Lógica de Negocio:
    # Clasificar como "Alto"
    if duracion > 180 and clics > 8:
        return "Alto"
    
    # Clasificar como "Bajo"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    
    # Clasificar como "Medio"
    else:
        return "Medio"


# 3. SALIDA: Generar el informe en pantalla leyendo la matriz
print("\n==============================================")
print("   INFORME DE NIVEL DE COMPROMISO DE CLIENTES")
print("==============================================")
print(f"{'ID Cliente':<15}{'Clasificación Final':<20}")
print("----------------------------------------------")

# Recorremos la matriz fila por fila usando un ciclo for
for sesion in matriz_clientes:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]
    
    # Llamamos a la función para obtener el resultado
    resultado = clasificar_compromiso(duracion, clics)
    
    # Imprimimos los datos ordenados en columnas
    print(f"{id_cliente:<15}{resultado:<20}")

print("==============================================\n")