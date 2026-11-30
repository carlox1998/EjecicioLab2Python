from lab2.altavoz import Altavoz


def main() -> None:
    altavoz = Altavoz("Salón", 30)

    print(altavoz.nombre)
    print(altavoz.volumen)
    print(altavoz.encendido)

    altavoz.nombre = ""
    altavoz.volumen = -50
    
    altavoz.volumen = True
    altavoz.encender()

    print(altavoz.nombre)
    print(altavoz.volumen)
    print(altavoz.encendido)
    
    altavoz.nombre = "Cocina    "
    altavoz.volumen = "Hola"
    altavoz.apagar()

    print(altavoz.nombre)
    print(altavoz.volumen)
    print(altavoz.encendido)
    
    
    print("Otra cosa")
    altavoz.volumen = 100
    
    print(altavoz.volumen)


if __name__ == "__main__":
    main()