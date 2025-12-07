import csv
from datetime import datetime

def read_dictionary(filename, key_column_index):
    """Lee el contenido de un archivo CSV en un diccionario
    y devuelve el diccionario.
    """
    dictionary = {}

    with open(filename, "rt") as csv_file:
        reader = csv.reader(csv_file)
        next(reader)
        for row in reader:
            if len(row) != 0:
                key = row[key_column_index]
                dictionary[key] = row

    return dictionary

def main():
    """
    Función principal que lee los productos, procesa una solicitud e imprime un recibo
    """
    PRODUCT_ID_INDEX = 0
    QUANTITY_INDEX = 1
    NAME_INDEX = 1
    PRICE_INDEX = 2
    SALES_TAX_RATE = 0.06

    try:
        products_dict = read_dictionary("products.csv", PRODUCT_ID_INDEX)

        print("Giuseppe´s Big Shop")
        print()

        with open("request.csv", "rt") as csv_file:
            reader = csv.reader(csv_file)
            next(reader)


            total_items = 0
            subtotal = 0

            print("Requested Items")
            for row in reader:
                try:
                    # Asegurarse de que la fila tiene la cantidad de columnas esperada.
                    if len(row) < 2:
                        print(f"Error: Fila ignorada por formato incorrecto: {row}")
                        continue

                    product_number = row[PRODUCT_ID_INDEX]
                    quantity = int(row[QUANTITY_INDEX])

                    if product_number in products_dict:
                        product_data = products_dict[product_number]
                        product_name = product_data[NAME_INDEX]
                        product_price = float(product_data[PRICE_INDEX])

                        # Imprime los detalles de cada producto solicitado.
                        print(f"{product_name}: {quantity} @ {product_price}")

                        # Acumula el total de artículos y el subtotal.
                        total_items += quantity
                        subtotal += quantity * product_price
                    else:
                        print(f"Error: producto desconocido - {product_number}")
                except (IndexError, ValueError) as e:
                    print(f"Error: No se pudo procesar la fila '{row}'. Causa: {e}")

        print()
        # Calcula el impuesto y el total final.
        sales_tax = subtotal * SALES_TAX_RATE
        total = subtotal + sales_tax

        # Imprime el resumen de la compra.
        print(f"Number of Items: {total_items}")
        print(f"Subtotal: {subtotal:.2f}")
        print(f"Sales Tax: {sales_tax:.2f}")
        print(f"Total: {total:.2f}")
        print("\nThank you for shopping at the Giuseppe´s Big Shop.")
        print(f"{datetime.now():%a %b %d %I:%M:%S %p %Y}")

    except FileNotFoundError:
        print("Error: No se encontró el archivo 'products.csv' o 'request.csv'.")
    except KeyError:
        # Este bloque se mantiene por si ocurre un KeyError en otro lugar.
        print("Error: Clave no encontrada durante el procesamiento.")

if __name__ == "__main__":
    main()
