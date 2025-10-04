# supplier_analysis.py
def analyze_suppliers(df):
    grouped = df.groupby('supplier').agg({
        'on_time_delivery_rate': 'mean',
        'quality_score': 'mean'
    }).reset_index()

    grouped['risk_score'] = 100 - grouped['on_time_delivery_rate'] + (5 - grouped['quality_score']) * 5
    return grouped.sort_values(by='risk_score', ascending=False)
