from engine.simulation_engine import SimulationEngine
from engine.statistics import SimulationStatistics
from visualization.timeline_builder import TimelineBuilder
from visualization.plotter import SoilWaterPlotter


class WaterBalanceService:

    def __init__(self, soil):

        self.engine = SimulationEngine(soil)

    def run(
        self,
        daily_inputs,
        draw=True,
        save_pdf=False,
        pdf_name="soil_water_balance.pdf"
    ):

        self.engine.load_inputs(daily_inputs)

        self.engine.simulate()

        statistics = SimulationStatistics(self.engine)

        timeline = None
        figure = None

        if draw:

            timeline = TimelineBuilder(self.engine).build()

            plotter = SoilWaterPlotter(
                self.engine,
                timeline
            )

            figure = plotter.plot(
                save_pdf=save_pdf,
                pdf_name=pdf_name
            )
            
        return {

            "results": self.engine.results,

            "timeline": timeline,

            "statistics": statistics,

            "figure": figure

        }   