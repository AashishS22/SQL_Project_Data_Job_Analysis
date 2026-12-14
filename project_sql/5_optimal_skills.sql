/*
Question 5: What are the most optimal skills to learn for Data Analysts?

- Combines skill demand with average salary.
- Focuses on remote Data Analyst positions with reported yearly salaries.
- Includes only skills appearing in at least 10 qualifying job postings.

Why?
This analysis helps identify skills that offer a strong combination of
job-market demand and salary potential, rather than focusing only on
the highest-paying or most frequently requested skills.
*/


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

    WHERE
        f.job_title_short = 'Data Analyst'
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