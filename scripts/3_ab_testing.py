import pandas as pd
from scipy.stats import chi2_contingency

def run_ab_test(filepath='website_traffic_ab_test.csv'):
    """
    Reads the A/B test data and performs a Chi-Square test for independence
    to determine if the '1-Click Checkout' (Treatment) significantly improved
    the conversion rate compared to the standard checkout (Control).
    """
    print(f"--- Loading data from {filepath} ---\n")
    try:
        df = pd.read_csv(filepath)
    except FileNotFoundError:
        print(f"Error: {filepath} not found. Please run 1_generate_ab_data.py first.")
        return

    # 1. Calculate Conversion Rates
    summary = df.groupby('group')['converted'].agg(
        total_users='count',
        converted_users='sum'
    ).reset_index()
    
    summary['conversion_rate'] = summary['converted_users'] / summary['total_users']
    
    print("Conversion Rate Summary:")
    for _, row in summary.iterrows():
        print(f"{row['group']}: {row['conversion_rate']:.2%} ({row['converted_users']} / {row['total_users']})")
    print("\n")

    # 2. Prepare data for Chi-Square Test
    # We need a contingency table:
    #             Converted | Not Converted
    # Control   |    a      |      b
    # Treatment |    c      |      d
    
    control_converted = summary.loc[summary['group'] == 'Control', 'converted_users'].values[0]
    control_total = summary.loc[summary['group'] == 'Control', 'total_users'].values[0]
    control_not_converted = control_total - control_converted
    
    treatment_converted = summary.loc[summary['group'] == 'Treatment', 'converted_users'].values[0]
    treatment_total = summary.loc[summary['group'] == 'Treatment', 'total_users'].values[0]
    treatment_not_converted = treatment_total - treatment_converted
    
    contingency_table = [
        [control_converted, control_not_converted],
        [treatment_converted, treatment_not_converted]
    ]
    
    # 3. Run the Chi-Square Test
    # The chi2_contingency function returns the test statistic, p-value, degrees of freedom, and expected frequencies
    chi2_stat, p_value, dof, expected = chi2_contingency(contingency_table)
    
    print("--- Statistical Test Results ---")
    print(f"Chi-Square Statistic: {chi2_stat:.4f}")
    print(f"P-Value: {p_value:.4f}")
    print("\n")
    
    # 4. Business Conclusion
    alpha = 0.05 # 95% confidence level
    
    print("--- Business Conclusion ---")
    if p_value < alpha:
        print(f"Result: STATISTICALLY SIGNIFICANT (p-value {p_value:.4f} < {alpha})")
        print("Conclusion: We REJECT the null hypothesis.")
        print("Recommendation: The '1-Click Checkout' feature caused a statistically significant increase in the conversion rate. We recommend launching the feature to all users.")
    else:
        print(f"Result: NOT STATISTICALLY SIGNIFICANT (p-value {p_value:.4f} >= {alpha})")
        print("Conclusion: We FAIL TO REJECT the null hypothesis.")
        print("Recommendation: There is not enough evidence to prove the '1-Click Checkout' improved conversion rates. We recommend against launching it, or iterating on the design and testing again.")

    # Save results for Power BI
    # We create a simple summary CSV that can be imported into Power BI to create Card visuals
    results_df = pd.DataFrame({
        'Metric': ['Control Conv. Rate', 'Treatment Conv. Rate', 'P-Value', 'Is Significant'],
        'Value': [
            summary.loc[summary['group'] == 'Control', 'conversion_rate'].values[0],
            summary.loc[summary['group'] == 'Treatment', 'conversion_rate'].values[0],
            p_value,
            'Yes' if p_value < alpha else 'No'
        ]
    })
    results_df.to_csv('ab_test_results_summary.csv', index=False)
    print("\n✅ Saved 'ab_test_results_summary.csv' for Power BI dashboards.")

if __name__ == "__main__":
    run_ab_test()
