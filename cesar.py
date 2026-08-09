# Cifrado Cesar - Taller 1 SI3006 Ciberseguridad

# Alfabeto español de 27 letras
ALFABETO = "abcdefghijklmnñopqrstuvwxyz"

# Diccionario de las 300 palabras mas comunes del espanol.
PALABRAS_COMUNES = [
    "de", "la", "que", "el", "en", "y", "a", "los", "se", "del",
    "las", "un", "por", "con", "no", "una", "su", "para", "es", "al",
    "lo", "como", "mas", "o", "pero", "sus", "le", "ha", "me", "si",
    "sin", "sobre", "este", "ya", "entre", "cuando", "todo", "esta", "ser", "son",
    "dos", "tambien", "fue", "habia", "era", "muy", "años", "hasta", "desde", "mi",
    "porque", "solo", "han", "yo", "hay", "vez", "puede", "todos", "asi", "nos",
    "ni", "parte", "tiene", "uno", "donde", "bien", "tiempo", "mismo", "ese", "ahora",
    "cada", "e", "vida", "otro", "despues", "te", "otros", "aunque", "esa", "eso",
    "hace", "otra", "gobierno", "tan", "durante", "siempre", "dia", "tanto", "ella", "tres",
    "dijo", "sido", "gran", "pais", "segun", "menos", "mundo", "año", "antes", "estado",
    "contra", "sino", "forma", "caso", "nada", "hacer", "general", "estaba", "poco", "tener",
    "ejemplo", "trabajo", "sera", "historia", "muchos", "cuatro", "mientras", "hombre", "algunos", "nunca",
    "manera", "hoy", "decir", "nueva", "tal", "cual", "algo", "mayor", "todas", "mejor",
    "gente", "casa", "agua", "cosas", "luego", "lugar", "momento", "ciudad", "nombre", "mujer",
    "grupo", "medio", "cinco", "hecho", "primera", "primer", "nuevo", "cierto", "pues", "mucho",
    "poder", "dentro", "cosa", "muchas", "ver", "alguna", "tipo", "punto", "dice", "hombres",
    "mano", "aqui", "alto", "veces", "nivel", "final", "hacia", "cuenta", "tras", "embargo",
    "sistema", "proceso", "social", "publico", "politica", "empresa", "servicio", "informacion", "datos", "red",
    "seguridad", "usuario", "persona", "personas", "equipo", "control", "acceso", "sistemas", "programa", "codigo",
    "clave", "archivo", "texto", "palabra", "palabras", "letra", "letras", "numero", "numeros", "mensaje",
    "valor", "orden", "lista", "prueba", "error", "resultado", "cambio", "estudio", "escuela", "universidad",
    "clase", "curso", "alumno", "profesor", "libro", "papel", "mesa", "puerta", "calle", "campo",
    "centro", "norte", "sur", "mar", "sol", "luz", "aire", "tierra", "fuego", "color",
    "blanco", "negro", "rojo", "verde", "padre", "madre", "hijo", "hija", "hermano", "amigo",
    "familia", "niño", "niña", "señor", "señora", "joven", "viejo", "antiguo", "grande", "pequeño",
    "largo", "corto", "bajo", "fuerte", "noche", "tarde", "mañana", "semana", "mes", "hora",
    "minuto", "siglo", "pasado", "futuro", "presente", "pensar", "saber", "poner", "salir", "llegar",
    "pasar", "dejar", "seguir", "quedar", "venir", "hablar", "llevar", "dar", "ir", "estar",
    "haber", "mirar", "buscar", "existir", "entrar", "trabajar", "escribir", "leer", "vivir", "sentir",
    "tratar", "contar", "empezar", "esperar", "servir", "mil", "ciento", "primero", "segundo", "ultimo",
]


def quitar_tilde(caracter):
    """Devuelve la letra sin tilde. Se aplica siempre en minuscula."""
    if caracter == 'á':
        return 'a'
    if caracter == 'é':
        return 'e'
    if caracter == 'í':
        return 'i'
    if caracter == 'ó':
        return 'o'
    if caracter == 'ú' or caracter == 'ü':
        return 'u'
    return caracter


