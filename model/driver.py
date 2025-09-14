from dataclasses import dataclass
from datetime import date

@dataclass(eq=True, frozen=True)
class Driver:
    driverId: int
    driverRef: str
    number: int | None
    code: str | None
    forename: str
    surname: str
    dob: date
    nationality: str
    url: str

    def __str__(self):
        return f"{self.forename} {self.surname} ({self.nationality})"
