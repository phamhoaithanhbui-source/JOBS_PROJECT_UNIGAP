import pandas as pd
from transform.job_group import group_job_title

def test_group_job_software_engineer():
    df = pd.DataFrame({
        "job_title": ["Senior Python Developer"]
    })

    result = group_job_title(df)

    assert result.loc[0, "job_group"] == "Software Engineer"


def test_group_job_data():
    df = pd.DataFrame({
        "job_title": ["Data Analyst"]
    })

    result = group_job_title(df)

    assert result.loc[0, "job_group"] == "Data / BI"
