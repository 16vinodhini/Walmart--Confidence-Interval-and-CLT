# Central Limit Theorem (CLT)

Q1. What happens when we repeatedly take random samples of 500 purchases?

import numpy as np

sample_means = []

for i in range(1000):
    sample = df["Purchase"].sample(n=500, replace=True)
    sample_means.append(sample.mean())

plt.figure(figsize=(8,5))
plt.hist(sample_means, bins=30)
plt.title("Central Limit Theorem - Sampling Distribution")
plt.xlabel("Sample Mean")
plt.ylabel("Frequency")
plt.show()

Q2. How does the sampling distribution look for male and female customers?

for gender in df["Gender"].unique():
    gender_data = df[df["Gender"] == gender]["Purchase"]
    means = []

    for i in range(1000):
        sample = gender_data.sample(n=500, replace=True)
        means.append(sample.mean())

    plt.hist(means, bins=30, alpha=0.5, label=gender)

plt.title("CLT - Gender-wise Sampling Distribution")
plt.xlabel("Sample Mean")
plt.ylabel("Frequency")
plt.legend()
plt.show()
