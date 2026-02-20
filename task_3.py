import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

np.random.seed(66)

original_data = np.random.exponential(scale=2, size=10000)

sample_means = []

for _ in range(3000):
    sample = np.random.choice(original_data, size=50)
    sample_means.append(np.mean(sample))

sample_means = np.array(sample_means)

plt.figure(figsize=(9,4))

plt.subplot(1,2,1)
sns.histplot(original_data, kde=True)
plt.title("Original Data (Right-Skewed)")

plt.subplot(1,2,2)
sns.histplot(sample_means, kde=True)
plt.title("Distribution of Sample Means (CLT)")

plt.tight_layout()
plt.show()