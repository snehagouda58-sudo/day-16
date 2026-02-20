import pandas as pd
import numpy as np

# Example dataset (you can replace this with your dataset)
np.random.seed(42)

data = np.random.normal(loc=50, scale=10, size=1000)

# Add extreme outliers manually
data = np.append(data, [120, 130, -10])

df = pd.DataFrame({"value": data})

print(df.head())

mu = df["value"].mean()
sigma = df["value"].std()

print("Mean (μ):", round(mu,2))
print("Standard Deviation (σ):", round(sigma,2))

df["z_score"] = (df["value"] - mu) / sigma