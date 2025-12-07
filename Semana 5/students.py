import csv

def read_dictionary (filename, key_column_index):
    """lee el contenido del archivo csv en un diccionario compuesto 
        y regresa al diccionario

        Parametros:
            filename = el nombre del arcihvo csv para leer
            ker_column_index = el index del diccionario para poder 
                                las llaves en el diccionarios 
    
    Return: un diccionario compuesto que contiene el contenido
            del archivo csv
    """
    
    #crear un diccioanrio vacio 
    dictionary = {}

    #abrir el archivo csv
    with open(filename, "rt") as csv_file:
    
        #usar el modulo csv para crear el reader object
        reader = csv.reader(csv_file)

        #saltamos la primera linea 
        next(reader)

        #leer una linea a la vez en el archivo csv
        for row_list in reader :
            #recuperar los datos 
            key = row_list[key_column_index]
            #almacenar los datos dentrod del diccionario
            dictionary[key] = row_list
    #volver al diccioanrio
    return dictionary   


def main():

    #lee el archivo students.csv en un diccionario
    #el id students es la clave para el diccionario
    students_dictionary =  read_dictionary ("students.csv", 0)

    #obtener el id number del usuario
    id_number = input("Enter a student ID (xx-xxx-xxxx): ")

    #remueve todos los espacios de la entrada del usuario 
    id_number = id_number.replace("-", "")

    if id_number not in students_dictionary:
        print("No such student.")
        return

    #encuentra el id number del estudiante y imprime el nombre  
    value = students_dictionary[id_number]
    name =  value[1]
    print(name)







if __name__ == "__main__":
    main()