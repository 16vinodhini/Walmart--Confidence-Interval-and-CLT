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
