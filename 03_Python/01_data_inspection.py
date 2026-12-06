

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

print("All libraries imported successfully!")




# Load the dataset


file_path = r"C:\Users\tanuj\OneDrive\Desktop\PROJECTS\2] AI_Job_Market_Intelligence_Project_Folders\01_Dataset\ai_job_market_salary_global_2020_2026_01.csv"

df = pd.read_csv(file_path)

print("Dataset loaded successfully!")
print(df.head())

print("Dataset Shape:", df.shape)


print("\nColumn Names:")
print(df.columns.tolist())


print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())


print("\nDuplicate Rows:")
print(df.duplicated().sum())


print("\nDuplicate Job IDs:")
print(df["job_id"].duplicated().sum())


print("\nSalary Statistics:")
print(df["salary_usd"].describe())


print("\nUnique Values:")
print(df.nunique())

print("\nExperience Level Distribution:")
print(df["experience_level"].value_counts())


print("\nEmployment Type Distribution:")
print(df["employment_type"].value_counts())


print("\nAI Role Category Distribution:")
print(df["ai_role_category"].value_counts())


print("\nRemote Work Distribution:")
print(df["remote_type"].value_counts())


print("\nAI Disruption Risk Distribution:")
print(df["ai_disruption_risk"].value_counts())



print("\nSalary Currency Distribution:")
print(df["salary_currency"].value_counts())


print("\nData Source Distribution:")
print(df["data_source"].value_counts())


print("\nData Note Distribution:")
print(df["data_note"].value_counts())


print("\nPosting Date Sample:")
print(df["posting_date"].head(10))




print("\nChecking Date Conversion:")

posting_date_converted = pd.to_datetime(
    df["posting_date"],
    format="%m/%d/%Y",
    errors="coerce"
)

print("Invalid Dates:", posting_date_converted.isna().sum())
print("Converted Data Type:", posting_date_converted.dtype)
print(posting_date_converted.head(10))



df["posting_date"] = posting_date_converted

print("\nUpdated Posting Date:")
print(df["posting_date"].head())

print("\nUpdated Data Type:")
print(df["posting_date"].dtype)



print("\nYoY Demand Change Sample:")
print(df["yoy_demand_change"].head(10))

print("\nUnique YoY Demand Change Values:")
print(df["yoy_demand_change"].unique()[:20])

print("\nYoY Demand Change Data Type:")
print(df["yoy_demand_change"].dtype)




print("\nChecking YoY Conversion:")

yoy_converted = (
    df["yoy_demand_change"]
    .str.replace("%", "", regex=False)
    .astype(float)
)

print("Converted Data Type:", yoy_converted.dtype)
print("Sample Values:")
print(yoy_converted.head(10))

print("Minimum Value:", yoy_converted.min())
print("Maximum Value:", yoy_converted.max())







df["yoy_demand_change"] = yoy_converted

print("\nUpdated YoY Demand Change:")
print(df["yoy_demand_change"].head())

print("\nUpdated Data Type:")
print(df["yoy_demand_change"].dtype)




print("\nIndustry Value Counts:")
print(df["industry"].value_counts())

print("\nRecords with Industry -1:")
print(df[df["industry"] == "-1"][["job_title", "industry", "company_location"]])





# Replace unknown industry values

df["industry"] = df["industry"].replace("-1", "Unknown")

print("\nUpdated Industry Distribution:")
print(df["industry"].value_counts())

print("\nUnknown Industry Count:")
print((df["industry"] == "Unknown").sum())




print("\n========== FINAL DATA QUALITY CHECK ==========")

print("Dataset Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nDuplicate Job IDs:")
print(df["job_id"].duplicated().sum())

print("\nData Types:")
print(df.dtypes)

print("\nIndustry Unknown Count:")
print((df["industry"] == "Unknown").sum())



# Save cleaned dataset

output_path = r"C:\Users\tanuj\OneDrive\Desktop\PROJECTS\2] AI_Job_Market_Intelligence_Project_Folders\03_Python\ai_job_market_cleaned.csv"

df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("File Location:", output_path)









print("\n========== JOB RECORDS BY YEAR ==========")

jobs_by_year = df["work_year"].value_counts().sort_index()

print(jobs_by_year)

plt.figure(figsize=(10, 5))

plt.bar(jobs_by_year.index, jobs_by_year.values)

plt.title("AI Job Market Records by Year")
plt.xlabel("Year")
plt.ylabel("Number of Records")

plt.xticks(jobs_by_year.index)

plt.show()


print("\n========== AVERAGE SALARY BY EXPERIENCE ==========")

salary_by_experience = (
    df.groupby("experience_level")["salary_usd"]
    .mean()
    .sort_values(ascending=False)
)

print(salary_by_experience)





print("\n========== AVERAGE SALARY BY EXPERIENCE ==========")

salary_by_experience = (
    df.groupby("experience_level")["salary_usd"]
    .mean()
    .sort_values(ascending=False)
)

print(salary_by_experience)









plt.figure(figsize=(10, 5))

plt.bar(
    salary_by_experience.index,
    salary_by_experience.values
)

plt.title("Average Salary by Experience Level")
plt.xlabel("Experience Level")
plt.ylabel("Average Salary (USD)")

plt.xticks(rotation=15)

plt.show()



print("\n========== AVERAGE SALARY BY AI ROLE CATEGORY ==========")

salary_by_category = (
    df.groupby("ai_role_category")["salary_usd"]
    .mean()
    .sort_values(ascending=False)
)

print(salary_by_category)


plt.figure(figsize=(12, 6))

plt.bar(
    salary_by_category.index,
    salary_by_category.values
)

