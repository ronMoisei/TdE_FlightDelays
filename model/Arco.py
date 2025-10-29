from dataclasses import dataclass

from model.product import Product


@dataclass
class Arco:
    prodottoA: Product  # Rinominato da aeroportoP
    prodottoB: Product  # Rinominato da aeroportoD
    peso: int