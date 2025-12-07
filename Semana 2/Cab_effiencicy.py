import math
"""   
Autor: Giuseppe Chavez Figari 

Purpose: can storage efficiency 

"""


def main():
    can_sizes = [
        ["#1 Picnic", 6.83, 10.16, 0.28],
        ["#1 Tall", 7.78, 11.91, 0.43],
        ["#2", 8.73, 11.59, 0.45],
        ["#2.5", 10.32, 11.91, 0.61],
        ["#3 Cylinder", 10.79, 17.78, 0.86],
        ["#5", 13.02, 14.29, 0.83],
        ["#6Z", 5.4, 8.89, 0.22],
        ["#8Z short", 6.83, 7.62, 0.26],
        ["#10", 15.72, 17.78, 1.53],
        ["#211", 6.83, 12.38, 0.34],
        ["#300", 7.62, 11.27, 0.38],
        ["#303", 8.1, 11.11, 0.42]
    ]
 
    # Inicializamos variables para guardar la mejor lata encontrada hasta ahora.
    # 'None' significa que aún no hemos encontrado ninguna.
    # Los valores de eficiencia se inician en -1, un número bajo que cualquier
    # cálculo real superará, asegurando que la primera lata se convierta en la "mejor" temporalmente.
    best_storage_can = None
    best_cost_can = None
    max_storage_eff = -1
    max_cost_eff = -1

    # Este bucle 'for' recorre cada una de las latas en la lista 'can_sizes'.
    # En cada repetición, la variable 'can' contendrá una de las sub-listas (ej. ["#1 Picnic", 6.83, 10.16, 0.28]).
    for can in can_sizes:
        # Desempaquetamos los valores de la lista 'can' en variables con nombres descriptivos.
        # Esto hace que el código sea más fácil de leer y entender.
        name = can[0]
        radius = can[1]
        height = can[2]
        cost = can[3]

        # Llamamos a las funciones para calcular la eficiencia de almacenamiento y de costo para la lata actual.
        storage_efficiency = compute_storage_eff(radius, height)
        cost_efficiency = compute_cost_eff(radius, height, cost)

        # Imprimimos los resultados de eficiencia para la lata que estamos procesando en este momento.
        print(f"{name}: Storage Eff. = {storage_efficiency:.2f}, Cost Eff. = {cost_efficiency:.2f}")

        # Comparamos la eficiencia de almacenamiento de la lata actual con la máxima encontrada hasta ahora.
        if storage_efficiency > max_storage_eff:
            # Si la eficiencia actual es mayor, la guardamos como la nueva máxima y recordamos el nombre de la lata.
            max_storage_eff = storage_efficiency
            best_storage_can = name

        # Hacemos lo mismo para la eficiencia de costo.
        if cost_efficiency > max_cost_eff:
            # Si la eficiencia de costo actual es la mejor, la guardamos.
            max_cost_eff = cost_efficiency
            best_cost_can = name

    # Después de revisar todas las latas, imprimimos cuál fue la mejor en cada categoría.
    print(f"\nBest can for storage efficiency: {best_storage_can}")
    print(f"Best can for cost efficiency: {best_cost_can}")

def compute_storage_eff(radius, height):
    #la storage_eff es la eficiencia que cabe en una lata 
    #en otras palabras el volumen
    #divida en la supreficie del area
    volume = compute_volume(radius, height)
    surface_area = compute_surface_area(radius, height)
    storage_eff = volume / surface_area
    return storage_eff

def compute_cost_eff(radius, height, cost):
    volume = compute_volume(radius, height)
    eff = volume / cost
    return eff
    



def compute_volume(radius, height):
    """
    Calcular y regresar el volumen del cilindro.
    Parametros 
        radio: el radio del cilindro 
        height: la altura del cilindro
    """
    volume = math.pi * radius**2 * height
    return volume

def compute_surface_area(radius, height):
    """
    Calcular y regresar a la superdficie del area del cilindro.
    Parametros
        radio: el radio del cilindro 
        height: la altura del cilindro 
    """
    surface_Area = 2 * math.pi * radius * (radius + height)
    return surface_Area

# Comenzar el programa mediante la funcion main.
# Este bloque asegura que la función main() se llame solo
# cuando el script es ejecutado directamente.
if __name__ == "__main__":
    main()
