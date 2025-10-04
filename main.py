# main.py
from data_loader import generate_fake_demand_data, generate_inventory_data, generate_supplier_data, generate_logistics_data
from demand_model import DemandForecaster
from inventory_dashboard import plot_inventory
from logistics_optimizer import optimize_routes
from supplier_analysis import analyze_suppliers
from strategist import generate_strategic_insights
from utils import percent_growth

import pandas as pd

def main():
    # Load Data
    demand_data = generate_fake_demand_data()
    inventory_data = generate_inventory_data()
    supplier_data = generate_supplier_data()
    logistics_data = generate_logistics_data()

    # Forecast Demand
    forecaster = DemandForecaster(demand_data)
    forecaster.train()
    forecast = forecaster.forecast(30)
    forecaster.plot_forecast(forecast)

    # Inventory Dashboard
    plot_inventory(inventory_data)

    # Supplier Analysis
    supplier_risk = analyze_suppliers(supplier_data)

    # Route Optimization
    optimized_routes = optimize_routes(logistics_data)

    # Strategic Insights
    demand_growth = percent_growth(forecast.values)
    avg_inventory = inventory_data['inventory'].mean()
    generate_strategic_insights(demand_growth, avg_inventory, supplier_risk, optimized_routes)

if __name__ == "__main__":
    main()
