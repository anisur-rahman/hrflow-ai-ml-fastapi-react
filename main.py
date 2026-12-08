import numpy as np
import pandas as pd


def main():
    employees = {
        "employee": [
            "Employee A",
            "Employee B",
            "Employee C",
            "Employee D",
            "Employee E"
        ],
        "department": [
            "IT",
            "HR",
            "IT",
            "Finance",
            "IT"
        ],
        "experience": [2, 5, 8, 10, 12],
        "salary": [
            60000,
            75000,
            95000,
            110000,
            130000
        ]
    }

    df = pd.DataFrame(employees)

    print("=" * 50)
    print("HRFlow AI - Workforce Analytics Platform")
    print("=" * 50)

    print("\nEmployee Dataset:")
    print(df)

    print("\nTotal Employees:", len(df))

    print(
        "Average Salary:",
        np.mean(df["salary"])
    )

    print(
        "Highest Salary:",
        df["salary"].max()
    )

    print(
        "Average Experience:",
        df["experience"].mean()
    )

    print("\nAverage Salary by Department:")
    print(
        df.groupby("department")["salary"].mean()
    )


if __name__ == "__main__":
    main()
