from pathlib import Path
from db import engine
import pandas as pd
import numpy as np


BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
# CLEAN_DIR = BASE_DIR / "clean"
# def save_cleaned_data(df: pd.DataFrame, output_filename: str) -> None:
#     df.to_csv(CLEAN_DIR / output_filename, index=False)


def create_folders() -> None:
    DATA_DIR.mkdir(exist_ok=True)
    # CLEAN_DIR.mkdir(exist_ok=True)

# 2. Extract Data


def extract_data(filename: str) -> pd.DataFrame:
    df = pd.read_csv(DATA_DIR / filename, encoding="utf-8-sig")
    df.columns = (
        df.columns.astype(str)
        .str.replace("\ufeff", "", regex=False)
        .str.strip()
        .str.lower()
    )
    return df


# def validation(df: pd.DataFrame) -> None:
    # list = []
    # df1 = pd.DataFrame([])
    # # print(df1)

    # for ele in df:
    #     print(ele)
    # #     if(ele == "salary"):
    # #         df1.add(ele)
    # # print(df1)

def clean_data(emp: pd.DataFrame, id_col1: str) -> pd.DataFrame:
    emp = emp.copy()

    emp = emp.drop_duplicates()
    emp = emp.dropna(subset="salary")
    emp["monthly_sales"] = pd.to_numeric(emp["monthly_sales"], errors="coerce") 
    emp = emp[emp["salary"] >= 0]
    emp = emp.dropna(subset="monthly_sales")

    emp[id_col1] = emp[id_col1].astype(int)

    # String/text
    for col in emp.select_dtypes(include=["object", "string"]):
        emp[col] = (
            emp[col]
            .fillna("unknown")
            .astype(str)
            .str.strip()
            .str.title()
        )

    # # Numeric columns
    # for col in emp.select_dtypes(include=["int64", "float64"]):
    #     emp[col] = emp[col].fillna(0)
    return emp


def transform_employees(employees: pd.DataFrame) -> pd.DataFrame:
    employees = employees.copy()
    employees["salary"] = employees["salary"] * 0.1
    
    return employees


def load_into_mysql(df: pd.DataFrame) -> None:
    df.to_sql(
        name="customers",
        con=engine,
        if_exists="replace",
        index=False
    )


def printed(df: pd.DataFrame) -> None:

    print("\n================ monthly Sales is not num ================\n")
    sales_num = pd.to_numeric(df["monthly_sales"], errors="coerce")
    result = df[sales_num.isna() & df["monthly_sales"].notna()]
    print(result)
    print("\n")

    print("\n================ salary is Null ================\n")
    print(df[df["salary"].isna()])
    print("\n")

    print("\n================ slary is Negative ================")
    print(df[df["salary"] < 0])
    print("\n")


def main() -> None:
    create_folders()

    employees = extract_data("employees.csv")
    printed(employees)
    employees = clean_data(employees, id_col1="employee_id",)
    employees = transform_employees(employees)
    load_into_mysql(employees)

    print("Data Transfer completed")


if __name__ == "__main__":
    main()
