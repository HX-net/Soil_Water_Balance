from dataclasses import dataclass


@dataclass(slots=True)
class DailyState:
    """
    Simulation output of one day.
    """

    day: int

    depletion: float

    storage: float
    
    irrigation: float

    rainfall: float

    etc: float

    stress: bool
    
    before_irrigation_storage: float