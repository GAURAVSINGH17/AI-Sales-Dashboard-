import pandas as pd

class AIAnalyst:
    def __init__(self, df, daily_metrics):
        self.df = df
        self.daily_metrics = daily_metrics

    def generate_insights(self):
        """
        Simulates an AI generating insights based on heuristics.
        Returns a list of strings (insights).
        """
        insights = []
        
        if self.daily_metrics is None or self.df is None:
            return ["No data available for analysis."]

        # 1. Identify Low Conversion Stores (The "Red Flags")
        store_stats = self.daily_metrics.groupby('Store_ID').agg({
            'Conversion_Rate': 'mean',
            'Footfall': 'sum'
        }).reset_index()
        
        low_conversion_threshold = 5.0 # Example threshold
        problem_stores = store_stats[store_stats['Conversion_Rate'] < low_conversion_threshold]
        
        for _, row in problem_stores.iterrows():
            insights.append(f"🔴 **Alert:** Store `{row['Store_ID']}` has low conversion ({row['Conversion_Rate']:.1f}%) despite footfall of {int(row['Footfall'])}. **Action:** Check staff availability or stock levels.")

        # 2. Identify Anomalies (High Footfall but Low Sales)
        # We can look for specific days where this gap was huge
        for _, row in self.daily_metrics.iterrows():
            if row['Footfall'] > 300 and row['Units_Sold'] < 10:
                insights.append(f"⚠️ **Anomaly Detected:** On {row['Date'].strftime('%Y-%m-%d')}, Store `{row['Store_ID']}` had huge footfall ({row['Footfall']}) but only {row['Units_Sold']} sales. **Probable Cause:** System outage or event crowd with no intent to buy.")

        # 3. Identify Top Performing Category
        cat_stats = self.df.groupby('Category')['Revenue'].sum().reset_index().sort_values(by='Revenue', ascending=False)
        top_cat = cat_stats.iloc[0]
        insights.append(f"✅ **Trend:** `{top_cat['Category']}` is the top-performing category, contributing ₹{top_cat['Revenue']:,.0f} to total revenue.")

        # 4. Weekend vs Weekday analysis
        # (Simple logic: compare average revenue)
        self.daily_metrics['DayOfWeek'] = self.daily_metrics['Date'].dt.dayofweek
        weekend_avg = self.daily_metrics[self.daily_metrics['DayOfWeek'] >= 5]['Revenue'].mean()
        weekday_avg = self.daily_metrics[self.daily_metrics['DayOfWeek'] < 5]['Revenue'].mean()
        
        if weekend_avg > weekday_avg * 1.5:
             insights.append(f"📈 **Insight:** Weekend revenue is significantly higher ({weekend_avg/weekday_avg:.1f}x) than weekdays. **Recommendation:** Increase weekend staffing.")

        if not insights:
            insights.append("No critical anomalies detected today. Operations are normal.")

        return insights
