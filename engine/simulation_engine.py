from __future__ import annotations

from typing import List

from models.soil import SoilProperties
from models.daily_input import DailyInput
from models.daily_state import DailyState


class SimulationEngine:
    """
    FAO-56 Daily Soil Water Balance Engine.

    This class performs the water balance simulation.

    The engine DOES NOT know anything about:

        • matplotlib
        • PDF
        • Charts
        • Excel

    It only performs physical calculations.
    """

    def __init__(self, soil: SoilProperties):

        self.soil = soil

        self.inputs: List[DailyInput] = []

        self.results: List[DailyState] = []

    # --------------------------------------------------

    def clear(self) -> None:

        """
        Remove previous simulation results.
        """

        self.results.clear()

    # --------------------------------------------------

    def add_input(self, daily: DailyInput) -> None:

        """
        Add one simulation day.
        """

        self.inputs.append(daily)

    # --------------------------------------------------

    def load_inputs(
        self,
        rows: List[DailyInput]
    ) -> None:

        """
        Load complete simulation data.
        """

        self.inputs = list(rows)

    # --------------------------------------------------

    def validate(self) -> None:

        """
        Validate all input data.
        """

        if not self.inputs:

            raise ValueError(
                "No simulation data loaded."
            )

        previous_day = 0

        for row in self.inputs:

            if row.day <= previous_day:

                raise ValueError(
                    "Days must be consecutive."
                )

            if row.etc < 0:

                raise ValueError(
                    "ETc cannot be negative."
                )

            if row.irrigation < 0:

                raise ValueError(
                    "Irrigation cannot be negative."
                )

            if row.rainfall < 0:

                raise ValueError(
                    "Rainfall cannot be negative."
                )

            previous_day = row.day
            
        # --------------------------------------------------
        
    def _clamp_storage(
        self,
        storage: float
    ) -> float:

        if storage < 0:

            return 0

        elif storage > self.soil.taw:

            return self.soil.taw

        return storage

    def simulate(self) -> List[DailyState]:
        """
        Run FAO-56 daily soil water balance simulation.

        Returns
        -------
        list[DailyState]
        """

        self.validate()

        self.clear()

        # Root Zone Depletion
        # Dr = 0.0
        
        storage = self.soil.taw

        for row in self.inputs:

            # مصرف ETc در طول روز
            before_irrigation = storage - row.etc

            before_irrigation = self._clamp_storage(
                before_irrigation
            )

            # آبیاری و بارش در انتهای روز
            storage = (
                before_irrigation
                + row.irrigation
                + row.rainfall
            )

            storage = self._clamp_storage(storage)

            depletion = self.soil.taw - storage

            stress = depletion > self.soil.raw

            self.results.append(
                DailyState(
                    day=row.day,
                    storage=storage,
                    depletion=depletion,
                    irrigation=row.irrigation,
                    rainfall=row.rainfall,
                    etc=row.etc,
                    stress=stress,
                    before_irrigation_storage=before_irrigation
                )
            )

        return self.results

        # --------------------------------------------------

    @property
    def taw(self) -> float:
        """
        Shortcut to Total Available Water.
        """

        return self.soil.taw

    # --------------------------------------------------

    @property
    def raw(self) -> float:
        """
        Shortcut to Readily Available Water.
        """

        return self.soil.raw

    # --------------------------------------------------

    @property
    def total_days(self) -> int:
        """
        Number of simulated days.
        """

        return len(self.results)

    # --------------------------------------------------

    @property
    def irrigation_days(self) -> list[int]:
        """
        Return all irrigation days.
        """

        return [
            state.day
            for state in self.results
            if state.irrigation > 0
        ]

    # --------------------------------------------------

    @property
    def stress_days(self) -> list[int]:
        """
        Return days under water stress.
        """

        return [
            state.day
            for state in self.results
            if state.stress
        ]

    # --------------------------------------------------

    @property
    def max_storage(self) -> float:
        """
        Maximum soil water storage.
        """

        if not self.results:
            return 0

        return max(
            state.storage
            for state in self.results
        )

    # --------------------------------------------------

    @property
    def min_storage(self) -> float:
        """
        Minimum soil water storage.
        """

        if not self.results:
            return 0

        return min(
            state.storage
            for state in self.results
        )

    # --------------------------------------------------

    @property
    def total_irrigation(self) -> float:
        """
        Total irrigation applied.
        """

        return sum(
            state.irrigation
            for state in self.results
        )

    # --------------------------------------------------

    @property
    def total_rainfall(self) -> float:
        """
        Total effective rainfall.
        """

        return sum(
            state.rainfall
            for state in self.results
        )

    # --------------------------------------------------

    @property
    def total_etc(self) -> float:
        """
        Total crop evapotranspiration.
        """

        return sum(
            state.etc
            for state in self.results
        )