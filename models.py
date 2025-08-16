from dataclasses import dataclass, field
from datetime import date


@dataclass
class VacationPeriod:
    start: date
    end: date


@dataclass
class Employee:
    id: int
    name: str
    vacation_schedule: list[VacationPeriod] = field(default_factory=list)
