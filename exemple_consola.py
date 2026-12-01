import sys

MISSATGE_ERROR = "Crida incorrecta. Utilitza 'exemple_consola [valor entre 1 i 9]"


def main(argv=None):
    arguments = sys.argv[1:] if argv is None else list(argv)
    if len(arguments) != 1 or arguments[0] not in "123456789" or len(arguments[0]) != 1:
        print(MISSATGE_ERROR)
        return

    digit = arguments[0]
    fila = digit * int(digit)
    for _ in range(int(digit)):
        print(fila)


if __name__ == "__main__":
    main()
