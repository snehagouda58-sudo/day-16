import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

np.random.seed(42)

# Normal distribution (Heights)
heights = np.random.normal(loc=170, scale=10, size=1000)

# Right-skewed distribution (Incomes)
incomes = np.random.exponential(scale=50000, size=1000)

# Left-skewed distribution (Easy exam scores)
scores = 100 - np.random.exponential(scale=10, size=1000)

# Convert to Pandas Series
heights = pd.Series(heights)
incomes = pd.Series(incomes)
scores = pd.Series(scores)

# Function to compare mean and median
def analyze(data, name):
    mean = data.mean()
    median = data.median()
    
    print(f"{name}")
    print("Mean =", round(mean,2))
    print("Median =", round(median,2))
    
    if mean > median:
        print("Right-Skewed\n")
    elif mean < median:
        print("Left-Skewed\n")
    else:
        print("Normal Distribution\n")

# Analyze datasets
analyze(heights, "Heights")
analyze(incomes, "Incomes")
analyze(scores, "Scores")

# Plot histogram + KDE
plt.figure()
heights.plot(kind="hist", bins=30, density=True)
heights.plot(kind="kde")
plt.title("Normal Distribution - Heights")
plt.show()

plt.figure()
incomes.plot(kind="hist", bins=30, density=True)
incomes.plot(kind="kde")
plt.title("Right Skewed Distribution - Incomes")
plt.show()

plt.figure()
scores.plot(kind="hist", bins=30, density=True)
scores.plot(kind="kde")
plt.title("Left Skewed Distribution - Scores")
plt.show()
