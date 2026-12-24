from zoo.animales import Gato, Perro
from zoo.animales.base import Animal
from zoo.utilidades import contar_animales, presentar


def main() -> None:
    mascotas: list[Animal] = [
        Perro("Rex", 3, "pastor alemán"),
        Gato("Michi", 2, True),
    ]

    for mascota in mascotas:
        presentar(mascota)

    conteo = contar_animales(mascotas)
    print(f"Total por especie: {conteo}")


if __name__ == "__main__":
    main()
