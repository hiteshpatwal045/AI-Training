import pandas as pd
import numpy as np
import os
os.makedirs("data", exist_ok=True)
rng = np.random.default_rng(42)
records = 5000
df = pd.DataFrame({
    "CustomerID": range(10001, 10001 + records),
    "Age": rng.integers(18, 75, records),
    "MonthlyCharges": rng.integers(300, 3000, records),
    "TenureMonths": rng.integers(1, 72, records),
    "Complaints": rng.integers(0, 10, records),
    "SupportCalls": rng.integers(0, 15, records),
    "PaymentDelayDays": rng.integers(0, 30, records),
    "SatisfactionScore": rng.integers(1, 11, records),
    "ContractType": rng.choice(
        ["Monthly", "Annual", "TwoYear"], records),
    "InternetService": rng.choice(
        ["Fiber", "DSL", "Broadband"], records)
})
# Generate churn using business-related factors
risk_score = (
    -2.0
    + df["Complaints"] * 0.35
    + df["SupportCalls"] * 0.08
    + df["PaymentDelayDays"] * 0.04
    + df["MonthlyCharges"] * 0.0004
    - df["TenureMonths"] * 0.035
    - df["SatisfactionScore"] * 0.25
    + (df["ContractType"] == "Monthly") * 0.9
)
probability = 1 / (1 + np.exp(-risk_score))
df["Churn"] = rng.binomial(1, probability)
# Introduce missing values for preprocessing
missing_indices = rng.choice(df.index, 100, replace=False)
df.loc[missing_indices, "MonthlyCharges"] = np.nan
# Introduce duplicate records
df = pd.concat([
    df,
    df.sample(20, random_state=42)],
    ignore_index=True)
df.to_csv("data/customers.csv", index=False)
print("Customer dataset generated successfully")
print(df.head())
print(df.shape)
