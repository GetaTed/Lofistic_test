# utils.py
def percent_growth(series):
    return ((series[-1] - series[0]) / series[0]) * 100
