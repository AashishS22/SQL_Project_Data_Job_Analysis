/*
What are the top skills based on salary?
- Look at the average salary associated with each skills for Data Analyst positions
- Focuses on roles with specified salaries, regardless of location.
why? : It reveals how different skills impact salary levels for Data analysts and 
helps identify the most financially rewarding skills to acquire or improve. 
*/


SELECT
    s.skills,
    COUNT(d.job_id) AS job_count,
    ROUND(AVG(f.salary_year_avg), 0) AS average_salary
FROM skills_dim s
INNER JOIN skills_job_dim d
    ON s.skill_id = d.skill_id
INNER JOIN job_postings_fact f
    ON d.job_id = f.job_id
WHERE f.job_title_short = 'Data Analyst'
    AND f.salary_year_avg IS NOT NULL
GROUP BY s.skills
ORDER BY average_salary DESC
LIMIT 15;





[
  {
    "skills": "svn",
    "average_salary": "400000"
  },
  {
    "skills": "solidity",
    "average_salary": "179000"
  },
  {
    "skills": "couchbase",
    "average_salary": "160515"
  },
  {
    "skills": "datarobot",
    "average_salary": "155486"
  },
  {
    "skills": "golang",
    "average_salary": "155000"
  },
  {
    "skills": "mxnet",
    "average_salary": "149000"
  },
  {
    "skills": "dplyr",
    "average_salary": "147633"
  },
  {
    "skills": "vmware",
    "average_salary": "147500"
  },
  {
    "skills": "terraform",
    "average_salary": "146734"
  },
  {
    "skills": "twilio",
    "average_salary": "138500"
  },
  {
    "skills": "gitlab",
    "average_salary": "134126"
  },
  {
    "skills": "kafka",
    "average_salary": "129999"
  },
  {
    "skills": "puppet",
    "average_salary": "129820"
  },
  {
    "skills": "keras",
    "average_salary": "127013"
  },
  {
    "skills": "pytorch",
    "average_salary": "125226"
  },
  {
    "skills": "perl",
    "average_salary": "124686"
  },
  {
    "skills": "ansible",
    "average_salary": "124370"
  },
  {
    "skills": "hugging face",
    "average_salary": "123950"
  },
  {
    "skills": "tensorflow",
    "average_salary": "120647"
  },
  {
    "skills": "cassandra",
    "average_salary": "118407"
  },
  {
    "skills": "notion",
    "average_salary": "118092"
  },
  {
    "skills": "atlassian",
    "average_salary": "117966"
  },
  {
    "skills": "bitbucket",
    "average_salary": "116712"
  },
  {
    "skills": "airflow",
    "average_salary": "116387"
  },
  {
    "skills": "scala",
    "average_salary": "115480"
  },
  {
    "skills": "linux",
    "average_salary": "114883"
  },
  {
    "skills": "confluence",
    "average_salary": "114153"
  },
  {
    "skills": "pyspark",
    "average_salary": "114058"
  },
  {
    "skills": "mongodb",
    "average_salary": "113608"
  },
  {
    "skills": "aurora",
    "average_salary": "113394"
  }
]