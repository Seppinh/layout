"""
Autor: Giuseppe Americo Chavez Figari

Propósito: Analizar la fortaleza de las contraseñas.
Este proyecto me tomó bastante tiempo, aproximadamente 4 horas.
Conté con la ayuda de mi amigo, que es programador junior, para refinar
algunas de las funciones y hacer el código más eficiente.

"""

# Listas de caracteres que usaremos para evaluar la complejidad.
LOWER=["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
UPPER=["A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M", "N", "O", "P", "Q", "R", "S", "T", "U", "V", "W", "X", "Y", "Z"]
DIGITS=["0","1","2","3","4","5","6","7","8","9"]
SPECIAL=["!", "@", "#", "$", "%", "^", "&", "*", "(", ")", "-", "_", "=", "+", "[", "]", "{", "}", "|", ";", ":", """, """, ",", ".", "<", ">", "?", "/", "`", "~"]

def word_has_character(word, character_list):
    """
    Revisa cada caracter en la palabra para ver si se encuentra en la lista de caracteres.

    Parámetros:
        word: La palabra a verificar.
        character_list: La lista de caracteres contra la que se compara.

    Tipo de retorno:
        Boolean: Retorna True si algún caracter de la palabra está en la lista,
                 de lo contrario retorna False.
    """
    # Un bucle simple para revisar cada caracter. Si encontramos una coincidencia,
    # retornamos True de inmediato para ser más eficientes.
    for character in word:
        if character in character_list:
            return True
    return False

def word_in_file(word, filename, case_sensitive=False):
    """
    Lee un archivo en el que cada línea contiene una sola palabra y comprueba si la palabra
    pasada como parámetro se encuentra en el archivo.

    Parámetros:
        word (str): La palabra a buscar.
        filename (str): La ruta del archivo a leer.
        case_sensitive (bool): Si es True, la coincidencia distingue entre mayúsculas y minúsculas.
                               Si es False, no distingue. El valor predeterminado es False.

    Tipo de retorno:
        bool: True si la palabra se encuentra, False en caso contrario.
    """
    # Usamos un bloque try-except para manejar el caso de que el archivo no exista.
    # Mi amigo me sugirió usar 'with open(...)' porque maneja el cierre del archivo
    # automáticamente, lo cual es una buena práctica.
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                file_word = line.strip()
                if (case_sensitive and word == file_word) or \
                   (not case_sensitive and word.lower() == file_word.lower()):
                    return True
    except FileNotFoundError:
        print(f"Advertencia: El archivo '{filename}' no fue encontrado.")
    return False

def load_common_passwords(filenames):
    """
    Carga contraseñas desde una lista de archivos a un conjunto para búsqueda rápida.
    Al principio usaba una lista, pero mi amigo me recomendó usar un 'set'
    porque la búsqueda de elementos es mucho más rápida (casi instantánea).
    """
    common_password = set()
    for filename in filenames:
        try:
            with open(filename, "r", encoding="utf-8") as f:
                for line in f:
                    common_password.add(line.strip())
        except FileNotFoundError:
            print(f"Advertencia: El archivo '{filename}' no fue encontrado. Continuando sin él.")
    return common_password

def word_complexity(word):
    """
    Crea un valor numérico de complejidad basado en los tipos de caracteres que la palabra contiene.
    Se otorga un punto de complejidad por cada tipo de caracter (minúsculas, mayúsculas,
    dígitos y especiales) que la palabra contiene.
    """
    score = 0
    if word_has_character(word, LOWER):
        score += 1
    if word_has_character(word, UPPER):
        score += 1
    if word_has_character(word, DIGITS):
        score += 1
    if word_has_character(word, SPECIAL):
        score += 1
    return score

def password_strength(password, common_passwords, min_length=10, strong_length=16):
    """
    Determina la fortaleza de una contraseña, basándose en su complejidad, longitud
    y si es una contraseña común. Luego, imprime un mensaje con el resultado.
    Esta función fue la que más tiempo me llevó armar.
    """
    if word_complexity(password) == 4 and len(password) >= strong_length:
        score = 6
        msg = {
            6: "!Congratulations, you finished the game and reached the secret score!"
        }
        print(f"The strength of your password is: {score} {msg[score]}")

    # Primero, verificamos si la contraseña está en las listas de palabras comunes.
    # Si es así, la puntuación es 0, sin importar qué más contenga.
    if word_in_file(password, "wordlist.txt") or word_in_file(password, "toppasswords.txt"):
        score = 0
    else:
        # Si no es común, calculamos su complejidad.
        score = word_complexity(password)

    # Penalización por ser demasiado corta (menos de 8 caracteres es muy inseguro).
    if len(password) < 8:
        score = 0

    # Puntos extra por longitud. Esto incentiva contraseñas más largas.
    if len(password) >= strong_length:
        score += 2
    elif len(password) >= min_length:
        score += 1

    # Nos aseguramos de que la puntuación final esté siempre entre 0 y 5.
    # La función max(0, ...) previene puntuaciones negativas y min(..., 5)
    # establece el límite superior.
    #el nivel 6 sera un eater egg
    score = max(0, min(score, 5))

    msg = {
        0: "❌ Muy débil: contraseña común o demasiado corta.",
        1: "⚠️ Débil: fácil de adivinar.",
        2: "🟠 Media: mejora la longitud o mezcla de caracteres.",
        3: "🟡 Buena: decente, pero podría ser más segura.",
 4: "🟢 Fuerte: buena combinación de caracteres y longitud.",
 5: "🔒 Muy fuerte: excelente contraseña.",
        6: "Congratulations, you finished the game and reached the secret score!"
    }
    print(f"La fortaleza de tu contraseña es: {score} {msg[score]}")
    return score

def main():
    """
    Función principal que inicia el programa, carga los archivos necesarios
    y entra en un bucle para que el usuario pueda probar varias contraseñas.
    """
    print("Welcome to the password strength analyzer")
    # Definimos el comando para salir. Usar .lower() después simplifica la comprobación.
    quit_command = "q"
    print(f"When you're finished, type '{quit_command}' to exit the program.\n")

    # Cargamos las contraseñas comunes una sola vez al inicio para no repetir el proceso.
    common_passwords = load_common_passwords(["wordlist.txt", "toppasswords.txt"])

    while True:
        your_password = input("Enter your password: ")
        if your_password.lower() == quit_command:
            print("Goodbye!")
            break
        password_strength(your_password, common_passwords)

# Este es el punto de entrada estándar para un script de Python.
# El código dentro de este bloque solo se ejecuta cuando el archivo se corre
# directamente desde la terminal.
if __name__ == "__main__":
    main()