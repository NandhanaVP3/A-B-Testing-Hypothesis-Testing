# Website Conversion Rate A/B Testing Project (Large Dataset)

## Overview

Analyze a large dataset (10,000 users) to compare conversion rates between two website versions (A and B) using A/B testing and hypothesis testing.

## Files

- `ab_test_data.csv`: Large synthetic dataset of user visits and conversions.
- `ab_test_analysis.py`: Python script for hypothesis testing.
- `example_output.txt`: Example output after running analysis.

## How to Run

1. **Install Required Packages**
   ```bash
   pip install pandas statsmodels
   ```
2. **Run the Analysis**
   ```bash
   python ab_test_analysis.py
   ```

## Method

- Uses a two-sample z-test to compare conversion rates.
- Prints results and whether the difference is statistically significant.

## Reference

- [A/B Testing with Python](https://towardsdatascience.com/ab-testing-with-python-e5964dd66143)
- [Statsmodels Documentation](https://www.statsmodels.org/)