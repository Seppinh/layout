"""
Randoms Numbers Program demostrating lits   
Author: Giuseppe Chavez Figari
Purpose:

"""
import random
def  append_random_number( number_lits, quantity=1):
    """
    append quantity randoms number onto the number lits between 0 and 100
    Parameters:
        number_lits: Lista de numeros
        Quantity: numeros aleatorios para agregar a la lista
    Return: 
        None
    """
    #bucle para agregar lista de numeros
    for i in range(quantity):
        random_number = random.uniform(0, 100)
        rounded = round(random_number, 1)
        number_lits.append(rounded)


def  append_random_words( words_lits, quantity=1):
    """
    append quantity randoms number onto the number lits between 0 and 100
    Parameters:
        words_lits: Lista de de palabras
        Quantity: palabras aleatorios para agregar a la lista
    Return: 
        None
    """
    words = [
    "sol", "luz", "camino", "viento", "mar", "montaña",
    "tiempo", "sueño", "fuerza", "cielo", "noche", "lluvia",
    "destino", "paso", "memoria", "eco", "fuego", "horizonte",
    "vida", "misterio", "claridad", "voz", "origen", "rumor",
    "reflejo", "pulso", "travesía", "silencio", "instante",
    "esperanza"]
                
    for i in range(quantity):
        random_word = random.choice(words)
        words_lits.append(random_word)


def main():
    number_list = [12.2, 75.1, 52.3]    
    print(f"numbers list: {number_list}")
    #lista de numeros
    append_random_number(number_list)
    print(f"Number:{number_list}")
    #aqui se agrega el 3 para que se agreguen 3 numeros más 
    #segun el codgio
    append_random_number(number_list, 3)
    print(f"Number:{number_list}")

    word_lits = []    

    append_random_words(word_lits)
    print(f"words list: {word_lits}")

    
    append_random_words(word_lits, 3)
    print(f"words list: {word_lits}")


if __name__ == "__main__":
    main()