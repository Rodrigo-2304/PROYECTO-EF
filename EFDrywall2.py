import time
import sys
import os
from typing import List, Tuple

# FUNCIÓN PARA LIMPIAR LA PANTALLA
def limpiar_pantalla() -> None:
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

# SECCIÓN 1: IMPLEMENTACIÓN CON FUERZA BRUTA (RECURSIÓN PURA)
def formas_instalacion_fuerza_bruta(n: int, nivel: int = 0, mostrar_llamadas: bool = False) -> int:

    if mostrar_llamadas:
        indentacion = "  " * nivel
        print(f"{indentacion}→ Llamada: formas_instalacion({n}m)")
    
    # Caso base 1: Cubrimos exactamente la pared
    if n == 0:
        if mostrar_llamadas:
            print(f"{indentacion}  ✓ Caso base: pared completa, retorna 1")
        return 1
    
    # Caso base 2: Nos pasamos (no válido)
    if n < 0:
        if mostrar_llamadas:
            print(f"{indentacion}  ✗ Caso base: excedido, retorna 0")
        return 0
    
    # Caso recursivo: exploramos ambas opciones (panel 1m o 2m)
    formas_panel_1m = formas_instalacion_fuerza_bruta(n - 1, nivel + 1, mostrar_llamadas)
    formas_panel_2m = formas_instalacion_fuerza_bruta(n - 2, nivel + 1, mostrar_llamadas)
    
    resultado = formas_panel_1m + formas_panel_2m
    
    if mostrar_llamadas:
        print(f"{indentacion}  Resultado: {formas_panel_1m} + {formas_panel_2m} = {resultado}")
    
    return resultado



# SECCIÓN 2: IMPLEMENTACIÓN CON PROGRAMACIÓN DINÁMICA (BOTTOM-UP)
def formas_instalacion_pd(n: int, mostrar_tabla: bool = False) -> int:

    # Casos especiales
    if n <= 1:
        return 1
    
    # Crear tabla de programación dinámica
    dp: List[int] = [0] * (n + 1)
    
    # Casos base
    dp[0] = 1  # Hay 1 forma de cubrir 0 metros (no poner nada)
    dp[1] = 1  # Hay 1 forma de cubrir 1 metro (panel de 1m)
    
    if mostrar_tabla:
        print("\n" + "="*80)
        print("CONSTRUCCIÓN DE LA TABLA DE PROGRAMACIÓN DINÁMICA")
        print("="*80)
        print(f"Inicialización: dp[0] = {dp[0]}, dp[1] = {dp[1]}")
        print("\nRelación de recurrencia: dp[i] = dp[i-1] + dp[i-2]")
        print("  dp[i-1]: formas terminando con panel de 1m")
        print("  dp[i-2]: formas terminando con panel de 2m\n")
    
    # Llenar la tabla usando la relación de recurrencia
    for i in range(2, n + 1):
        # dp[i] = formas terminando con panel 1m + formas terminando con panel 2m
        dp[i] = dp[i - 1] + dp[i - 2]
        
        if mostrar_tabla:
            print(f"Metro {i:2d}: dp[{i}] = dp[{i-1}] + dp[{i-2}] = {dp[i-1]:,} + {dp[i-2]:,} = {dp[i]:,} formas")
    
    if mostrar_tabla:
        print("\n" + "="*80)
        print(f"Tabla completa: {dp}")
        print("="*80 + "\n")
    
    return dp[n]


# SECCIÓN 3: IMPLEMENTACIÓN CON PROGRAMACIÓN DINÁMICA OPTIMIZADA
def formas_instalacion_pd_optimizada(n: int) -> int:

    if n <= 1:
        return 1
    
    # Solo necesitamos los dos valores anteriores
    anterior_2 = 1  # dp[i-2]
    anterior_1 = 1  # dp[i-1]
    
    for i in range(2, n + 1):
        actual = anterior_1 + anterior_2
        anterior_2 = anterior_1
        anterior_1 = actual
    
    return anterior_1


# SECCIÓN 4: FUNCIONES DE MEDICIÓN Y COMPARACIÓN
def medir_tiempo_ejecucion(funcion, n: int, nombre: str) -> Tuple[int, float]:

    print(f"\n Ejecutando {nombre} para N = {n}m...")
    
    tiempo_inicio = time.time()
    resultado = funcion(n)
    tiempo_fin = time.time()
    
    tiempo_transcurrido = tiempo_fin - tiempo_inicio
    
    print(f" Resultado: {resultado:,} formas de instalación")
    print(f" Tiempo: {tiempo_transcurrido:.6f} segundos")
    
    return resultado, tiempo_transcurrido


