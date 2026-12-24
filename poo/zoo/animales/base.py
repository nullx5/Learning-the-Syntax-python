from typing_extensions import override

from zoo.utilidades import formatear_sonido


class Animal:
    nombre: str
    edad: int

    def __init__(self, nombre: str, edad: int) -> None:
        self.nombre = nombre
        self.edad = edad

    def sonido(self) -> str:
        return formatear_sonido("...")

    def descripcion(self) -> str:
        return f"{self.nombre} ({self.edad} años) dice {self.sonido()}"

    @override
    def __repr__(self) -> str:
        return f"{type(self).__name__}({self.nombre!r}, {self.edad})"
