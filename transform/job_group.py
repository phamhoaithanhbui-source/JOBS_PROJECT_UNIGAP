import numpy as np
import pandas as pd
import re
from utils.reorder import reorder_after

# =====================================================
# JOB GROUP
# =====================================================
JOB_GROUP_RULES = {
    "Software Engineer": [
        "developer", "programmer", "lập trình", "software",
        ".net", "java", "python", "backend", "frontend", "fullstack"
    ],
    "Data / BI": [
        "data", "bi", "business intelligence", "analytics"
    ],
    "Business Analyst": [
        "business analyst", "ba"
    ],
    "DevOps": [
        "devops", "sre", "automation"
    ],
    "IT Support": [
        "it support", "helpdesk", "infra"
    ],
}

def map_job_group(title):
    if title is None or pd.isna(title):
        return np.nan

    title = str(title).lower()

    for group, kws in JOB_GROUP_RULES.items():
        for kw in kws:
            if kw in title:
                return group

    return "Other"


def group_job_title(df, title_col="job_title"):
    if "job_group" in df.columns:
        df = df.drop(columns="job_group")

    df["job_group"] = df[title_col].apply(map_job_group)
    return reorder_after(df, title_col, ["job_group"])

