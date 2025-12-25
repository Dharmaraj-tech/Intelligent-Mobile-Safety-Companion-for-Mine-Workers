from sensor_simulator import generate_sensor_data
from ml_hazard_model import HazardModel

model = HazardModel()

def process_data():
    data = generate_sensor_data()
    status = model.predict(
        data["gas_ppm"],
        data["temperature"],
        data["vibration"]
    )

    data["status"] = status

    if status == "HAZARD":
        data["alert"] = "⚠️ Dangerous condition detected!"
    else:
        data["alert"] = "✅ Environment normal"

    return data
