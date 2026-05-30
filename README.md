# llm-materials-data-curation
Evaluating LLMs for synthetic data generation in low-alloy steels
# Synthetic Data Curation and Comparative Analysis of Low-Alloy Steels

## Project Overview
This project evaluates the ability of Large Language Models (ChatGPT, Claude, Perplexity, and Gemini) to generate physically accurate synthetic materials data. A dataset of 322 data points representing low-alloy steels (e.g., AISI 4130, 4140, 4340) was synthesized, cleaned, and analyzed to verify materials science principles such as the Hall-Petch relationship and the strength-ductility trade-off.

## Objective
To create a clean, robust synthetic dataset ready for Finite Element Analysis (FEA) and machine learning property prediction, while actively neutralizing AI-induced data inconsistencies ("hallucinations").

## Methodology
* **Data Generation:** Prompted multiple LLMs to generate standard composition, processing parameters, microstructural features, and mechanical properties.
* **Data Standardization:** Developed a robust parsing algorithm to convert mixed hardness scales (HB, HV) into a standardized Rockwell C (HRC) scale.
* **Grouped Median Imputation:** Addressed missing data and physical impossibilities (e.g., 20,000 GPa Elastic Modulus) using grouped median imputation. This preserved the physical alignment with standard alloy grades without distorting the data with extreme outliers.

## Key Results
* **Physical Plausibility:** The cleaned dataset successfully mirrors the recovery and carbide coarsening mechanisms during martensite tempering (negative correlation between tempering temperature and yield strength).
* **Trade-off Verification:** The data aligns with the expected behavior of high-performance structural alloys, accurately depicting the classic Strength-Ductility trade-off.
* **Model Reliability:** Perplexity demonstrated the highest internal consistency, while ChatGPT provided the most realistic "experimental noise."

## Files in this Repository
* ASSIGNMENT_REPORT_2.pdf: Full detailed report including exploratory data analysis and statistical summaries.
* assignment_final_cleaned_data.csv: The finalized, cleaned dataset.
* data_curation.py: The code used for data parsing and imputation.
