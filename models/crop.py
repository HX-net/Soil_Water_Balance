from dataclasses import dataclass


@dataclass(slots=True)
class Crop:
    """
    Crop information.
    """

    name: str

    root_depth: float

    depletion_fraction: float = 0.5