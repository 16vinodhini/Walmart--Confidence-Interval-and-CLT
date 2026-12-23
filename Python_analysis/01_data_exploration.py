Walmart Black Friday – Business Questions & Python Queries

1. Dataset Understanding

Q1. How many transactions and columns are available in the dataset?

print("Dataset shape:", df.shape)
df.head()

Q2. Are there any missing values?

df.isnull().sum()

Q3. Are there any duplicate records?

df.duplicated().sum()

Q4. What are the average, minimum and maximum purchase amounts?

df["Purchase"].agg(["mean", "min", "max"])

Q5. What is the statistical summary of customer purchases?

df["Purchase"].describe()

2. Customer Spending Analysis

Q6. Which gender has the highest average purchase amount?

df.groupby("Gender")["Purchase"].mean()

Q7. Does marital status show differences in average customer spending?

df.groupby("Marital_Status")["Purchase"].mean()

Q8. Which age group has the highest average purchase amount?

df.groupby("Age")["Purchase"].mean().sort_values(ascending=False)

Q9. Which age group has the highest number of transactions?

df["Age"].value_counts()

Q10. How many male and female customers are in the dataset?

df["Gender"].value_counts()

Q11. How are customers distributed by marital status?

df["Marital_Status"].value_counts()

Q12. Which product categories have the highest number of transactions?

df["Product_Category"].value_counts().head(10)

3. Exploratory Data Analysis (EDA)

Q13. How is the purchase amount distributed?

import matplotlib.pyplot as plt

plt.figure(figsize=(8,5))
plt.hist(df["Purchase"], bins=30)
plt.xlabel("Purchase Amount")
plt.ylabel("Frequency")
plt.title("Distribution of Purchase Amount")
plt.show()

Q14. Are there any outliers in purchase amounts?

plt.figure(figsize=(8,5))
plt.boxplot(df["Purchase"])
plt.title("Purchase Amount - Outlier Analysis")
plt.ylabel("Purchase Amount")
plt.show()

Q15. How does purchase behaviour vary by gender?

df.groupby("Gender")["Purchase"].describe()

Q16. How does purchase behaviour vary by age group?

df.groupby("Age")["Purchase"].mean().sort_values(ascending=False)

Q17. How does purchase behaviour vary by marital status?

df.groupby("Marital_Status")["Purchase"].mean()

Q18. What is the relationship between numerical variables?

df.corr(numeric_only=True)

4. Central Limit Theorem (CLT)

Q19. What happens when we repeatedly take random samples of 500 purchases?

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

Q20. How does the sampling distribution look for male and female customers?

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

5. Confidence Interval Analysis

Q21. What is the 95% confidence interval for female customers' average spending?

from scipy import stats

female = df[df["Gender"] == "F"]["Purchase"]

stats.t.interval(
    confidence=0.95,
    df=len(female)-1,
    loc=female.mean(),
    scale=stats.sem(female)
)

Q22. What is the 95% confidence interval for male customers' average spending?

male = df[df["Gender"] == "M"]["Purchase"]

stats.t.interval(
    confidence=0.95,
    df=len(male)-1,
    loc=male.mean(),
    scale=stats.sem(male)
)

Q23. How does the confidence interval change at 90%, 95% and 99% confidence levels for female customers?

for confidence in [0.90, 0.95, 0.99]:
    interval = stats.t.interval(
        confidence=confidence,
        df=len(female)-1,
        loc=female.mean(),
        scale=stats.sem(female)
    )

    print(confidence, interval)

Q24. What are the confidence intervals for different age groups?

for age in df["Age"].unique():
    age_data = df[df["Age"] == age]["Purchase"]

    interval = stats.t.interval(
        confidence=0.95,
        df=len(age_data)-1,
        loc=age_data.mean(),
        scale=stats.sem(age_data)
    )

    print(age, interval)

Q25. What is the 95% confidence interval for married and unmarried customers?

for status in df["Marital_Status"].unique():
    group = df[df["Marital_Status"] == status]["Purchase"]

    interval = stats.t.interval(
        confidence=0.95,
        df=len(group)-1,
        loc=group.mean(),
        scale=stats.sem(group)
    )

    print("Marital Status:", status)
    print("Confidence Interval:", interval)

6. Business Recommendations

Based on the analysis:

1. Develop targeted marketing campaigns for different customer segments.
2. Use age-group spending patterns to plan suitable promotions.
3. Study gender-wise purchasing patterns for personalized offers.
4. Consider loyalty programs and cashback offers to encourage repeat purchases.
5. Use product-category trends to support inventory planning.
6. Use confidence intervals to understand the uncertainty around average customer spending.

Project Objective

To analyze Walmart Black Friday customer purchasing behaviour using Python, Exploratory Data Analysis, the Central Limit Theorem and Confidence Intervals, and convert statistical findings into useful business insights.
