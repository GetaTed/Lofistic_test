# data_loader.py
import pandas as pd
import numpy as np
from datetime import timedelta

def generate_fake_demand_data():
    date_range = pd.date_range(start='2022-01-01', periods=700, freq='D')
    np.random.seed(42)
    demand = np.random.poisson(lam=100, size=len(date_range)) + np.sin(np.linspace(0, 40, len(date_range))) * 15
    data = pd.DataFrame({'date': date_range, 'demand': demand.astype(int)})
    return data

def generate_inventory_data():
    data = generate_fake_demand_data()
    data['inventory'] = 500 - data['demand'].cumsum() % 500
    return data

def generate_supplier_data():
    suppliers = ['A', 'B', 'C']
    np.random.seed(0)
    data = pd.DataFrame({
        'supplier': np.random.choice(suppliers, 100),
        'on_time_delivery_rate': np.random.uniform(70, 100, 100),
        'quality_score': np.random.uniform(1, 5, 100)
    })
    return data

def generate_logistics_data():
    cities = ['NY', 'LA', 'CHI', 'HOU', 'PHI']
    np.random.seed(1)
    routes = [(a, b) for a in cities for b in cities if a != b]
    df = pd.DataFrame(routes, columns=['source', 'destination'])
    df['distance'] = np.random.randint(100, 1000, len(df))
    df['cost_per_km'] = np.random.uniform(1.0, 2.0, len(df))
    return df