def comparar_algoritmos(n: int) -> None:

    print("\n" + "="*80)
    print("COMPARACIÓN DE RENDIMIENTO: FUERZA BRUTA VS PROGRAMACIÓN DINÁMICA")
    print("="*80)
    print(f"Longitud de pared: {n} metros")
    print("-"*80)
    
    # Medir Programación Dinámica primero (siempre es rápida)
    resultado_pd, tiempo_pd = medir_tiempo_ejecucion(
        formas_instalacion_pd, n, "Programación Dinámica (Bottom-Up)"
    )
    
    # Medir Programación Dinámica Optimizada
    resultado_opt, tiempo_opt = medir_tiempo_ejecucion(
        formas_instalacion_pd_optimizada, n, "PD Optimizada (Espacio O(1))"
    )
    
    if n <= 35:  # Solo ejecutar fuerza bruta si N es pequeño
        resultado_fb, tiempo_fb = medir_tiempo_ejecucion(
            formas_instalacion_fuerza_bruta, n, "Fuerza Bruta (Recursión)"
        )
        
        # Calcular mejoras
        print("\n" + "="*80)
        print("ANÁLISIS DE MEJORA")
        print("="*80)
        if tiempo_fb > 0 and tiempo_pd > 0:
            mejora_pd = tiempo_fb / tiempo_pd
            mejora_opt = tiempo_fb / tiempo_opt
            print(f" Programación Dinámica es {mejora_pd:.2f}x más rápida que Fuerza Bruta")
            print(f" PD Optimizada es {mejora_opt:.2f}x más rápida que Fuerza Bruta")
            
            ahorro_tiempo = tiempo_fb - tiempo_pd
            print(f"Ahorro de tiempo: {ahorro_tiempo:.6f} segundos")
    else:
        print("\n" + "="*80)
        print("ADVERTENCIA")
        print("="*80)
        print(f" Fuerza Bruta omitida para N = {n}m (demasiado lenta)")
        print(f" Estimación: tomaría aproximadamente {2**n / 1000000:.2f} segundos")
        print(f" Eso equivale a {2**n / 1000000 / 60:.2f} minutos")
    
    print("="*80 + "\n")


# SECCIÓN 5: FUNCIÓN PARA MOSTRAR COMBINACIONES DE INSTALACIÓN
def generar_combinaciones(n: int, combinacion_actual: List[int] = None, 
                         combinaciones: List[List[int]] = None) -> List[List[int]]:
    if combinacion_actual is None:
        combinacion_actual = []
    if combinaciones is None:
        combinaciones = []
    
    if n == 0:
        combinaciones.append(combinacion_actual.copy())
        return combinaciones
    
    if n < 0:
        return combinaciones
    
    # Opción 1: Instalar panel de 1m
    combinacion_actual.append(1)
    generar_combinaciones(n - 1, combinacion_actual, combinaciones)
    combinacion_actual.pop()
    
    # Opción 2: Instalar panel de 2m
    combinacion_actual.append(2)
    generar_combinaciones(n - 2, combinacion_actual, combinaciones)
    combinacion_actual.pop()
    
    return combinaciones


def mostrar_combinaciones(n: int) -> None:

    combinaciones = generar_combinaciones(n)
    
    print(f"\nCOMBINACIONES DE INSTALACIÓN PARA PARED DE {n} METROS")
    print("="*80)
    print(f"Paneles disponibles: 1m y 2m")
    print("-"*80)
    
    for i, combinacion in enumerate(combinaciones, 1):
        paneles_str = " + ".join([f"{p}m" for p in combinacion])
        total = sum(combinacion)
        num_paneles = len(combinacion)
        print(f"  {i:2d}. {paneles_str} = {total}m  [{num_paneles} paneles]")
    
    print("="*80)
    print(f"Total: {len(combinaciones)} formas diferentes de instalación")
    print(f"Esto ayuda a DrywallMax a planificar materiales y mano de obra\n")


# SECCIÓN 6: MENÚ PRINCIPAL E INTERFAZ DE USUARIO
def mostrar_menu() -> None:

    limpiar_pantalla()
    print("\n" + "="*80)
    print(" "*15 + "DRYWALLMAX - SISTEMA DE PLANIFICACIÓN DE INSTALACIONES")
    print("="*80)
    print("\nProblema: Calcular formas de cubrir paredes con paneles de 1m y 2m")
    print("Objetivo: Comparar Fuerza Bruta vs Programación Dinámica")
    print("="*80)
    print("\n" + " "*30 + "MENÚ PRINCIPAL")
    print("="*80)
    print("  1. Ejecutar Fuerza Bruta")
    print("  2. Ejecutar Programación Dinámica")
    print("  3. Comparar ambos algoritmos")
    print("  4. Mostrar todas las combinaciones posibles")
    print("  5. Salir")
    print("="*80)


