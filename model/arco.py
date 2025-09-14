from dataclasses import dataclass

@dataclass(frozen=True)
class Arco:
    u: object   # Race
    v: object   # Race
    peso: int
