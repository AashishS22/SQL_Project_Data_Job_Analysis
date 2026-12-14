
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter


# --------------------------------------------------
# File paths
# --------------------------------------------------

project_root = Path(__file__).resolve().parents[1]

images_dir = project_root / "images"
images_dir.mkdir(exist_ok=True)


# ==================================================
# Q1 — Top-Paying Data Analyst Jobs
# ==================================================

q1_data = {
    "company": [
        "Mantys",
        "Meta",
        "AT&T",
        "Pinterest",
        "UCLA Health",
        "SmartAsset",
        "Inclusively",
        "Motional",
        "SmartAsset",
        "Get It Recruit"
    ],
    "salary": [
        650000,
        336500,
        255829.5,
        232423,
        217000,
        205000,
        189309,
        189000,
        186000,
        184000
    ]
}

q1 = pd.DataFrame(q1_data)

q1 = q1.sort_values(
    "salary",
    ascending=True
)

plt.figure(figsize=(10, 7))

plt.barh(
    q1["company"],
    q1["salary"]
)

plt.title("Top 10 Highest-Paying Remote Data Analyst Jobs")
plt.xlabel("Average Yearly Salary ($)")
plt.ylabel("Company")

plt.gca().xaxis.set_major_formatter(
    StrMethodFormatter("${x:,.0f}")
)

plt.tight_layout()

plt.savefig(
    images_dir / "q1_top_paying_jobs.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ==================================================
# Q2 — Skills Required for Top-Paying Jobs
# ==================================================

q2_data = {
    "skill": [
        "SQL",
        "Python",
        "Tableau",
        "R",
        "Excel",
        "Pandas",
        "Snowflake"
    ],
    "job_count": [
        8,
        7,
        6,
        4,
        3,
        3,
        3
    ]
}

q2 = pd.DataFrame(q2_data)

q2 = q2.sort_values(
    "job_count",
    ascending=True
)

plt.figure(figsize=(9, 6))

plt.barh(
    q2["skill"],
    q2["job_count"]
)

plt.title("Skills Required for Top-Paying Data Analyst Jobs")
plt.xlabel("Number of Job Postings")
plt.ylabel("Skill")

plt.tight_layout()

plt.savefig(
    images_dir / "q2_top_paying_job_skills.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()


# ==================================================
# Q3 — Most In-Demand Data Analyst Skills
# ==================================================

q3_data = {
    "skill": [
        "SQL",
        "Excel",
        "Python",
        "Tableau",
        "Power BI"
    ],
    "job_count": [
        92628,
        67031,
        57326,
        46554,
        39468
    ]
}

q3 = pd.DataFrame(q3_data)

q3 = q3.sort_values(
    "job_count",
    ascending=True
)

plt.figure(figsize=(9, 6))

plt.barh(
    q3["skill"],
    q3["job_count"]
)

plt.title("Most In-Demand Skills for Data Analysts")
plt.xlabel("Number of Job Postings")
plt.ylabel("Skill")

plt.gca().xaxis.set_major_formatter(
    StrMethodFormatter("{x:,.0f}")
)

plt.tight_layout()

plt.savefig(
    images_dir / "q3_in_demand_skills.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# ==================================================
# Q4 — Highest-Paying Skills for Data Analysts
# ==================================================

q4_data = {
    "skill": [
        "svn", "solidity", "couchbase", "datarobot", "golang",
        "mxnet", "dplyr", "vmware", "terraform", "twilio",
        "gitlab", "kafka", "puppet", "keras", "pytorch"
    ],
    "average_salary": [
        400000, 179000, 160515, 155486, 155000,
        149000, 147633, 147500, 146734, 138500,
        134126, 129999, 129820, 127013, 125226
    ]
}

q4 = pd.DataFrame(q4_data)

q4 = q4.sort_values(
    "average_salary",
    ascending=True
)

plt.figure(figsize=(10, 7))

plt.barh(
    q4["skill"],
    q4["average_salary"]
)

plt.title("Top 15 Highest-Paying Skills for Data Analysts")
plt.xlabel("Average Salary ($)")
plt.ylabel("Skill")

plt.gca().xaxis.set_major_formatter(
    StrMethodFormatter("${x:,.0f}")
)

plt.tight_layout()

plt.savefig(
    images_dir / "q4_highest_paying_skills.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# ==================================================
# Q5 — Optimal Skills: Demand vs Salary
# ==================================================

q5_data = {
    "skill": [
        "sql", "excel", "python", "tableau", "r", "power bi",
        "sas", "powerpoint", "looker", "word", "snowflake",
        "oracle", "sql server", "azure", "aws", "sheets",
        "flow", "go", "spss", "vba", "hadoop", "jira",
        "javascript", "sharepoint", "java", "alteryx",
        "redshift", "ssrs", "bigquery", "nosql", "qlik",
        "spark", "outlook", "ssis", "confluence", "c++",
        "databricks", "dax", "visio", "c#"
    ],

    "job_count": [
        398, 256, 236, 230, 148, 110,
        63, 58, 49, 48, 37,
        37, 35, 34, 32, 32,
        28, 27, 24, 24, 22, 20,
        20, 18, 17, 17,
        16, 14, 13, 13, 13,
        13, 13, 12, 11, 11,
        10, 10, 10, 10
    ],

    "avg_salary": [
        97237, 87288, 101397, 99288, 100499, 97431,
        98902, 88701, 103795, 82576, 112948,
        104534, 97786, 111225, 108317, 86088,
        97200, 115320, 92170, 88783, 113193, 104918,
        97587, 81634, 106906, 94145,
        99936, 99171, 109654, 101414, 99631,
        99077, 90077, 106683, 114210, 98958,
        141907, 104500, 95842, 86540
    ]
}

q5 = pd.DataFrame(q5_data)

plt.figure(figsize=(11, 7))

plt.scatter(
    q5["job_count"],
    q5["avg_salary"]
)

plt.title("Optimal Data Analyst Skills: Demand vs Average Salary")
plt.xlabel("Number of Remote Job Postings")
plt.ylabel("Average Salary ($)")

plt.gca().yaxis.set_major_formatter(
    StrMethodFormatter("${x:,.0f}")
)

key_skills = [
    "sql",
    "excel",
    "python",
    "tableau",
    "r",
    "power bi",
    "snowflake",
    "azure",
    "aws",
    "databricks"
]

for _, row in q5.iterrows():
    if row["skill"] in key_skills:
        plt.annotate(
            row["skill"],
            (row["job_count"], row["avg_salary"]),
            xytext=(5, 5),
            textcoords="offset points"
        )

plt.tight_layout()

plt.savefig(
    images_dir / "q5_demand_vs_salary.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()