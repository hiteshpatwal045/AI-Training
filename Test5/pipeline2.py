from datetime import datetime
from pathlib import Path
from db import engine
import numpy as np
import pandas as pd
from sqlalchemy import text

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"


def create_folders() -> None:
    DATA_DIR.mkdir(exist_ok=True)


# 1. Extract Data
def extract_data(filename: str) -> pd.DataFrame:
    df = pd.read_csv(DATA_DIR / filename, encoding="utf-8-sig")
    df.columns = (
        df.columns.astype(str)
        .str.replace("\ufeff", "", regex=False)
        .str.strip()
        .str.lower()
    )
    return df


# 2. Validation & Printing Rejected Records
def printed(df: pd.DataFrame) -> None:
    today = pd.Timestamp(datetime.today().date())
    emp_id_num = pd.to_numeric(df["emp_id"], errors="coerce")
    salary_num = pd.to_numeric(df["salary"], errors="coerce")
    joining_dt = pd.to_datetime(
        df["joining_date"], format="%Y-%m-%d", errors="coerce"
    )

    print("\n================ 1. NULL or Non-Numeric Employee IDs ================\n")
    print(df[emp_id_num.isna()])

    print("\n================ 2. Duplicate Employee IDs ================\n")
    print(df[df["emp_id"].notna() & df.duplicated(subset=["emp_id"])])

    print("\n================ 3. Name Length > 30 or NULL ================\n")
    print(df[df["name"].isna() | (df["name"].astype(str).str.strip().str.len() > 30)])

    print("\n================ 4. Invalid or Future Joining Dates ================\n")
    print(df[joining_dt.isna() | (joining_dt > today)])

    print("\n================ 5. Missing Salary Values ================\n")
    print(df[df["salary"].isna()])

    print("\n================ 6. Negative, Zero, or Non-Numeric Salary ================\n")
    print(df[df["salary"].notna() & (salary_num.isna() | (salary_num <= 0))])


# 3. Clean Data
def clean_data(emp: pd.DataFrame, id_col1: str = "emp_id") -> pd.DataFrame:
    emp = emp.copy()
    today = pd.Timestamp(datetime.today().date())

    # Convert numeric & date columns safely
    emp[id_col1] = pd.to_numeric(emp[id_col1], errors="coerce")
    emp["salary"] = pd.to_numeric(emp["salary"], errors="coerce")
    emp["monthly_sales"] = pd.to_numeric(emp["monthly_sales"], errors="coerce")
    emp["joining_date"] = pd.to_datetime(
        emp["joining_date"], format="%Y-%m-%d", errors="coerce"
    )

    # Drop rows missing mandatory fields
    emp = emp.dropna(
        subset=[
            id_col1,
            "name",
            "department",
            "joining_date",
            "salary",
            "region",
            "monthly_sales",
        ]
    )

    # Standardize string columns (keep email lowercase)
    for col in ["name", "department", "region"]:
        emp[col] = emp[col].astype(str).str.strip().str.title()

    emp["email"] = emp["email"].astype(str).str.strip().replace(
        {"nan": None, "None": None, "": None})

    # Apply validation rules
    emp = emp.drop_duplicates(subset=[id_col1])
    emp = emp[emp["name"].str.len() <= 30]
    emp = emp[emp["joining_date"] <= today]
    emp = emp[emp["salary"] > 0]
    emp = emp[emp["monthly_sales"] >= 0]
    emp = emp[emp["region"].isin(["North", "South", "East", "West"])]

    # Final formatting for SQL compatibility
    emp[id_col1] = emp[id_col1].astype(int)
    emp["joining_date"] = emp["joining_date"].dt.strftime("%Y-%m-%d")

    return emp


# 4. Transform & Create Derived Column (No new CSV)
def transform_employees(employees: pd.DataFrame) -> pd.DataFrame:
    employees = employees.copy()

    conditions = [
        employees["monthly_sales"] >= 120000,
        (employees["monthly_sales"] >= 100000) & (
            employees["monthly_sales"] < 120000),
        (employees["monthly_sales"] >= 75000) & (
            employees["monthly_sales"] < 100000),
        employees["monthly_sales"] < 75000,
    ]
    choices = ["Platinum", "Gold", "Silver", "Bronze"]

    employees["sales_category"] = np.select(
        conditions, choices, default="Bronze")
    return employees


# 5. Create Table with Constraints & Load into MySQL
def load_into_mysql(df: pd.DataFrame) -> None:
    create_table_query = """
  CREATE TABLE IF NOT EXISTS employee_sales (
      Emp_ID INT PRIMARY KEY,
      Name VARCHAR(30) NOT NULL,
      Email VARCHAR(100),
      Department VARCHAR(20) NOT NULL,
      Joining_Date DATE NOT NULL,
      Salary DECIMAL(10, 2) NOT NULL CHECK (Salary > 0),
      Region VARCHAR(20) NOT NULL CHECK (Region IN ('North', 'South', 'East', 'West')),
      Monthly_Sales DECIMAL(12, 2) NOT NULL CHECK (Monthly_Sales >= 0),
      Sales_Category VARCHAR(20) NOT NULL
  );
  """

    # Match exact SQL table column casing
    df_to_load = df.rename(
        columns={
            "emp_id": "Emp_ID",
            "name": "Name",
            "email": "Email",
            "department": "Department",
            "joining_date": "Joining_Date",
            "salary": "Salary",
            "region": "Region",
            "monthly_sales": "Monthly_Sales",
            "sales_category": "Sales_Category",
        }
    )

    with engine.begin() as conn:
        conn.execute(text("DROP TABLE IF EXISTS employee_sales;"))
        conn.execute(text(create_table_query))

    # Use if_exists="append" so MySQL keeps all Primary Key & CHECK constraints
    df_to_load.to_sql(
        name="employee_sales",
        con=engine,
        if_exists="append",
        index=False,
    )


# 6. Query the Database Table
def query_sales_category() -> None:
    query = """
  SELECT Sales_Category, COUNT(*) AS Employee_Count
  FROM employee_sales
  GROUP BY Sales_Category
  ORDER BY Employee_Count DESC;
  """
    summary_df = pd.read_sql(query, con=engine)
    print("\n================ Employee Count by Sales Category ================\n")
    print(summary_df.to_string(index=False))
    print("\n")


def main() -> None:
    create_folders()

    employees = extract_data("employee_sales.csv")
    printed(employees)
    employees = clean_data(employees, id_col1="emp_id")
    employees = transform_employees(employees)
    load_into_mysql(employees)
    query_sales_category()

    print("Data Transfer completed")


if __name__ == "__main__":
    main()
