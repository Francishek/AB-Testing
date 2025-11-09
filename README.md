# Analyzing A/B Tests

This report presents two analyses: the Fast Food Marketing Campaign A/B Test and the Mobile Games A/B Testing - Cookie Cats.

### Requirements for both Jupyter Notebooks:
 
- Python 3.12.7
- Pandas 2.2.3
- Seaborn 0.13.2
- Matplotlib 3.9.3
- NumPy 2.2.1
- Statsmodels 0.14.4
- Scipy 1.14.1
- Bootstrapped 0.0.2

&nbsp;

### [View the Interactive Dashboard](https://lookerstudio.google.com/s/oq-Ph8yq8M8)

### File utils.py (Data/utils.py) contains two functions:
bootstrap_median_diff - Computes the bootstrap confidence interval for the difference in medians between two datasets.

analytical_median_ci - Approximate analytical confidence interval for the median using order statistics.

&nbsp;

&nbsp;
# Fast Food Marketing Campaign A/B Test 

## Data Source

The dataset is sourced from [Kaggle](https://www.kaggle.com/datasets/chebotinaa/fast-food-marketing-campaign-ab-test).

## 1. Introduction

### Objective & Context

A fast-food chain plans to add a new item to its menu. However, they are still undecided between three possible marketing campaigns for promoting the new product. In order to determine which promotion has the greatest effect on sales, the new item is introduced at locations in several randomly selected markets. A different promotion is used at each location, and the weekly sales of the new item are recorded for the first four weeks.

*Goal:*

Evaluate the A/B testing results to decide which promotion produces the greatest positive impact on sales.

### Target metrics

*Chosen Target Metric:*

The median weekly sales (in thousands) per location serves as the primary target metric.

This metric directly measures the typical sales performance of the new menu item under each of the three marketing promotions.

## 2. Data Preparation

### Importing libraries

### Loading the dataset

### Data Cleaning

- Missing values and duplicates
  
- Finding outliers

## 3. Exploratory Data Analysis (EDA)

- Sample size and variant proportions
  
- Checking for sample ratio mismatch (SRM)
  
- Handling outliers
  
- Boxplot of sales by market size

## 4. Comparative Analysis & Statistical Inference

### Comparative Analysis of the Three Promotions

- We evaluated the sales distribution for normality using a Q-Q plot
  
- Using the Shapiro-Wilk test to test normality
  
- Using Mann-Whitney U test to compare every pair of promotions
  
### Comparative statistical calculations for Promotion 1 and 3

- Analytical confidence interval
  
- Treatment Effect
  
- Bootstrap Confidence Interval for the difference in medians

## 5. Decision

Based on the analysis, the fast-food chain should prioritize Promotion 1, which shows the highest median sales (55.385) compared to Promotion 3 (51.165). The treatment effect of 4.22, supported by both analytical and bootstrap confidence intervals, highlights the practical and statistical significance of the observed improvement. Furthermore, the robust statistical evidence across the Kruskal-Wallis test and Mann-Whitney U tests adds confidence to this conclusion.

## 6. Conclusion

In this analysis, we have chosen the median as the primary measure of central tendency for SalesInThousands due to the non-normal distribution of the data and the presence of outliers. 

Given the non-normality of the data (Q-Q plots, and statistical tests), we employed non-parametric tests to compare groups.

Mann-Whitney U Test: Pairwise comparisons using this test revealed statistically significant differences between promotions.

The analytical confidence intervals for the medians confirm that the central values for Promotions 1 and 3 do not overlap, while the bootstrap confidence interval for the median difference [1.65, 6.46] excludes 0, providing strong evidence of a significant treatment effect.

Based on the analysis, the fast-food chain should prioritize Promotion 1, which shows the higher median sales compared to Promotion 3, which is expected to maximize sales performance and enhance business outcomes.

- Suggestions for Improvement

Time-series analysis: detailed sales analysis over four weeks.

Promotions analysis in different markets (small, medium, large), age of stores.

Additional metrics like average transaction value.


&nbsp;

&nbsp;
# Mobile Games A/B Testing - Cookie Cats

## Data Source

The dataset is sourced from [Kaggle](https://www.kaggle.com/datasets/mursideyarkin/mobile-games-ab-testing-cookie-cats).

## 1. Introduction

### Objective & Context

Cookie Cats conducted an A/B test to determine the impact of moving the first gate in the game from level 30 to level 40. When a player installed the game, they were randomly assigned to either gate_30 (control) or gate_40 (treatment). The purpose is to assess how this change influences key engagement metrics over the first 14 days.

*Goal:* 

Determine whether moving the gate affects player engagement. 

### Target metrics

*Chosen Metric:* 

We use sum_gamerounds as the primary metric because it directly measures how much players engage with the game. 

In this context, higher values of sum_gamerounds indicate greater player engagement, which is our ultimate goal.


*Secondary Metrics:*

Retention metrics (retention_1 and retention_7) to measure how many users return after 1 and 7 days.

This metric evaluate short-term and longer-term user commitment.

## 2. Data Preparation

### Importing libraries

### Loading the dataset

### Data Cleaning

- Missing values and duplicates

- Handling outliers

## 3. Exploratory Data Analysis (EDA)

- Sample size and variant proportions

- Checking for sample ratio mismatch (SRM)

- Checking for sample ratio mismatch (SRM, sum_gamerounds >=40)

- Handling outliers

- Distribusion of sum_gamerounds by versions

- Sample Size and Variant Proportions (sum_gamerounds >= 40)

## 4. Comparative Analysis & Statistical Inference

### Comparative Analysis of the sum_gamerounds for the gate_30 and gate_40

- Checking if the sum_gamerounds distribution is normal

- Using Mann-Whitney U test to compare sum_gamerounds among the gates

### Treatment Effect and Confidence Intervals

- Analytical confidence interval

- Bootstrap Confidence Interval for the difference in median

### Retention metrics

- Aggregate retention rates by gates

- Create contingency tables and conduct Chi-Square tests

## 5. Decision

Since Day 7 retention is higher for gate_30, we recommend keeping the gate at level 30.

## 6. Conclusion

The SRM (for all the dataset, gate_40 = 45489, gate_30 = 44699) indicates that the proportions of users in each group differ slightly from what was expected due to randomization, so we note this as a potential source of bias when interpreting results.

The most reliable solution is to fix the underlying issue and rerun the experiment.

When we filtered sum_gamerounds to played games more and equal than 40 (gate_40 = 13827, gate_30 = 13565), the Chi-square tests p-value indicated no significant sample ratio mismatch.

Given the non-normality of the data (Q-Q plots, Histogram and KDE), we used Mann-Whitney U Test: there is no statistically significant difference in overall engagement between the two groups based on sum_gamerounds. Moreover, the bootstrap CI includes zero, and the overlapping Analytical CI suggest 
that we cannot confidently state that one gate leads to higher engagement (as measured by game rounds played) than the other.

The immediate (Day 1) retention differences are not significant. 

Since Day 7 retention is higher for gate_30, we recommend keeping the gate at level 30.

- Suggestions for Improvemen

Investigate and resolve the underlying cause of SRM. Rerun the experiment with corrected randomization procedures, as SRM can introduce bias in the metrics.

Increase the sample size or experiment duration to ensure that subtle differences in metrics can be reliably detected.

Use additional nonparametric tests or simulations to validate findings, especially given that the engagement data are non-normal.


