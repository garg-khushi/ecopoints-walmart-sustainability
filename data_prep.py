import pandas as pd
import numpy as np
np.random.seed(42)
dates = pd.date_range(start='2025-06-01', periods=30)
products = ['Product_A', 'Product_B', 'Product_C']
# Generate sales data for each product
sales_data = []
for lam in [20, 35, 15]:
sales_data.extend(np.random.poisson(lam=lam, size=30))
sales_df = pd.DataFrame({
'date': np.repeat(dates, len(products)),
'product': products * len(dates),
'sales': sales_data
})
# Save to CSV (optional)
sales_df.to_csv('sales_data.csv', index=False)