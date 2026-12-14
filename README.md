# SQL Data Job Market Analysis

## Project Overview

I built this project to better understand the Data Analyst job market through actual job-posting data.

Using **PostgreSQL and SQL**, I explored salary trends, in-demand skills, high-paying skills, and the relationship between skill demand and compensation. I also used **Python, Pandas, and Matplotlib** to turn the SQL results into visualizations and make the findings easier to interpret.

The main goal was not just to practice writing SQL queries, but to answer practical career questions with data and learn how query choices, outliers, missing values, and filtering decisions can affect the conclusions.

> **Learning Project:** I originally started this project while following Luke Barousse's SQL for Data Analytics course. I used the course structure as a starting point, then worked through the queries myself, refined parts of the analysis, corrected inconsistencies, created my own Python visualizations, and documented my own findings and takeaways.

🔎 SQL queries are available in the [`project_sql`](./project_sql/) folder.

---

## Questions I Wanted to Answer

1. What are the highest-paying remote Data Analyst jobs?
2. Which skills appear most often in those top-paying jobs?
3. Which skills are most in demand for Data Analysts overall?
4. Which skills are associated with the highest average salaries?
5. Which skills provide the strongest combination of demand and salary?

---

## Tools Used

- **SQL** — Querying, filtering, joining, aggregating, and analyzing job-posting data.
- **PostgreSQL** — Database used to store and query the dataset.
- **Python** — Used to create reproducible visualizations from query results.
- **Pandas** — Used to organize SQL result data for visualization.
- **Matplotlib** — Used to create the project charts.
- **VS Code** — Used to write and manage SQL and Python files.
- **Git & GitHub** — Used for version control, documentation, and sharing the project.

---

## Project Structure

```text
SQL_Project_Data_Job_Analysis/
│
├── analysis/
│   └── generate_charts.py
│
├── images/
│   ├── q1_top_paying_jobs.png
│   ├── q2_top_paying_job_skills.png
│   ├── q3_in_demand_skills.png
│   ├── q4_highest_paying_skills.png
│   └── q5_demand_vs_salary.png
│
├── project_sql/
│   ├── 1_top_paying_jobs.sql
│   ├── 2_top_paying_job_skills.sql
│   ├── 3_in_demand_skills.sql
│   ├── 4_top_paying_skills.sql
│   └── 5_optimal_skills.sql
│
├── sql_load/
├── .gitignore
└── README.md
```

---

# Analysis

## 1. Top-Paying Remote Data Analyst Jobs

### Question

What are the 10 highest-paying Data Analyst jobs that allow employees to work from anywhere?

I started by filtering for Data Analyst roles with a reported yearly salary and an `"Anywhere"` location, then ranked them by salary.

### SQL Query

```sql
SELECT 
    f.job_id,
    f.job_title,
    f.job_location,
    f.job_schedule_type,
    f.salary_year_avg,
    f.job_posted_date,
    d.name AS company_name
FROM job_postings_fact AS f
LEFT JOIN company_dim AS d 
    ON f.company_id = d.company_id
WHERE f.job_title_short = 'Data Analyst'
    AND f.job_location = 'Anywhere'
    AND f.salary_year_avg IS NOT NULL
ORDER BY f.salary_year_avg DESC
LIMIT 10;
```

### Visualization

![Top 10 Highest-Paying Data Analyst Jobs](images/q1_top_paying_jobs.png)

### Key Note

Mantys has a reported salary of **$650,000**, making it a clear outlier and nearly twice the salary of Meta, the second-highest result at **$336,500**.

### Findings

- Salaries among the top 10 postings range from approximately **$184,000 to $650,000**, showing substantial variation even within the highest-paying jobs.
- **Mantys stands out as a major salary outlier at $650,000**, considerably higher than the remaining postings.
- Several of the highest-paying positions include senior-level titles such as **Director** or **Principal**, suggesting that seniority is an important factor at the upper end of the salary range.

---

## 2. Skills Required for Top-Paying Data Analyst Jobs

### Question

Which skills appear most often in the top-paying remote Data Analyst jobs?

I first identified the 10 highest-paying jobs and then joined those postings to the skills tables to see which technologies employers requested.

### SQL Query

