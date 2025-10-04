# inventory_dashboard.py
import matplotlib.pyplot as plt

def plot_inventory(data):
    plt.figure(figsize=(12, 5))
    plt.plot(data['date'], data['inventory'], label='Inventory Level', color='green')
    plt.title("Real-Time Inventory Dashboard")
    plt.xlabel("Date")
    plt.ylabel("Inventory")
    plt.legend()
    plt.tight_layout()
    plt.show()
