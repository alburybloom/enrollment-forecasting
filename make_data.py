import pandas as pd, numpy as np, os
os.makedirs('data/synthetic', exist_ok=True)
idx = pd.period_range('2015Q1','2025Q4', freq='Q').to_timestamp()
trend = pd.Series(range(len(idx)), index=idx)*10
season = 200*np.sin(2*np.pi*(idx.quarter)/4)
noise = np.random.normal(0,50,len(idx))
enroll = 5000 + trend + season + noise
pd.DataFrame({'date': idx, 'enrollment': enroll}).to_csv('data/synthetic/enrollment_by_term.csv', index=False)
print('Wrote data/synthetic/enrollment_by_term.csv')