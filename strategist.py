# strategist.py
def generate_strategic_insights(demand_growth, inventory_status, supplier_risk, optimized_routes):
    print("\n📌 Strategic Recommendations for CSCO:\n")
    print(f"1. Demand is expected to grow by {demand_growth:.2f}% in the next 30 days. Ensure inventory policies adapt accordingly.")
    print(f"2. Current average inventory is {inventory_status:.2f} units. Monitor for understock risks.")
    print(f"3. Supplier '{supplier_risk.iloc[0]['supplier']}' has the highest risk. Evaluate alternatives.")
    print("4. Top 5 cost-effective logistics routes identified:")
    print(optimized_routes[['source', 'destination', 'total_cost']])
