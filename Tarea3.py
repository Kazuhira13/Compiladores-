palabras_reservadas = [
    "if", "else", "while", "for", "int", "float", "char",
    "return", "void", "true", "false"
]
operadores_dobles = {
    "==": "OPERADOR_DOBLE",
    "!=": "OPERADOR_DOBLE",
    "<=": "OPERADOR_DOBLE",
    ">=": "OPERADOR_DOBLE",
    "&&": "OPERADOR_DOBLE",
    "||": "OPERADOR_DOBLE"
}
operadores = {
    "=": "OPERADOR",
    "+": "OPERADOR",
    "-": "OPERADOR",
    "*": "OPERADOR",
    "/": "OPERADOR",
    "%": "OPERADOR",
    "<": "OPERADOR",
    "!": "OPERADOR"
}
delimitadores = {
    "(": "PAR_IZQ",
    ")": "PAR_DER",
    "{": "LLAVE_IZQ",
    "}": "LLAVE_DER",
    "[": "CORCH_IZQ",
    "]": "CORCH_DER",
    ";": "PUNTO_COMA",
    ",": "COMA"
}

def quitar_comentarios(texto):
    resultado = ""
    i = 0

    while i < len(texto):
        if i + 1 < len(texto) and texto[i] == "/" and texto[i + 1] == "/":
            i += 2
            while i < len(texto) and texto[i] != "\n":
                i += 1


        elif i + 1 < len(texto) and texto[i] == "/" and texto[i + 1] == "*":
            i += 2
            while i + 1 < len(texto) and not (texto[i] == "*" and texto[i + 1] == "/"):
                i += 1
            i += 2

        else:
            resultado += texto[i]
            i += 1

    return resultado


def analizar_lexico(texto):
    tokens = []
    i = 0

    while i < len(texto):
        c = texto[i]

        if c.isspace():
            i += 1
            continue

        if c.isalpha() or c == "_":
            lexema = ""
            while i < len(texto) and (texto[i].isalnum() or texto[i] == "_"):
                lexema += texto[i]
                i += 1

            if lexema in palabras_reservadas:
                tokens.append((lexema, "PALABRA_RESERVADA"))
            else:
                tokens.append((lexema, "IDENTIFICADOR"))

        elif c.isdigit():
            lexema = ""
            tiene_punto = False

            while i < len(texto) and (texto[i].isdigit() or texto[i] == "."):
                if texto[i] == ".":
                    if tiene_punto:  
                        break
                    tiene_punto = True
                lexema += texto[i]
                i += 1

            if tiene_punto:
                tokens.append((lexema, "NUM_REAL"))
            else:
                tokens.append((lexema, "NUM_ENTERO"))

        elif c == '"':
            lexema = '"'
            i += 1
            while i < len(texto) and texto[i] != '"':
                lexema += texto[i]
                i += 1

            if i < len(texto) and texto[i] == '"':
                lexema += '"'
                i += 1
                tokens.append((lexema, "CADENA"))
            else:
                tokens.append((lexema, "ERROR_CADENA_NO_CERRADA"))

        else:
            if i + 1 < len(texto):
                doble = texto[i] + texto[i + 1]
                if doble in operadores_dobles:
                    tokens.append((doble, operadores_dobles[doble]))
                    i += 2
                    continue

            if c in operadores:
                tokens.append((c, operadores[c]))
                i += 1

            elif c in delimitadores:
                tokens.append((c, delimitadores[c]))
                i += 1

            else:
                tokens.append((c, "ERROR_LEXICO"))
                i += 1

    return tokens


def mostrar_tabla(tokens):
    print("\nTABLA LEXEMA -> TOKEN")
    print("-" * 45)
    print("{:<5} {:<20} {:<20}".format("No.", "Lexema", "Token"))
    print("-" * 45)

    for i, (lexema, token) in enumerate(tokens, start=1):
        print("{:<5} {:<20} {:<20}".format(i, lexema, token))



if __name__ == "__main__":
    print("Ingrese el código fuente (finalice con una línea vacía):")

    lineas = []
    while True:
        linea = input()
        if linea == "":
            break
        lineas.append(linea)

    codigo = "\n".join(lineas)


    codigo_sin_comentarios = quitar_comentarios(codigo)


    tokens = analizar_lexico(codigo_sin_comentarios)


    mostrar_tabla(tokens)