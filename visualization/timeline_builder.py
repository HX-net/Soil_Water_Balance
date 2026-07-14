from __future__ import annotations

from dataclasses import dataclass

from engine.simulation_engine import SimulationEngine


@dataclass(slots=True)
class TimelinePoint:
    """
    One drawable point of the soil water curve.
    """

    x: float
    y: float

    irrigation: bool = False
    stress: bool = False


class TimelineBuilder:

    def __init__(self, engine: SimulationEngine):

        self.engine = engine

    def build(self) -> list[TimelinePoint]:

        if not self.engine.results:

            raise RuntimeError(
                "Simulation has not been executed."
            )

        points: list[TimelinePoint] = []
        
        previous_storage = self.engine.soil.taw

        for state in self.engine.results:

            # ابتدای روز
            points.append(
                TimelinePoint(
                    x=state.day,
                    y=previous_storage
                )
            )

            # پایان روز قبل از آبیاری
            points.append(
                TimelinePoint(
                    x=state.day + 0.999,
                    y=state.before_irrigation_storage,
                    stress=state.stress
                )
            )

            # جهش عمودی آبیاری
            if state.irrigation > 0 or state.rainfall > 0:

                points.append(
                    TimelinePoint(
                        x=state.day + 0.999,
                        y=state.storage,
                        irrigation=True
                    )
                )

            previous_storage = state.storage

        return points