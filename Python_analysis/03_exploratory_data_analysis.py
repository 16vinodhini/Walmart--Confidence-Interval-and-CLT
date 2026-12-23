# Exploratory Data Analysis (EDA)

Q1. How is the purchase amount distributed?

import matplotlib.pyplot as plt

plt.figure(figsize=(8,5))
plt.hist(df["Purchase"], bins=30)
plt.xlabel("Purchase Amount")
plt.ylabel("Frequency")
plt.title("Distribution of Purchase Amount")
plt.show()

Q2. Are there any outliers in purchase amounts?

plt.figure(figsize=(8,5))
plt.boxplot(df["Purchase"])
plt.title("Purchase Amount - Outlier Analysis")
plt.ylabel("Purchase Amount")
plt.show()

Q3. How does purchase behaviour vary by gender?

df.groupby("Gender")["Purchase"].describe()

Q4. How does purchase behaviour vary by age group?

df.groupby("Age")["Purchase"].mean().sort_values(ascending=False)

Q5. How does purchase behaviour vary by marital status?

df.groupby("Marital_Status")["Purchase"].mean()

Q6. What is the relationship between numerical variables?

df.corr(numeric_only=True)
