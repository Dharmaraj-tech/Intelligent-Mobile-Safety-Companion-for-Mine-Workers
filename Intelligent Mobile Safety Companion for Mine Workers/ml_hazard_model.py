import numpy as np
from sklearn.ensemble import IsolationForest

class HazardModel:
    def __init__(self):
        self.model = IsolationForest(contamination=0.1)
        self.train()

    def train(self):
        normal_data = np.random.normal(
            loc=[50, 30, 2],
            scale=[10, 5, 1],
            size=(300, 3)
        )
        self.model.fit(normal_data)

    def predict(self, gas, temp, vibration):
        prediction = self.model.predict([[gas, temp, vibration]])
        return "HAZARD" if prediction[0] == -1 else "SAFE"
