import pandas as pd
import numpy as np

class SalesAnalyzer:
    def __init__(self, data_path):
        self.data_path = data_path
        self.df = None
        self.daily_metrics = None
        self.store_metrics = None

    def load_data(self):
        """Loads data from CSV."""
        try:
            self.df = pd.read_csv(self.data_path)
            # Ensure Date is datetime
            self.df['Date'] = pd.to_datetime(self.df['Date'])
            return True
        except FileNotFoundError:
            return False

    def clean_data(self):
        """
        Simulates data cleaning. 
        In a real scenario, this would handle missing values, duplicates, etc.
        For our mock data, we just ensure types.
        """
        if self.df is not None:
            # Handle potential missing values (if any were introduced)
            self.df['Units_Sold'] = self.df['Units_Sold'].fillna(0)
            self.df['Revenue'] = self.df['Revenue'].fillna(0)

            # Remove duplicates if any
            self.df = self.df.drop_duplicates()

    def calculate_metrics(self):
        """Calculates core KPIs."""
        if self.df is None: 
            return

        # Group by Date and Store for high-level metrics
        # Note: Footfall is repeated per category in our mock data structure
        # so we take the max footfall per store/date group to avoid summing it up

        daily_store_group = self.df.groupby(['Date', 'Store_ID', 'City', 'Store_Type'])

        self.daily_metrics = daily_store_group.agg({
            'Revenue': 'sum',
            'Units_Sold': 'sum',
            'Footfall': 'max' # Taking max because it's same for all rows of that day/store
        }).reset_index()

        # Calculate KPIs
        self.daily_metrics['Conversion_Rate'] = (self.daily_metrics['Units_Sold'] / self.daily_metrics['Footfall']) * 100
        self.daily_metrics['AOV'] = self.daily_metrics['Revenue'] / self.daily_metrics['Units_Sold']
        self.daily_metrics['AOV'] = self.daily_metrics['AOV'].fillna(0) # Handle divide by zero

    def get_kpis(self):
        """Returns overall summary metrics."""
        if self.daily_metrics is None: 
            return {}

        total_revenue = self.daily_metrics['Revenue'].sum()
        total_orders = self.daily_metrics['Units_Sold'].sum()
        total_footfall = self.daily_metrics['Footfall'].sum()

        avg_conversion = (total_orders / total_footfall) * 100 if total_footfall > 0 else 0
        avg_aov = total_revenue / total_orders if total_orders > 0 else 0

        return {
            'Total Revenue': total_revenue,
            'Total Orders': total_orders,
            'Total Footfall': total_footfall,
            'Avg Conversion': avg_conversion,
            'Avg AOV': avg_aov
        }

    def get_store_performance(self):
        """Returns performance metrics aggregated by store."""
        if self.daily_metrics is None: 
            return pd.DataFrame()

        store_stats = self.daily_metrics.groupby('Store_ID').agg({
            'Revenue': 'sum',
            'Units_Sold': 'sum',
            'Footfall': 'sum',
            'Conversion_Rate': 'mean', # Average daily conversion
            'AOV': 'mean'
        }).reset_index()

        return store_stats.sort_values(by='Revenue', ascending=False)