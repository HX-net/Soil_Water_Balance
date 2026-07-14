from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np


class SoilWaterPlotter:

    def __init__(self, engine, timeline):

        self.engine = engine

        self.timeline = timeline

    def plot(
        self,
        figsize_per_day=0.25,
        save_pdf=False,
        pdf_name="soil_water_balance.pdf"
    ):

        x = [p.x for p in self.timeline]

        y = [p.y for p in self.timeline]

        irrigation = [

            p

            for p in self.timeline

            if p.irrigation

        ]

        TAW = self.engine.soil.taw

        RAW = TAW - self.engine.soil.raw

        width = max(

            16,

            len(self.engine.results) * figsize_per_day

        )

        fig, ax = plt.subplots(

            figsize=(width, 6),

            constrained_layout=True

        )

        ax.axhspan(
            RAW,
            TAW,
            color="green",
            alpha=0.2
        )

        ax.axhspan(
            0,
            RAW,
            color="yellow",
            alpha=0.2
        )

        ax.axhspan(
            -100,
            0,
            color="red",
            alpha=0.2
        )

        ax.axhline(TAW, color="green", linestyle="--")

        ax.axhline(RAW, color="orange", linestyle="--")

        ax.axhline(0, color="red", linestyle="--")

        ax.plot(

            x,

            y,

            color="royalblue",

            linewidth=2.5

        )

        for p in irrigation:

            ax.scatter(

                p.x,

                p.y,

                color="dodgerblue",

                s=15,

                zorder=5

            )

        ax.set_xticks(

            np.arange(

                1,

                len(self.engine.results) + 2,

                1

            )

        )

        plt.setp(

            ax.get_xticklabels(),

            rotation=90,

            fontsize=8

        )

        ax.grid(
            axis="x",
            linestyle=":"
        )

        ax.grid(
            axis="y",
            linestyle="--"
        )

        ax.set_xlim(

            1,

            len(self.engine.results) + 1

        )

        ax.set_ylim(

            0,

            TAW * 1.05

        )

        ax.set_xlabel("Day")

        ax.set_ylabel("Available Water (m³/ha)")

        ax.set_title("Daily Soil Water Balance")

        if save_pdf:

            fig.savefig(

                pdf_name,

                dpi=300,

                bbox_inches="tight"

            )

        plt.show()

        return fig