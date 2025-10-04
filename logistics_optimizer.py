# logistics_optimizer.py
def optimize_routes(df):
    df['total_cost'] = df['distance'] * df['cost_per_km']
    optimized = df.sort_values(by='total_cost').head(5)
    return optimized