def cesar(texto, clave, descifrar):
    """Cifra o descifra.

    descifrar = False  cifra con la clave tal cual.
    descifrar = True   voltea el signo de la clave y descifra.
    """
    if descifrar:
        clave = clave * -1
    texto_salida = ""
    for caracter in texto:
        fue_mayus = False
        if caracter.isalpha():
            if caracter.isupper():
                caracter = caracter.lower()
                fue_mayus = True
            caracter = quitar_tilde(caracter)
            # Si la letra no esta en el alfabeto la dejo igual, probablemente sea puntuacion o un caracter especial.
            if caracter not in ALFABETO:
                texto_salida += caracter.upper() if fue_mayus else caracter
                continue
            posicion = ALFABETO.index(caracter)
            posicion_nueva = (posicion + clave) % len(ALFABETO)
            letra_guardar = ALFABETO[posicion_nueva]
            if fue_mayus:
                letra_guardar = letra_guardar.upper()
            texto_salida += letra_guardar
        else:
            texto_salida += caracter
    return texto_salida


def puntuar(texto_descifrado):
    """Cuenta las palabras que estan en el diccionario."""
    puntaje = 0
    palabra = ""
    for caracter in texto_descifrado.lower():
        if caracter.isalpha():
            palabra += quitar_tilde(caracter)
        else:
            # Corto la palabra en todo lo que no sea letra, si no "de,la" queda "dela"
            if palabra in PALABRAS_COMUNES:
                puntaje += 1
            palabra = ""
    if palabra in PALABRAS_COMUNES:
        puntaje += 1
    return puntaje


def fuerza_bruta(texto_cifrado):
    """Prueba las 27 claves y las ordena por puntaje."""
    resultados = []
    for clave in range(len(ALFABETO)):
        texto_descifrado = cesar(texto_cifrado, clave, True)
        resultados.append((puntuar(texto_descifrado), clave, texto_descifrado))
    # De mayor a menor puntaje, si empatan queda primero el que se probo primero
    resultados.sort(key=lambda r: -r[0])
    return resultados


def pedir_clave():
    while True:
        try:
            clave = int(input("ingrese la clave (numero entero): "))
            return clave % len(ALFABETO)
        except ValueError:
            print("  -> La clave debe ser un numero entero. Intente de nuevo.")

def main():
    while True:
        print("\n=========== CIFRADO CESAR ===========")
        print("1. Cifrar un texto")
        print("2. Descifrar con una clave conocida")
        print("3. Descifrar por fuerza bruta (ordenado por probabilidad)")
        print("4. Salir")
        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            texto = input("ingrese el texto que desea cifrar: ")
            clave = pedir_clave()
            print("\nTexto cifrado:")
            print(cesar(texto, clave, False))

        elif opcion == "2":
            texto = input("ingrese el texto que desea descifrar: ")
            clave = pedir_clave()
            print("\nTexto descifrado:")
            print(cesar(texto, clave, True))

        elif opcion == "3":
            texto = input("ingrese el texto que desea descifrar: ")
            resultados = fuerza_bruta(texto)
            # Primero la mas probable y despues todas
            mejor = resultados[0]
            if mejor[0] > 0:
                print("\n>>> Palabra mas probable <<<")
                print("Clave %d | palabras reconocidas: %d" % (mejor[1], mejor[0]))
                print(mejor[2])
            else:
                print("\nNinguna clave produjo palabras del diccionario.")
            print("\nTodos los resultados (mayor a menor coincidencia):")
            print("-------------------------------")
            for puntaje, clave, texto_descifrado in resultados:
                print("Clave %2d | palabras reconocidas: %2d | %s"
                      % (clave, puntaje, texto_descifrado))
            print("-------------------------------")

        elif opcion == "4":
            print("Saliendo...")
            break

        else:
            print("Opcion no valida.")


if __name__ == "__main__":
    main()
