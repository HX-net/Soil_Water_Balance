from models.soil import SoilProperties
from models.daily_input import DailyInput

from services.water_balance_service import WaterBalanceService


# ==========================================================
# Soil
# ==========================================================

soil = SoilProperties(

    field_capacity=0.38,

    permanent_wilting_point=0.26,

    root_depth=1.2,

    depletion_fraction=0.5

)

# ==========================================================
# Original Irrigation Schedule
# ==========================================================

schedule = [

    {"ETc":121.9, "Pe":23.6, "IR":98.3, "interval":10},
    {"ETc":128.5, "Pe":46.1, "IR":82.4, "interval":10},
    {"ETc":164.8, "Pe":28.9, "IR":135.9, "interval":10},

    {"ETc":182.3, "Pe":0.0, "IR":182.3, "interval":10},
    {"ETc":206.3, "Pe":18.9, "IR":187.4, "interval":10},
    {"ETc":275.4, "Pe":5.7, "IR":269.7, "interval":10},

    {"ETc":303.3, "Pe":0.0, "IR":303.3, "interval":10},
    {"ETc":306.6, "Pe":0.0, "IR":306.6, "interval":10},
    {"ETc":354.7, "Pe":0.0, "IR":354.7, "interval":10},

    {"ETc":333.1, "Pe":0.0, "IR":333.1, "interval":10},
    {"ETc":328.0, "Pe":0.0, "IR":328.0, "interval":10},
    {"ETc":352.3, "Pe":0.0, "IR":352.3, "interval":10},

    {"ETc":313.6, "Pe":0.0, "IR":313.6, "interval":10},
    {"ETc":309.0, "Pe":4.5, "IR":304.5, "interval":10},
    {"ETc":306.7, "Pe":0.0, "IR":306.7, "interval":10},

    {"ETc":255.2, "Pe":0.0, "IR":255.2, "interval":10},
    {"ETc":229.4, "Pe":0.0, "IR":229.4, "interval":10},
    {"ETc":222.5, "Pe":0.0, "IR":222.5, "interval":10},

    {"ETc":174.0, "Pe":0.0, "IR":174.0, "interval":10},
    {"ETc":147.9, "Pe":0.0, "IR":147.9, "interval":10},
    {"ETc":125.5, "Pe":0.0, "IR":125.5, "interval":10},

    {"ETc":99.3, "Pe":12.7, "IR":86.6, "interval":10},
    {"ETc":60.8, "Pe":5.9, "IR":54.9, "interval":10},

]

# ==========================================================
# Convert to DailyInput
# ==========================================================

daily_inputs = []

day = 1

for period in schedule:

    daily_etc = period["ETc"] / period["interval"]

    for i in range(period["interval"]):

        daily_inputs.append(

            DailyInput(

                day=day,

                etc=daily_etc,

                irrigation=period["IR"] if i == 0 else 0,

                rainfall=period["Pe"] if i == 0 else 0

            )

        )

        day += 1

# ==========================================================
# Run Simulation
# ==========================================================

service = WaterBalanceService(soil)

result = service.run(

    daily_inputs=daily_inputs,

    draw=True,

    save_pdf=True,

    pdf_name="Soil_Water_Balance.pdf"

)

# ==========================================================
# Statistics
# ==========================================================

stats = result["statistics"]

print(stats.summary())