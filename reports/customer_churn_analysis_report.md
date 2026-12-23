# Customer Churn Analysis Report

## Executive summary

This project examined churn patterns in a telecom customer dataset containing 7,043 customers and 21 fields. A total of 1,869 customers had churned, giving an overall churn rate of 26.54%. The clearest difference in the tenure analysis was among newer customers: 47.44% of customers with 0–12 months of tenure had churned, compared with 11.93% of customers with 37 or more months of tenure.

The results support testing improved onboarding and proactive support for newer customers. Because this is a descriptive analysis, the observed relationships do not prove that tenure or any specific factor causes churn.

## Objective

The objective was to understand the dataset, prepare it for analysis, explore the distribution of customer and churn characteristics, and identify customer segments with higher observed churn rates.

## Dataset and preparation

The source dataset contains 7,043 rows and 21 columns, including customer tenure, contract, service, billing, charges, and churn status.

Preparation steps included:

- Standardizing column names and trimming whitespace from text values.
- Converting `TotalCharges` to numeric values.
- Treating blank `TotalCharges` as zero only for customers with zero tenure, where no accumulated charges are expected.
- Removing duplicate rows and checking the resulting data for missing `TotalCharges`.

The cleaned dataset retained 7,043 rows and had no duplicate rows remaining. The cleaned data and source CSV are generated or supplied separately from this report.

## Analysis and findings

### Overall churn

| Churn status | Customers | Share of dataset |
|---|---:|---:|
| Churned | 1,869 | 26.54% |
| Did not churn | 5,174 | 73.46% |
| **Total** | **7,043** | **100.00%** |

### Churn by tenure segment

| Tenure segment | Customers | Churned customers | Churn rate |
|---|---:|---:|---:|
| New (0–12 months) | 2,186 | 1,037 | 47.44% |
| Developing (13–36 months) | 1,856 | 474 | 25.54% |
| Established (37+ months) | 3,001 | 358 | 11.93% |

The new-customer segment had the highest observed churn rate. The rate was lower in each of the longer-tenure segments. These are comparisons within this dataset and should not be interpreted as causal effects.

### Other categorical comparisons

| Category | Highest-rate group | Customers in group | Churned | Churn rate |
|---|---|---:|---:|---:|
| Contract | Month-to-month | 3,875 | 1,655 | 42.71% |
| Internet service | Fiber optic | 3,096 | 1,297 | 41.89% |
| Payment method | Electronic check | 2,365 | 1,071 | 45.29% |
| Paperless billing | Yes | 4,171 | 1,400 | 33.57% |
| Senior-citizen status | Senior citizen | 1,142 | 476 | 41.68% |

These groups can overlap, and the comparisons do not account for other customer characteristics. Treat them as directions for further investigation, not explanations of why customers churned.

## Recommendations

1. Pilot more structured onboarding for new customers, including clear setup guidance and early check-ins.
2. Investigate contract, service, and payment experiences in the higher-churn groups before changing offers or billing processes.
3. Evaluate retention changes using a defined comparison group and measure churn over a specified period before expanding a program.

## Limitations

- This is a descriptive analysis of the available dataset, not a controlled experiment.
- Other characteristics, such as contract type, service choices, or billing arrangements, may be associated with tenure and churn.
- The analysis does not establish why customers left or predict which individual customers will churn.
- Results may not generalize beyond the dataset's population or time period.

## Conclusion

This analysis examined 7,043 telecom customers and found an overall churn rate of 26.54% (1,869 customers). Within the tenure groups, customers with 0–12 months of tenure had the highest observed churn, at 47.44% (1,037 of 2,186), compared with 11.93% among customers with 37 or more months of tenure. Churn also varied across contract, internet-service, and payment-method groups. The business should investigate these patterns and consider piloting improved onboarding and proactive support for newer customers, then measure whether the changes reduce churn. Because this analysis is observational, it shows associations rather than proving that tenure or any recommendation will cause churn to change.
