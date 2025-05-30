# Gender Bias in LinkedIn Job Postings: A Large-Scale Analysis

## Project Overview

Through this project, I aim to investigate the use of gender-coded language in job advertisements posted on LinkedIn. The goal of this project is to identify how certain job advertisements across industries, experience levels, roles, and required skills might make linguistic choices that may perpetuate implicit gender-based biases. The central question that I am trying to answer through this project is as follows: **To what extent does gendered language in job advertisements on LinkedIn vary by industry and seniority?**

This project holds substantial significance within the social sciences as it explores how gendered language in online job ads can reinforce certain stereotypes and contribute to gender-based segregation in workplaces. As Gaucher et al. (2011) identified, job advertisements often use terms that appeal to different genders. For example, whereas words like *competitive*, *dominant*, and *leader* may appeal or signal more towards male applicants, terms such as *supporting*, *understanding*, *kind*, etc. may resonate more with female applicants. This gender-based lexicon identified by Gaucher forms the basis of the analysis conducted in this project.

When it comes to the use of large-scale computing methods, I have utilized distributed computing and text mining to quantify and classify various job advertisements as either masculine or feminine coded, thereby offering insights into the hidden linguistic dimensions of workplace inequality.

---

## Justification for Scalable Computing

Most social science research in this domain usually relies on small datasets, a problem that can often introduce selection bias or reduce generalizability. That said, with the introduction of large-scale computing methods and cloud-based architecture, one has the option to employ these technologies to systematically study gender-based bias across entire labor markets.

**Key challenges addressed by scalable computing in this project:**

- **Data Volume:** Hundreds of thousands of job ads spanning dozens of industries are analyzed. These cannot be efficiently processed using local computing resources.
- **Text Preprocessing:** Tokenizing, filtering, and scoring unstructured text for gendered language at scale requires parallelizable pipelines, which is done using AWS’ cloud-based architecture.
- **Groupwise Aggregations:** Aggregating results by industry, skill, and experience level introduces multidimensional complexity that is addressed in this project using distributed computing.

By leveraging tools like **Spark** and **AWS EMR**, the computational demands of this research are addressed while maintaining reproducibility and modularity in the pipeline.

---

## Computing Architecture

This project uses a **serverless cloud computing model** to enable scalable, cost-efficient processing of large datasets. The components of the architecture include:

- **Data Storage:** All raw job data and results are stored in **Amazon S3** as Parquet files, optimizing for fast columnar access and scalability.
- **Cluster Compute Engine:** **AWS EMR (Elastic MapReduce)** powers a distributed PySpark environment for in-memory data processing.
- **Interactive Interface:** A **JupyterHub** instance running on EMR allows for live notebook-based experimentation with PySpark code.
- **Data Flow:** Input files are read from S3, processed and labeled using PySpark, then re-aggregated and saved back to S3 for visualization using pandas and matplotlib.

This architecture enables seamless, repeatable experimentation across large text-based data.

---

## Data Description

The dataset is composed of job advertisements from LinkedIn. For each ad, a label indicating whether the ad is more masculine coded or feminine coded is applied using Gaucher's gendered word lexicon. Each job ad contains the following fields:

- **Industry_Name:** The sector associated with the posting (e.g., Finance, Healthcare).
- **Skill_Name:** The core role or function (e.g., Engineering, Marketing).
- **Formatted_Experience_Level:** Seniority level of the position (Entry-level, Mid-Senior, Director, etc.).
- **Tokens:** Pre-processed word tokens from the job description.
- **Gender_Score:** A scalar score calculated based on counts of gendered words.
- **Label:** A binary classification where 1 = masculine-coded ad, 0 = feminine-coded ad.

---

## Key Takeaways

1. **Masculine-Coded & Feminine-Coded Industries**  
   Industries such as sports and recreation instruction, book and periodical publishing, wireless services, and semiconductors exhibited the highest proportion of masculine-coded language. In contrast, industries such as photography, IT system installation, performing arts, and artists and writers exhibit the highest level of feminine-coded language in their advertisements.

2. **Seniority Matters**  
   A strong correlation emerged between experience level and masculine-coded language. Higher roles like “Director” and “Executive” contained significantly more masculine-coded terms, thereby further perpetuating gender-based biases when it comes to hiring for higher-level roles. In contrast, entry-level and associate-level roles had the lowest percentage of masculine-coded ads.

3. **Skill-Level Trends**  
   The top masculine-coded industries favored skills such as management, customer service, marketing, sales, and business development, while feminine-coded industries more frequently highlighted skills like education, information, technology, writing/editing, art/creative, and training. This indicates that even the competencies valued in postings are framed through a gendered lens, which can affect applicant self-selection.

4. **Predictors of Masculine-Coded Ads**  
   In addition to this analysis, one of the notebooks also trained a logistic regression model to see if one could predict whether a job ad is more masculine or feminine-coded using features such as industry, seniority, and skill-level. Results of the model indicated that the industry posting the ad is most significantly associated with predicting whether or not a job is implicitly trying to hire male candidates.

---

## References

- Gaucher, D., Friesen, J., & Kay, A. C. (2011). *Evidence That Gendered Wording in Job Advertisements Exists and Sustains Gender Inequality*. Journal of Personality and Social Psychology, 101(1), 109–128.

---

## Conclusion

This project offers a scalable, transparent, and interdisciplinary approach to detecting bias in job advertisements. By combining large-scale data, computational methods, and theoretical insights from psychology and sociology, it demonstrates how linguistic patterns can perpetuate gender-based biases in labor markets. As recruitment increasingly takes place on digital platforms, ensuring inclusive language is a necessity. The insights generated using this project can be used to identify and reduce gender-based bias in job advertisements. Moreover, following the methodology of this project and using different types of lexicons, one can extend this research beyond its scope in order to study the prevalence of race-based, religion-based, and sexuality-based biases in online job advertisements.

## How to recreate this project?   

This findings of this project can be reproduced by utilizing the scripts available in the github repo. This project in particular stored the raw data in an S3 bucket using a parquet format; analysis was conducted on an EMR cluster that had one central node followed by 4 worker nodes. Given a larger dataset, the size of the cluster may be scaled up. In case of any queries, please feel free to reach out to me at ubaidjamal@uchicago.edu
