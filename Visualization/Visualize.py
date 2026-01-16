import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os


# =====================
# Load data
# =====================
def load_data():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    PROJECT_ROOT = os.path.dirname(BASE_DIR)
    DATA_PATH = os.path.join(PROJECT_ROOT,r"C:\Users\HOAI THANH\OneDrive\Desktop\DATA MATERIAL\Mini project\Visualization\data_clean.csv")
    return pd.read_csv(DATA_PATH)


# =====================
#Bar chart – Lương trung bình theo vị trí
# =====================
def plot_avg_salary_by_job():
    df = load_data()

    df = df[df["salary_unit"] == "VND"]
    df["min_salary"] = pd.to_numeric(df["min_salary"], errors="coerce")
    df["max_salary"] = pd.to_numeric(df["max_salary"], errors="coerce")
    df["avg_salary"] = df[["min_salary", "max_salary"]].mean(axis=1)
    df = df.dropna(subset=["avg_salary", "job_group"])

    salary_by_job = df.groupby("job_group")["avg_salary"].mean()

    plt.figure(figsize=(8, 5))
    salary_by_job.plot(kind="bar")
    plt.title("Average Salary by Job Position")
    plt.xlabel("Job Position")
    plt.ylabel("Average Salary (VND)")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()


# =====================
#Heatmap – Phân bố việc làm theo khu vực
# =====================
def plot_job_heatmap():
    df = load_data()
    df = df.dropna(subset=["city", "job_group"])
    df["city"] = df["city"].str.strip().str.title()

    pivot = pd.pivot_table(
        df,
        index="city",
        columns="job_group",
        values="job_title",
        aggfunc="count",
        fill_value=0
    )

    plt.figure(figsize=(12, 6))
    sns.heatmap(pivot, cmap="YlOrRd", linewidths=0.5)
    plt.title("Job Distribution Heatmap by Region and Position")
    plt.xlabel("Job Position")
    plt.ylabel("City")
    plt.tight_layout()
    plt.show()


# =====================
#Technology trend – Công nghệ hot (số lượng job)
# =====================
def plot_technology_trend():
    df = load_data()
    df = df.dropna(subset=["job_group"])

    trend = df["job_group"].value_counts()

    plt.figure(figsize=(8, 5))
    trend.plot(kind="bar")
    plt.title("Technology Trend Based on Job Demand")
    plt.xlabel("Technology / Job Position")
    plt.ylabel("Number of Job Postings")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()


# =====================
# MAIN – gọi biểu đồ tại đây
# =====================
def main():
    #CHỌN BIỂU ĐỒ MUỐN VẼ (bật 1 cái)

    plot_avg_salary_by_job()
    plot_job_heatmap()
    plot_technology_trend()


if __name__ == "__main__":
    main()