```sql
WITH top_paying_jobs AS (
    SELECT 
        f.job_id,
        f.job_title,
        f.salary_year_avg,
        c.name AS company_name
    FROM job_postings_fact AS f
    LEFT JOIN company_dim AS c 
        ON f.company_id = c.company_id
    WHERE f.job_title_short = 'Data Analyst'
        AND f.job_location = 'Anywhere'
        AND f.salary_year_avg IS NOT NULL
    ORDER BY f.salary_year_avg DESC
    LIMIT 10
)

SELECT 
    t.*,
    s.skills
FROM top_paying_jobs AS t
INNER JOIN skills_job_dim AS d
    ON t.job_id = d.job_id
INNER JOIN skills_dim AS s
    ON s.skill_id = d.skill_id
ORDER BY t.salary_year_avg DESC;
```

### Visualization

![Skills Required for Top-Paying Data Analyst Jobs](images/q2_top_paying_job_skills.png)

### Key Note

Only **8 of the top 10 job postings** had linked skill information, so the skill frequencies shown here are based on those 8 postings.

### Findings

- **SQL appears in all 8** top-paying jobs that contain skill information, making it the most consistently requested skill in this group.
- **Python appears in 7 of 8 roles and Tableau in 6 of 8**, showing that programming and visualization skills frequently complement SQL in high-paying analyst positions.
- **R appears in 4 roles**, while Excel, Pandas, and Snowflake each appear in 3, suggesting that high-paying analyst jobs often require a broader toolkit rather than one individual technology.

---

## 3. Most In-Demand Data Analyst Skills

### Question

Which skills appear most frequently across all Data Analyst job postings?

Unlike the first two questions, this analysis is not restricted to remote positions. The goal here was to understand general skill demand across the full Data Analyst job market represented in the dataset.

### SQL Query

```sql
SELECT
    s.skill_id,
    s.skills,
    COUNT(d.job_id) AS job_count
FROM skills_dim AS s
INNER JOIN skills_job_dim AS d
    ON s.skill_id = d.skill_id
INNER JOIN job_postings_fact AS f
    ON d.job_id = f.job_id
WHERE f.job_title_short = 'Data Analyst'
GROUP BY
    s.skill_id,
    s.skills
ORDER BY job_count DESC
LIMIT 5;
```

### Visualization

![Most In-Demand Skills for Data Analysts](images/q3_in_demand_skills.png)

### Key Note

This query covers **all Data Analyst locations**, while Questions 1 and 2 focus specifically on remote roles.

### Findings

- **SQL leads the market with 92,628 job postings**, making it the most frequently requested Data Analyst skill in the dataset.
- **Excel ranks second with 67,031 postings**, ahead of Python at 57,326, showing that spreadsheet skills remain highly relevant even as programming becomes increasingly important.
- **Tableau and Power BI** also show strong demand, with 46,554 and 39,468 postings respectively, highlighting the importance of business intelligence and data visualization.

---

## 4. Highest-Paying Data Analyst Skills

### Question

Which skills are associated with the highest average salaries for Data Analyst positions?

For this analysis, I calculated the average yearly salary associated with each skill across Data Analyst jobs that reported salary information.

I also included the number of postings associated with each skill because a very high average salary based on only a few jobs should be interpreted differently from a high salary supported by many postings.

### SQL Query

```sql
SELECT
    s.skills,
    COUNT(d.job_id) AS job_count,
    ROUND(AVG(f.salary_year_avg), 0) AS average_salary
FROM skills_dim AS s
INNER JOIN skills_job_dim AS d
    ON s.skill_id = d.skill_id
INNER JOIN job_postings_fact AS f
    ON d.job_id = f.job_id
WHERE f.job_title_short = 'Data Analyst'
    AND f.salary_year_avg IS NOT NULL
GROUP BY s.skills
ORDER BY average_salary DESC
LIMIT 30;
```

### Visualization

![Top 15 Highest-Paying Skills for Data Analysts](images/q4_highest_paying_skills.png)

### Key Note

**SVN has the highest average salary in this dataset at approximately $400,000.** However, a high average does not automatically mean that a skill has broad market value. Posting frequency should also be considered before drawing conclusions.

### Findings

- **Specialized technical skills are associated with some of the highest average salaries.** Solidity, Couchbase, DataRobot, Golang, Terraform, and Kafka all appear near the top of the ranking.
- **Machine learning and data-engineering-related technologies also show strong salary potential.** PyTorch, TensorFlow, Airflow, PySpark, Cassandra, and MongoDB appear among the higher-paying skills.
- **Salary alone does not tell the whole story.** Some niche skills occur in relatively few postings, so demand should be considered alongside average salary when deciding which skills may be most valuable to learn.

---

## 5. Optimal Skills for Data Analysts: Demand vs. Salary

### Question

Which skills offer the best combination of job demand and salary for remote Data Analyst positions?

This final analysis brings salary and demand together.

