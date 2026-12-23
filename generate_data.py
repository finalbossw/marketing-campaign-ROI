from pathlib import Path
import numpy as np
import pandas as pd

rng = np.random.default_rng(29)
n = 1200
channels = rng.choice(["Email","Social","Search","Display","Affiliate"], n)
segments = rng.choice(["New","Returning","Loyal"], n, p=[.4,.35,.25])
spend = rng.gamma(3.0, 45.0, n).round(2)
impressions = (spend*rng.uniform(70,180,n)).astype(int)
click_rate = np.select([channels=="Email",channels=="Search",channels=="Social"],[.075,.055,.035],default=.022)
clicks = rng.binomial(impressions, np.clip(click_rate,0,1))
conv_rate = np.select([segments=="Loyal",segments=="Returning"],[.095,.055],default=.025)
conversions = rng.binomial(clicks, conv_rate)
avg_order = rng.normal(72,18,n).clip(12,220)
revenue = (conversions*avg_order).round(2)
df = pd.DataFrame({"campaign_id":[f"CMP-{i:04d}" for i in range(n)],
 "date":rng.choice(pd.date_range("2025-01-01","2025-12-31"),n),
 "channel":channels,"segment":segments,"spend":spend,"impressions":impressions,
 "clicks":clicks,"conversions":conversions,"revenue":revenue})
df["date"] = pd.to_datetime(df.date)
Path("data").mkdir(exist_ok=True)
df.to_csv("data/campaigns.csv",index=False)
print("Created data/campaigns.csv")
