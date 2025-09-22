import pandas as pd
from statsmodels.tsa.statespace.sarimax import SARIMAX
df = pd.read_csv('data/synthetic/enrollment_by_term.csv', parse_dates=['date']).set_index('date')
model = SARIMAX(df['enrollment'], order=(1,1,1), seasonal_order=(1,1,1,4))
res = model.fit(disp=False)
fc = res.get_forecast(steps=8).predicted_mean
fc.to_csv('forecast_enrollment.csv', header=['forecast'])
print('Saved forecast_enrollment.csv')