I limited the results to remote Data Analyst jobs with reported yearly salaries and excluded skills appearing in fewer than **10 qualifying postings**. This reduces the influence of extremely rare skills and gives a more useful view of market value.

I also deduplicated combinations of skill name and job posting so duplicate skill IDs would not cause the same skill to appear more than once.

### SQL Query

```sql
WITH skill_jobs AS (
    SELECT DISTINCT
        s.skills,
        d.job_id,
        f.salary_year_avg
    FROM skills_dim AS s
    INNER JOIN skills_job_dim AS d
        ON s.skill_id = d.skill_id
    INNER JOIN job_postings_fact AS f
        ON d.job_id = f.job_id
    WHERE f.job_title_short = 'Data Analyst'
        AND f.job_work_from_home = TRUE
        AND f.salary_year_avg IS NOT NULL
)

SELECT
    skills,
    COUNT(DISTINCT job_id) AS job_count,
    ROUND(AVG(salary_year_avg), 0) AS avg_salary
FROM skill_jobs
GROUP BY skills
HAVING COUNT(DISTINCT job_id) >= 10
ORDER BY
    job_count DESC,
    avg_salary DESC;
```

### Visualization

![Optimal Data Analyst Skills: Demand vs Average Salary](images/q5_demand_vs_salary.png)

### Key Note

The skill with the highest salary is not necessarily the most useful skill to prioritize. Looking at **demand and salary together** gives a more practical picture of which technologies may provide strong overall career value.

### Findings

- **SQL has the highest demand with 398 remote job postings.** Python and Tableau also show strong demand with 236 and 230 postings and average salaries of approximately **$101K and $99K**.
- **SQL, Python, Tableau, R, and Power BI form a strong core group of Data Analyst skills**, combining relatively high market demand with competitive salaries. Excel also shows very high demand, although its average salary of approximately **$87K** is lower than the other major technical skills.
- **Specialized cloud and data-platform technologies show higher salary potential but lower demand.** Snowflake, Azure, AWS, and Databricks all exceed approximately **$108K in average salary**, while Databricks reaches about **$142K** but appears in only 10 qualifying postings.

---

# What I Learned

This project helped me move beyond simply practicing SQL syntax and think more like an analyst.

### SQL

- Used **JOINs** to combine job, company, and skill tables.
- Used **CTEs** to organize multi-step analysis.
- Applied `GROUP BY`, `COUNT()`, `AVG()`, `DISTINCT`, filtering, and sorting to answer business-style questions.
- Learned how changing filters can significantly affect the population being analyzed and the conclusions drawn from it.

### Data Analysis

- Learned to distinguish between **high salary** and **high market demand**.
- Recognized that very high averages can be influenced by small sample sizes and outliers.
- Compared multiple metrics instead of relying on a single ranking.
- Identified and corrected duplicated skill records before interpreting the results.

### Visualization & Communication

- Used **Python, Pandas, and Matplotlib** to create reproducible charts from SQL results.
- Learned to select different visualizations based on the analytical question.
- Used a scatter plot to compare two measures—salary and demand—rather than forcing every result into a bar chart.
- Practiced turning raw query output into concise findings that explain why the results matter.

---

# Key Takeaways

1. **SQL is the strongest overall foundational skill in this dataset.** It leads general Data Analyst demand, appears in every top-paying job with available skill information, and remains highly demanded among remote jobs.

2. **Python is one of the strongest complementary skills.** It combines high demand with an average salary above $100K in the remote salary analysis.

3. **Business intelligence skills remain important.** Tableau and Power BI both show substantial demand, reinforcing the value of visualization and reporting skills for analysts.

4. **Specialized technologies can increase salary potential.** Cloud and data-platform tools such as Snowflake, Azure, AWS, and Databricks are associated with higher salaries, although they appear less frequently than core analyst skills.

5. **Demand and salary should be evaluated together.** A niche technology with a very high average salary is not automatically a better skill investment than a technology requested by hundreds of employers.

---

# Conclusion

This project gave me a more practical understanding of both SQL and the Data Analyst job market.

The biggest takeaway for me was that the most valuable skills are not necessarily the ones at the top of a salary ranking. **SQL, Python, Tableau, Power BI, and Excel stand out because they appear frequently across job postings, while cloud and data-platform technologies can add additional salary potential as more specialized skills.**

More importantly, this project helped me practice the full analysis process:

**asking a question → writing the SQL → checking the data → interpreting the result → visualizing it → communicating the finding.**

That process is something I plan to continue applying as I build larger data analytics and data engineering projects.