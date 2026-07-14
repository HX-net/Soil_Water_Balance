from __future__ import annotations

from engine.simulation_engine import SimulationEngine


class SimulationStatistics:

    def __init__(self, engine: SimulationEngine):

        self.engine = engine

    @property
    def total_days(self) -> int:

        return len(self.engine.results)

    @property
    def total_irrigation(self) -> float:

        return sum(
            x.irrigation
            for x in self.engine.results
        )

    @property
    def total_rainfall(self) -> float:

        return sum(
            x.rainfall
            for x in self.engine.results
        )

    @property
    def total_etc(self) -> float:

        return sum(
            x.etc
            for x in self.engine.results
        )

    @property
    def stress_days(self) -> list[int]:

        return [
            x.day
            for x in self.engine.results
            if x.stress
        ]

    @property
    def stress_count(self) -> int:

        return len(self.stress_days)

    @property
    def stress_percent(self) -> float:

        if self.total_days == 0:
            return 0.0

        return (
            self.stress_count
            / self.total_days
        ) * 100

    @property
    def max_storage(self) -> float:

        return max(
            x.storage
            for x in self.engine.results
        )

    @property
    def min_storage(self) -> float:

        return min(
            x.storage
            for x in self.engine.results
        )

    @property
    def average_storage(self) -> float:

        return sum(
            x.storage
            for x in self.engine.results
        ) / self.total_days

    @property
    def max_depletion(self) -> float:

        return max(
            x.depletion
            for x in self.engine.results
        )

    @property
    def min_depletion(self) -> float:

        return min(
            x.depletion
            for x in self.engine.results
        )

    def summary(self) -> dict:

        return {

            "days": self.total_days,

            "total_irrigation": self.total_irrigation,

            "total_rainfall": self.total_rainfall,

            "total_etc": self.total_etc,

            "stress_days": self.stress_count,

            "stress_percent": self.stress_percent,

            "max_storage": self.max_storage,

            "min_storage": self.min_storage,

            "average_storage": self.average_storage,

            "max_depletion": self.max_depletion,

            "min_depletion": self.min_depletion,
        }