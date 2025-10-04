# demand_model.py
import matplotlib.pyplot as plt
from statsmodels.tsa.holtwinters import ExponentialSmoothing

class DemandForecaster:
    def __init__(self, data):
        self.data = data.set_index('date')
        self.model = None

    def train(self):
        self.model = ExponentialSmoothing(
            self.data['demand'],
            seasonal='add',
            seasonal_periods=7,
            trend='add'
        ).fit()

    def forecast(self, steps=30):
        return self.model.forecast(steps)

    def plot_forecast(self, forecast):
        plt.figure(figsize=(12, 5))
        plt.plot(self.data['demand'], label='Historical Demand')
        plt.plot(forecast.index, forecast.values, label='Forecast', color='red')
        plt.title("Demand Forecast")
        plt.legend()
        plt.tight_layout()
        plt.show()