plt.title("Average Salary by AI Job Category")
plt.xlabel("AI Job Category")
plt.ylabel("Average Salary (USD)")

plt.xticks(rotation=45, ha="right")

plt.tight_layout()
plt.show()


print("\n========== AI TOOLS REQUIRED SAMPLE ==========")

print(df["ai_tools_required"].head(15).to_string(index=False))


print("\n========== MOST REQUIRED AI SKILLS ==========")

all_skills = (
    df["ai_tools_required"]
    .dropna()
    .str.split(",")
    .explode()
    .str.strip()
)

skill_counts = all_skills.value_counts()

print("\nTop 20 Most Required Skills:")
print(skill_counts.head(20))




plt.figure(figsize=(12, 7))

top_20_skills = skill_counts.head(20)

plt.barh(
    top_20_skills.index[::-1],
    top_20_skills.values[::-1]
)

plt.title("Top 20 Most Required AI Skills")
plt.xlabel("Number of Job Records")
plt.ylabel("Skills")

plt.tight_layout()
plt.show()



print("\n========== AVERAGE SALARY BY COMPANY SIZE ==========")

salary_by_company_size = (
    df.groupby("company_size")["salary_usd"]
    .mean()
    .sort_values(ascending=False)
)

print(salary_by_company_size)





plt.figure(figsize=(9, 5))

plt.bar(
    salary_by_company_size.index,
    salary_by_company_size.values
)

plt.title("Average Salary by Company Size")
plt.xlabel("Company Size")
plt.ylabel("Average Salary (USD)")

plt.xticks(rotation=15)
plt.tight_layout()
plt.show()







print("\n========== AVERAGE SALARY BY REMOTE WORK TYPE ==========")

salary_by_remote = (
    df.groupby("remote_type")["salary_usd"]
    .mean()
    .sort_values(ascending=False)
)

print(salary_by_remote)



plt.figure(figsize=(9, 5))

plt.bar(
    salary_by_remote.index,
    salary_by_remote.values
)

plt.title("Average Salary by Remote Work Type")
plt.xlabel("Remote Work Type")
plt.ylabel("Average Salary (USD)")

plt.tight_layout()
plt.show()




print("\n========== AVERAGE SALARY BY INDUSTRY ==========")

salary_by_industry = (
    df[df["industry"] != "Unknown"]
    .groupby("industry")["salary_usd"]
    .agg(["mean", "count"])
    .sort_values(by="mean", ascending=False)
)

print(salary_by_industry.head(20))



top_10_industries = salary_by_industry.head(10)

plt.figure(figsize=(12, 7))

plt.barh(
    top_10_industries.index[::-1],
    top_10_industries["mean"].values[::-1]
)

plt.title("Top 10 Industries by Average Salary")
plt.xlabel("Average Salary (USD)")
plt.ylabel("Industry")

plt.tight_layout()
plt.show()




print("\n========== AI DISRUPTION RISK ANALYSIS ==========")

risk_analysis = df["ai_disruption_risk"].value_counts()

print(risk_analysis)

print("\nRisk Percentage:")
print(df["ai_disruption_risk"].value_counts(normalize=True) * 100)



print("\n========== HIGH DEMAND JOB ANALYSIS ==========")

print(df["high_demand"].value_counts())

print("\nHigh Demand Percentage:")
print(df["high_demand"].value_counts(normalize=True) * 100)



print("\n========== HIGH DEMAND BY AI JOB CATEGORY ==========")

demand_by_category = df.groupby("ai_role_category")["high_demand"].mean() * 100

print(demand_by_category.sort_values(ascending=False))



print("\n========== HIGH DEMAND CATEGORY SUMMARY ==========")

demand_summary = df.groupby("ai_role_category").agg(
    Total_Jobs=("high_demand", "count"),
    High_Demand_Jobs=("high_demand", "sum")
)

demand_summary["High_Demand_Percentage"] = (
    demand_summary["High_Demand_Jobs"] /
    demand_summary["Total_Jobs"] * 100
)

print(demand_summary.sort_values(
    by="High_Demand_Percentage",
    ascending=False
))




print("\n========== HIGH DEMAND BY YEAR ==========")

yearly_demand = df.groupby("work_year").agg(
    Total_Jobs=("high_demand", "count"),
    High_Demand_Jobs=("high_demand", "sum")
)

yearly_demand["High_Demand_Percentage"] = (
    yearly_demand["High_Demand_Jobs"] /
    yearly_demand["Total_Jobs"] * 100
)

print(yearly_demand)



print("\n========== AVERAGE SALARY BY YEAR ==========")

salary_by_year = (
    df.groupby("work_year")["salary_usd"]
    .mean()
    .round(2)
)

print(salary_by_year)


print("\n========== SALARY BY DATA TYPE ==========")

salary_by_data_type = (
    df.groupby("data_note")["salary_usd"]
    .agg(["count", "mean", "median"])
    .round(2)
)

print(salary_by_data_type)



print("\n========== TOP 15 COUNTRIES BY JOB RECORDS ==========")

country_counts = (
    df["company_location"]
    .value_counts()
    .head(15)
)

print(country_counts)




print("\n========== JOB RECORDS BY REGION ==========")

region_counts = df["region"].value_counts()

print(region_counts)







# Save skill frequency dataset

skill_frequency = skill_counts.reset_index()

skill_frequency.columns = ["Skill", "Job_Count"]

skill_frequency.to_csv(
    r"C:\Users\tanuj\OneDrive\Desktop\PROJECTS\2] AI_Job_Market_Intelligence_Project_Folders\03_Python\skill_frequency.csv",
    index=False
)

print("Skill frequency dataset saved successfully!")
print(skill_frequency.head(15))