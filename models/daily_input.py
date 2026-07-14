from dataclasses import dataclass


@dataclass(slots=True)
class DailyInput:
    """
    Water balance inputs of one day.
    """

    day: int

    etc: float

    irrigation: float = 0

    rainfall: float = 0