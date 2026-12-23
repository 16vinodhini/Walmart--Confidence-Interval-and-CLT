# Customer Spending Analysis

Q1. Which gender has the highest average purchase amount?

df.groupby("Gender")["Purchase"].mean()

Q2. Does marital status show differences in average customer spending?

df.groupby("Marital_Status")["Purchase"].mean()

Q3. Which age group has the highest average purchase amount?

df.groupby("Age")["Purchase"].mean().sort_values(ascending=False)

Q4. Which age group has the highest number of transactions?

df["Age"].value_counts()

Q5. How many male and female customers are in the dataset?

df["Gender"].value_counts()

Q6. How are customers distributed by marital status?

df["Marital_Status"].value_counts()

Q7. Which product categories have the highest number of transactions?

df["Product_Category"].value_counts().head(10)
