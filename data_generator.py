import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
import os

# Create data directory if it doesn't exist
if not os.path.exists('data'):
    os.makedirs('data')

# Constants
STORES = [
    {'id': 'LENS-BLR-001', 'city': 'Bangalore', 'type': 'High Street'},
    {'id': 'LENS-BLR-002', 'city': 'Bangalore', 'type': 'Mall'},
    {'id': 'LENS-MUM-001', 'city': 'Mumbai', 'type': 'High Street'},
    {'id': 'LENS-MUM-002', 'city': 'Mumbai', 'type': 'Mall'},
    {'id': 'LENS-DEL-001', 'city': 'Delhi', 'type': 'High Street'},
    {'id': 'LENS-DEL-002', 'city': 'Delhi', 'type': 'High Street'},
    {'id': 'LENS-HYD-001', 'city': 'Hyderabad', 'type': 'Mall'},
    {'id': 'LENS-MAA-001', 'city': 'Chennai', 'type': 'Mall'},
    {'id': 'LENS-PUN-001', 'city': 'Pune', 'type': 'High Street'},
    {'id': 'LENS-KOL-001', 'city': 'Kolkata', 'type': 'Mall'},
]

CATEGORIES = ['Eyeglasses', 'Sunglasses', 'Contact Lenses', 'Accessories']

# Helper to generate data
def generate_data(days=30):
    data = []
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)
    
    current_date = start_date
    while current_date <= end_date:
        date_str = current_date.strftime('%Y-%m-%d')
        
        for store in STORES:
            # Base footfall varies by store type and weekend
            is_weekend = current_date.weekday() >= 5
            base_footfall = 100 if store['type'] == 'High Street' else 150
            if is_weekend:
                base_footfall *= 1.5
                
            # Random variation
            footfall = int(np.random.normal(base_footfall, 20))
            if footfall < 10: footfall = 10
            
            # Anomaly: Store LENS-BLR-002 sometimes has high footfall but low sales (simulation)
            if store['id'] == 'LENS-BLR-002' and random.random() < 0.1:
                footfall += 200 # Sudden spike
            
            total_sales_count = 0
            
            for cat in CATEGORIES:
                # Category popularity
                if cat == 'Eyeglasses':
                    units = int(footfall * random.uniform(0.1, 0.2)) # 10-20% conversion
                    price = random.uniform(1500, 5000)
                elif cat == 'Sunglasses':
                    units = int(footfall * random.uniform(0.05, 0.15))
                    price = random.uniform(1000, 8000)
                elif cat == 'Contact Lenses':
                    units = int(footfall * random.uniform(0.02, 0.08))
                    price = random.uniform(500, 2000)
                else: # Accessories
                    units = int(footfall * random.uniform(0.05, 0.1))
                    price = random.uniform(200, 1000)
                
                # Introduce some 0 sales days for analysis
                if random.random() < 0.05:
                    units = 0
                    
                revenue = round(units * price, 2)
                
                data.append({
                    'Date': date_str,
                    'Store_ID': store['id'],
                    'City': store['city'],
                    'Store_Type': store['type'],
                    'Footfall': footfall, # Daily footfall (repeated per category line)
                    'Category': cat,
                    'Units_Sold': units,
                    'Revenue': revenue
                })
        
        current_date += timedelta(days=1)
        
    return pd.DataFrame(data)

if __name__ == "__main__":
    print("Generating mock sales data...")
    df = generate_data()
    
    # Save to CSV
    output_path = 'data/sales_data.csv'
    df.to_csv(output_path, index=False)
    print(f"Data generated successfully! Saved to {output_path}")
    print(f"Total records: {len(df)}")
    print(df.head())
