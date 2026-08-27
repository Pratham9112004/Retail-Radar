import pandas as pd
import numpy as np

def generate_ab_test_data(n_users=10000):
    """
    Generates synthetic website traffic and conversion data for an A/B test.
    The test compares a standard checkout (Control) vs a '1-Click Checkout' (Treatment).
    """
    np.random.seed(42)
    
    # 50/50 split between Control and Treatment
    group = np.random.choice(['Control', 'Treatment'], size=n_users, p=[0.5, 0.5])
    
    # Base conversion rate ~15% for Control, ~18% for Treatment
    conversion_prob = np.where(group == 'Control', 0.15, 0.18)
    converted = np.random.binomial(1, conversion_prob)
    
    # Generate random session durations (Treatment might be slightly faster)
    session_duration = np.where(
        group == 'Control',
        np.random.normal(loc=120, scale=30, size=n_users),
        np.random.normal(loc=105, scale=25, size=n_users)
    )
    session_duration = np.maximum(10, session_duration) # Minimum 10 seconds
    
    df = pd.DataFrame({
        'user_id': [f"user_{i}" for i in range(1, n_users + 1)],
        'group': group,
        'converted': converted,
        'session_duration_sec': np.round(session_duration, 1)
    })
    
    # Save to CSV
    df.to_csv('website_traffic_ab_test.csv', index=False)
    print(f"✅ Generated A/B test data for {n_users} users and saved to 'website_traffic_ab_test.csv'")
    
    # Print summary
    summary = df.groupby('group')['converted'].agg(['count', 'mean']).rename(columns={'count': 'users', 'mean': 'conversion_rate'})
    summary['conversion_rate'] = (summary['conversion_rate'] * 100).round(2).astype(str) + '%'
    print("\nSummary:")
    print(summary)

if __name__ == "__main__":
    generate_ab_test_data()
