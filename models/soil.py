from dataclasses import dataclass


@dataclass(slots=True)
class SoilProperties:
    """
    Soil hydraulic properties.
    """

    field_capacity: float          # m³/m³

    permanent_wilting_point: float # m³/m³

    root_depth: float              # m

    area: float = 10000            # m²

    depletion_fraction: float = 0.5

    @property
    def taw(self) -> float:
        """
        Total Available Water (m³)
        """

        return (
            (self.field_capacity -
             self.permanent_wilting_point)
            *
            self.root_depth
            *
            self.area
        )

    @property
    def raw(self) -> float:
        """
        Readily Available Water (m³)
        """

        return self.taw * self.depletion_fraction