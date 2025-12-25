import random
import time
import pandas as pd

def generate_sensor_data():
    data = {
        "gas_ppm": random.uniform(10, 400),        # toxic gas level
        "temperature": random.uniform(15, 60),     # °C
        "vibration": random.uniform(0.1, 10),      # Richter scale
        "x_location": random.uniform(0, 100),
        "y_location": random.uniform(0, 100),
        "timestamp": time.time()
    }
    return data

if __name__ == "__main__":
    while True:
        print(generate_sensor_data())
        time.sleep(2)
