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



