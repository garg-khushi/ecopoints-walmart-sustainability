from prophet import Prophet
products = ['Product_A', 'Product_B', 'Product_C']
models = {}
predictions = {}
# Train-test split: last 7 days for testing
train_df = sales_df[sales_df['date'] <= '2025-06-23']
test_df = sales_df[sales_df['date'] > '2025-06-23']
for product in products:
df = train_df[train_df['product'] == product][['date', 'sales']].rename(columns={'dat
model = Prophet(daily_seasonality=True)
model.fit(df)
future = model.make_future_dataframe(periods=7)
forecast = model.predict(future)
predictions[product] = forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].tail(7)
models[product] = model
from sklearn.metrics import mean_absolute_error
mae_scores = {}
for product in products:
y_true = test_df[test_df['product'] == product]['sales'].values
y_pred = predictions[product]['yhat'].values
mae = mean_absolute_error(y_true, y_pred)
mae_scores[product] = mae
print(mae_scores)