def pausar() -> None:
    input("\n>>> Presiona ENTER para volver al menú principal...")


def main() -> None:
    while True:
        mostrar_menu()
        
        try:
            opcion = input("\n🔹 Selecciona una opción (1-5): ").strip()
            
            if opcion == "1":
                # Ejecutar Fuerza Bruta con visualización
                limpiar_pantalla()
                print("\n" + "="*80)
                print("OPCIÓN 1: FUERZA BRUTA CON VISUALIZACIÓN DE LLAMADAS RECURSIVAS")
                print("="*80)
                
                n = int(input("\nIngresa la longitud de la pared en metros (recomendado: 1-10): "))
                
                if n < 0:
                    print("Error: N debe ser un número positivo")
                    pausar()
                    continue
                
                if n > 15:
                    print("Advertencia: Con N > 15, la visualización será muy extensa")
                    continuar = input("¿Deseas continuar? (s/n): ").strip().lower()
                    if continuar != 's':
                        continue
                
                print("\n" + "="*80)
                print("EJECUCIÓN CON FUERZA BRUTA (ÁRBOL DE RECURSIÓN)")
                print("="*80)
                
                resultado = formas_instalacion_fuerza_bruta(n, 0, mostrar_llamadas=True)
                
                print("\n" + "="*80)
                print(f"Resultado final: {resultado} formas diferentes de instalación")
                print("="*80)
                
                pausar()
            
            elif opcion == "2":
                # Ejecutar Programación Dinámica
                limpiar_pantalla()
                print("\n" + "="*80)
                print("OPCIÓN 2: PROGRAMACIÓN DINÁMICA CON CONSTRUCCIÓN DE TABLA")
                print("="*80)
                
                n = int(input("\nIngresa la longitud de la pared en metros: "))
                
                if n < 0:
                    print("Error: N debe ser un número positivo")
                    pausar()
                    continue
                
                resultado = formas_instalacion_pd(n, mostrar_tabla=True)
                
                print(f"Resultado final: {resultado:,} formas diferentes de instalación\n")
                
                pausar()
            
            elif opcion == "3":
                # Comparar ambos algoritmos
                limpiar_pantalla()
                print("\n" + "="*80)
                print("OPCIÓN 3: COMPARACIÓN DIRECTA DE ALGORITMOS")
                print("="*80)
                
                n = int(input("\nIngresa la longitud de la pared en metros (recomendado: 10-30): "))
                
                if n < 0:
                    print("Error: N debe ser un número positivo")
                    pausar()
                    continue
                
                if n > 35:
                    print("Advertencia: Con N > 35, Fuerza Bruta será muy lenta")
                    continuar = input("¿Deseas continuar? (s/n): ").strip().lower()
                    if continuar != 's':
                        continue
                
                comparar_algoritmos(n)
                pausar()
            
            elif opcion == "4":
                # Mostrar todas las combinaciones posibles
                limpiar_pantalla()
                print("\n" + "="*80)
                print("OPCIÓN 4: TODAS LAS COMBINACIONES DE INSTALACIÓN")
                print("="*80)
                
                n = int(input("\nIngresa la longitud de la pared en metros (recomendado: 1-8): "))
                
                if n < 0:
                    print("Error: N debe ser un número positivo")
                    pausar()
                    continue
                
                if n > 12:
                    print("Advertencia: Con N > 12, hay muchas combinaciones para mostrar")
                    continuar = input("¿Deseas continuar? (s/n): ").strip().lower()
                    if continuar != 's':
                        continue
                
                mostrar_combinaciones(n)
                pausar()
            
            elif opcion == "5":
                # Salir del programa
                limpiar_pantalla()
                print("\n" + "="*80)
                print("¡Gracias por usar DrywallMax - Sistema de Planificación!")
                print("="*80)
                sys.exit(0)
            
            else:
                print("\nOpción inválida. Por favor selecciona una opción del 1 al 5.")
                pausar()
        
        except ValueError:
            print("\nError: Por favor ingresa un número válido.")
            pausar()
        
        except KeyboardInterrupt:
            limpiar_pantalla()
            print("\n\nPrograma interrumpido por el usuario.")
            sys.exit(0)
        
        except Exception as e:
            print(f"\nError inesperado: {e}")
            pausar()

# PUNTO DE ENTRADA DEL PROGRAMA
if __name__ == "__main__":
    main()