from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from zoo.animales.base import Animal


def formatear_sonido(palabra: str) -> str:
    return f"«{palabra}»"


def contar_animales(animales: list[Animal]) -> dict[str, int]:
    conteo: dict[str, int] = {}
    for animal in animales:
        especie = type(animal).__name__
        conteo[especie] = conteo.get(especie, 0) + 1
    return conteo


def presentar(animal: Animal) -> None:
    print(f"{animal!r} -> {animal.descripcion()}")
