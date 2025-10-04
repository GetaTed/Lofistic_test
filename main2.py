# main.py

from data_loader import (
    generate_fake_demand_data,
    generate_inventory_data,
    generate_supplier_data,
    generate_logistics_data
)

from demand_model import DemandForecaster
from inventory_dashboard import plot_inventory
from logistics_optimizer import optimize_routes
from supplier_analysis import analyze_suppliers
from strategist import generate_strategic_insights
from utils import percent_growth

# ML Models
from ml_models.ml_modelsxgb_model import XGBModel
from ml_models.ml_modelsrf_model import RFModel
from ml_models.ml_modelsdl_model import DLModel
from ml_models.model_trainer import train_and_plot

import pandas as pd

def traditional_forecasting(demand_data):
    print("\n📈 Traditional Time Series Forecasting (Holt-Winters)\n")
    forecaster = DemandForecaster(demand_data)
    forecaster.train()
    forecast = forecaster.forecast(30)
    forecaster.plot_forecast(forecast)
    return forecast

def main():
    # -------------------------------
    # 1. Load All Data
    # -------------------------------
    print("📦 Loading data...\n")
    demand_data = generate_fake_demand_data()
    inventory_data = generate_inventory_data()
    supplier_data = generate_supplier_data()
    logistics_data = generate_logistics_data()

    # -------------------------------
    # 2. Traditional Forecasting
    # -------------------------------
    forecast = traditional_forecasting(demand_data)

    # -------------------------------
    # 3. ML-Based Forecasting
    # -------------------------------
    print("\n🧠 Machine Learning Forecasting Models\n")
    train_and_plot(XGBModel, demand_data, name="XGBoost")
    train_and_plot(RFModel, demand_data, name="Random Forest")
    train_and_plot(DLModel, demand_data, name="DL")

    # -------------------------------
    # 4. Inventory Visualization
    # -------------------------------
    print("\n📊 Plotting Inventory Dashboard\n")
    plot_inventory(inventory_data)

    # -------------------------------
    # 5. Supplier Risk Analysis
    # -------------------------------
    print("\n🔍 Supplier Analysis\n")
    supplier_risk = analyze_suppliers(supplier_data)
    print(supplier_risk)

    # -------------------------------
    # 6. Route Optimization
    # -------------------------------
    print("\n🚚 Route Optimization\n")
    optimized_routes = optimize_routes(logistics_data)
    print(optimized_routes)

    # -------------------------------
    # 7. Strategic Insights
    # -------------------------------
    print("\n📌 Strategic Insights for CSCO\n")
    demand_growth = percent_growth(forecast.values)
    avg_inventory = inventory_data['inventory'].mean()
    generate_strategic_insights(demand_growth, avg_inventory, supplier_risk, optimized_routes)

if __name__ == "__main__":
    main()
