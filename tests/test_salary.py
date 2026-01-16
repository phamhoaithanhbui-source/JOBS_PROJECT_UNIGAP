import pandas as pd
from transform.salary import add_salary_columns

def test_add_salary_columns_range():
    df = pd.DataFrame({
        "salary": ["10 - 20 triệu"]
    })

    result = add_salary_columns(df)

    assert result.loc[0, "min_salary"] == 10
    assert result.loc[0, "max_salary"] == 20
    assert result.loc[0, "salary_unit"] == "VND"


def test_add_salary_columns_negotiable():
    df = pd.DataFrame({
        "salary": ["Thỏa thuận"]
    })

    result = add_salary_columns(df)

    assert pd.isna(result.loc[0, "min_salary"])
    assert result.loc[0, "salary_unit"] == "NEGOTIABLE"
