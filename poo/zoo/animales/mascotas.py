from typing_extensions import override

from zoo.animales.base import Animal
from zoo.utilidades import formatear_sonido


class Perro(Animal):
    raza: str

    def __init__(self, nombre: str, edad: int, raza: str) -> None:
        super().__init__(nombre, edad)
        self.raza = raza

    @override
    def sonido(self) -> str:
        return formatear_sonido("guau")

    @override
    def descripcion(self) -> str:
        return f"{super().descripcion()} y es un {self.raza}"


class Gato(Animal):
    es_independiente: bool

    def __init__(self, nombre: str, edad: int, es_independiente: bool = True) -> None:
        super().__init__(nombre, edad)
        self.es_independiente = es_independiente

    @override
    def sonido(self) -> str:
        return formatear_sonido("miau")

    @override
    def descripcion(self) -> str:
        caracter = "independiente" if self.es_independiente else "cariñoso"
        return f"{super().descripcion()} y es {caracter}"
