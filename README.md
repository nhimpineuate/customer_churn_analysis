# Customer Churn Analysis

A reproducible exploratory analysis of telecom customer churn, prepared for the Saiket Systems Business Analysis Internship. The project cleans and validates the customer dataset, explores churn patterns, compares tenure segments, and summarizes practical retention recommendations.

## Project findings

- The dataset contains **7,043 customers** and **21 fields**.
- **1,869 customers churned**, an overall churn rate of **26.54%**.
- Churn was highest among customers with **0–12 months of tenure**: **47.44% (1,037 of 2,186)**.
- Churn was **25.54%** among customers with 13–36 months of tenure and **11.93%** among customers with 37 or more months.
- Selected category comparisons also showed higher churn among month-to-month contract customers (**42.71%**) and electronic-check customers (**45.29%**).
- These are descriptive associations, not proof that tenure causes churn.

See the [full analysis report](reports/customer_churn_analysis_report.md) for the methodology, recommendations, and limitations.

## Visualizations

### Overall churn distribution

![Customer churn distribution](outputs/figures/01_churn_distribution.png)

### Churn rate by tenure segment

![Churn rate by tenure segment](outputs/figures/tenure_segment_churn_rate.png)

### Customer tenure distribution

![Customer tenure distribution](outputs/figures/distribution_tenure.png)

### Monthly charges distribution

![Monthly charges distribution](outputs/figures/distribution_monthlycharges.png)

### Total charges distribution

![Total charges distribution](outputs/figures/distribution_totalcharges.png)

### Churn by contract type

![Churn by contract type](outputs/figures/churn_by_contract.png)

### Churn by internet service

![Churn by internet service](outputs/figures/churn_by_internetservice.png)

### Churn by payment method

![Churn by payment method](outputs/figures/churn_by_paymentmethod.png)

### Churn by paperless billing

![Churn by paperless billing](outputs/figures/churn_by_paperlessbilling.png)

### Churn by senior-citizen status

![Churn by senior-citizen status](outputs/figures/churn_by_seniorcitizen.png)

## Project structure

```text
Customer_Churn_Analysis_Internship/
├── data/
│   ├── raw/
│   │   └── Telco_Customer_Churn_Dataset.csv  # Input dataset (kept out of Git)
│   └── processed/
│       └── telco_customer_churn_clean.csv    # Generated cleaned dataset
├── notebooks/
│   └── Customer_Churn_Analysis.ipynb
├── outputs/
│   ├── figures/                              # Generated PNG charts
│   └── reports/
│       └── customer_churn_analysis_summary.xlsx
├── reports/
│   └── customer_churn_analysis_report.md
├── src/
│   └── data_cleaning.py
├── LICENSE
├── requirements.txt
└── README.md
```

## Requirements and setup

Python 3.10 or later is recommended. From the project root, create and activate a virtual environment, then install the dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

On Windows PowerShell, activate the environment with:

```powershell
.venv\Scripts\Activate.ps1
```

## Dataset

The notebook expects the source CSV at:

```text
data/raw/Telco_Customer_Churn_Dataset.csv
```

Obtain the CSV through the authorized internship source and save it at that path. This project does not include an automatic downloader.

The raw and processed CSV files are excluded by `.gitignore`, so they are not included when this project is pushed to GitHub. Anyone cloning the repository will need to obtain the dataset separately. Confirm the dataset's sharing terms before publishing or redistributing it.

## Run the analysis

1. Open the project folder in VS Code or start Jupyter from the project root:

   ```bash
   jupyter notebook
   ```

2. Select the project's `.venv` Python environment as the notebook kernel.
3. Open and run `notebooks/Customer_Churn_Analysis.ipynb` from top to bottom.

The notebook loads the raw data, creates the cleaned dataset, performs exploratory and segment analysis, saves charts, and exports an Excel summary. The chart images shown above are not excluded by `.gitignore`, so they can be committed and rendered on GitHub. Rerun the notebook to regenerate them.

## Data preparation and method

The analysis standardizes column names and text whitespace, converts `TotalCharges` to a numeric field, removes duplicate rows, and fills blank `TotalCharges` with zero only for customers whose tenure is zero. It then uses descriptive statistics, churn counts/rates, and tenure-based segment comparisons. It does not train a predictive model or establish causal relationships.

## Generated files

- Cleaned data: `data/processed/telco_customer_churn_clean.csv`
- Charts: `outputs/figures/`
- Excel summary: `outputs/reports/customer_churn_analysis_summary.xlsx`
- Written report: `reports/customer_churn_analysis_report.md`

The CSV files and Excel workbook are ignored by Git. Commit the chart images in `outputs/figures/` alongside this README so the visualizations render on GitHub.

## Scope and limitations

- The results describe the supplied dataset and may not generalize to other time periods or customer populations.
- Customer groups may differ in other ways, so observed churn-rate differences do not show cause and effect.
- The suggested onboarding and early-tenure support actions should be piloted and evaluated before being treated as proven interventions.
- Check the internship's ownership and publication terms before making the repository public or sharing the dataset.

## License

This project’s code is licensed under the [MIT License](LICENSE). The dataset is excluded from this repository and is not covered by this license; its source terms apply separately.
