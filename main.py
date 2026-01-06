# Save as main.py
from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
class ForecastRequest(BaseModel):
product: str
periods: int
@app.post("/forecast")
def get_forecast(req: ForecastRequest):
if req.product not in models:
return {"error": "Product not found"}
model = models[req.product]
future = model.make_future_dataframe(periods=req.periods)
forecast = model.predict(future)
forecast_data = forecast[['ds', 'yhat']].tail(req.periods).to_dict(orient='records')
return {"forecast": forecast_data}
# To run: uvicorn main:app --reload