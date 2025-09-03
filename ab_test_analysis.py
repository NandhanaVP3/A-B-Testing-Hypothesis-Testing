import pandas as pd
from statsmodels.stats.proportion import proportions_ztest

# Load the large dataset
df = pd.read_csv('ab_test_data.csv')

# Calculate conversions and visitors for each group
summary = df.groupby('group')['converted'].agg(['sum', 'count'])
conversions = summary['sum']
visitors = summary['count']

print("Conversion rates:")
for group in summary.index:
    rate = conversions[group] / visitors[group]
    print(f"Group {group}: {rate:.2%} ({conversions[group]}/{visitors[group]})")

# Run two-sample z-test for proportions
stat, pval = proportions_ztest(conversions, visitors)
print("\nA/B Test Results:")
print(f"Z-statistic: {stat:.4f}")
print(f"P-value: {pval:.4f}")

if pval < 0.05:
    print("Result: Statistically significant difference between groups.")
else:
    print("Result: No statistically significant difference between groups.")