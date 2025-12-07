def read_list(filename):
    """
    Leer el contenido de un archivo de texto en una lista y devolver la lista que contiene las líneas de texto.

    Parámetro filename: el nombre del archivo de texto a leer.
    Devolver: una lista de cadenas.
    """

    #crear una lista vacia para las lineas del texto
    #provenientes del archivo txt
    text_lits = []

    #abrir el archivo en modo lectura
    #y usamos las variable txt_file
    with open(filename, 'r') as text_file:

        #leer cada linea del archivo
        for line in text_file:

            #Limpiar los espacioas que existan
            #provenientes del principio y final de als lineas
            clean_line = line.strip()

            #agregar la linea limpia a la lista
            #de lineas de texto
            text_lits.append(clean_line)

    #regresamos a la lista el contenido de las lineas de txt
    return text_lits

def main():
    #lee el contenido de el arcivo txt
    #llamado provinces.txt en una lista llamada provinces_list
    provinces_list = read_list("provinces.txt")

    #imprimir la lista de provincias
    print(provinces_list)

    #eliminar el primer elemento de la lista
    provinces_list.pop(0)
    
    #eliminar el ultimo elemento de la lista
    provinces_list.pop()

    #reemplazamos todas las apariciones de AB con Alberta
    for i in range(len(provinces_list)):
        if provinces_list[i] == "AB":
            provinces_list[i] = "Alberta"

    # Contar cuantas veces aparece "Alberta" en la lista modificada.
    # Se busca "Alberta" sin el \n porque el .strip() lo eliminó.
    count = provinces_list.count("Alberta")
    print(f"\nAlberta occurs {count} times in the modified list.")
    


if __name__ == "__main__":
    main()
    
