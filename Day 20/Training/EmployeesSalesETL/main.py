import pandas as pd

df = pd.read_csv("data/employee_sales.csv")
print("\n=====================================================")
print("Original Dataset\n")
print(df)
print("=====================================================")

print("\n=====================================================")
print(f"Total records: {len(df)}")
print("\n=====================================================")


# for col in df.columns:
#     df[col] = df[col].str.strip()

# df = df.replace("",pd.NA)
# print(df)

print("\n=====================================================")
print("Shape:")
print("\n=====================================================")
print(f"{df.shape}")
print("\n=====================================================")


print("\n=====================================================")
print("Column:")
print("\n=====================================================")
print(f"{df.info()}")
print("\n=====================================================")


print("\n=====================================================")
print("Describe:")
print("\n=====================================================")
print(f"{df.describe()}")
print("\n=====================================================")



print("\n=====================================================")
print(f"Missing Values")
print(df.isnull().sum())


print("\n=====================================================")
print(f"Missing Values")
print(df.isna().sum())
print("\n=====================================================")

print("\n=====================================================")
print("Duplicate")
df_duplicate_records = df.duplicated(subset="Emp_ID")
print(df_duplicate_records)


print("\n=====================================================")
df_duplicate_records = df[df.duplicated(subset="Emp_ID")]
print(df_duplicate_records)

print("\n=====================================================")
df_duplicate_records = df[df.duplicated()]
print(df_duplicate_records)

print("\n=====================================================")
print("Identify null employees ID")
df_null_emp_id = df["Emp_ID"].isna()
print(df_null_emp_id)

print("\n=====================================================")
print("Identify null employees ID")
df_null_emp_id = df[df["Emp_ID"].isna()]
print(df_null_emp_id)

print("\n=====================================================")
print("Joining Date")
df_invalid_date = df[df["Joining_Date"].isna()]
print(df_invalid_date)

print("\n=====================================================")
print("Rejected Joining date")
df_invalid_date1 = df[pd.to_datetime(df["Joining_Date"] ,errors="coerce").isna()]
print(df_invalid_date1)

print("\n=====================================================")
print("Fixing Joining date From Today date")
df["Joining_Date"]= (pd.to_datetime(df["Joining_Date"] ,errors="coerce",format="%Y-%m-%d")
                    .fillna(pd.Timestamp.today().normalize()))
print(df)

print("\n=====================================================")
print("Rejected Records Salary")
invalid_sal = df[df["Salary"] < 0]
print(invalid_sal)


print("\n=====================================================")
print("Need to fix the salary")
fixed_sal = df["Salary"].abs()
print(fixed_sal)



print("\n=====================================================")
print("Need to fix the salary")
df["Salary"] = df["Salary"].abs()
fixed_sal1 = df["Salary"].fillna(0)
print(fixed_sal1)

print("\n=====================================================")
print("Name Length >= 30 ")
name = df[df["Name"].str.len() >= 30]
print(name)

print("\n=====================================================")
print("Fixing Name Length >= 30")
# df["Name"].str.len() >= 30 = "Hitesh Patwal"
df.loc[df["Name"].str.len() >= 30,"Name"] = "Hitesh Patwal"
print(df["Name"])


print("\n=====================================================")
print("Derive Column")
"""
Monthly Sales Sales Category 
>= 120000 Platinum 
>= 100000 and < 120000 Gold 
>= 75000 and < 100000 Silver  
< 75000 Bronze 
"""



def derive_column(Monthly_Sales):
    if Monthly_Sales >= 120000:
        return "Platinum"
    elif (Monthly_Sales >= 100000 and Monthly_Sales < 120000):
        return "Gold"
    elif (Monthly_Sales >= 75000 and Monthly_Sales < 100000):
        return "Silver"
    else: 
        return "Bronze"

clean_df = df.copy()
clean_df["sales_category"] = (clean_df["Monthly_Sales"].apply(derive_column))
print(clean_df)