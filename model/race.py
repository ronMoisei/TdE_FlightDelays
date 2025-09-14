from dataclasses import dataclass
from datetime import date, time

@dataclass(eq=True, frozen=True)
class Race:
    raceId: int
    year: int
    round: int
    circuitId: int
    name: str
    date: date
    time: time
    url: str

    def __str__(self):
        return f"{self.year} - Round {self.round}: {self.name}"

    def __hash__(self) -> int:
        return hash(self.raceId)  # chiave univoca