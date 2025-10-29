from dataclasses import dataclass

@dataclass
class Product:
    product_id: int      #
    product_name: str    #
    brand_id: int        #
    category_id: int     #
    model_year: int      #
    list_price: float    # (uso float per i prezzi)

    def __str__(self):
        # Restituisce il nome del prodotto per una facile lettura
        return self.product_name

    def __hash__(self):
        # Usa la chiave primaria per l'hashing, come per Airport.ID
        return hash(self.product_id)