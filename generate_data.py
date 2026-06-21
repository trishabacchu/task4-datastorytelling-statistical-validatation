import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_ab_test_data(num_samples=1000, seed=42):
    np.random.seed(seed)
    
    # Generate visitor IDs
    visitor_ids = [f"VIS-{100000 + i}" for i in range(num_samples)]
    
    # Distribute visitors evenly between Control and Treatment
    groups = ['control'] * (num_samples // 2) + ['treatment'] * (num_samples // 2)
    np.random.shuffle(groups)
    
    # Base timestamps over the last 14 days
    start_date = datetime.now() - timedelta(days=14)
    timestamps = [start_date + timedelta(
        days=int(np.random.randint(0, 14)),
        hours=int(np.random.randint(0, 24)),
        minutes=int(np.random.randint(0, 60)),
        seconds=int(np.random.randint(0, 60))
    ) for _ in range(num_samples)]
    
    # Sort by timestamp
    sorted_indices = np.argsort(timestamps)
    visitor_ids = [visitor_ids[i] for i in sorted_indices]
    groups = [groups[i] for i in sorted_indices]
    timestamps = [timestamps[i] for i in sorted_indices]
    
    data = []
    
    for i in range(num_samples):
        group = groups[i]
        
        if group == 'control':
            # Control: Old layout
            # 8.4% conversion rate
            converted = 1 if np.random.rand() < 0.084 else 0
            # Mean session duration: 72s, std dev: 25s
            duration = max(5, int(np.random.normal(72, 25)))
            # 40% bounce rate (session < 15s or random bounce)
            bounce = 1 if (duration < 15 or np.random.rand() < 0.35) else 0
        else:
            # Treatment: New layout (optimized visual hierarchy and UX)
            # 14.2% conversion rate (+5.8% absolute improvement)
            converted = 1 if np.random.rand() < 0.142 else 0
            # Mean session duration: 118s, std dev: 35s (+46s improvement)
            duration = max(5, int(np.random.normal(118, 35)))
            # 22% bounce rate (much lower due to improved engagement)
            bounce = 1 if (duration < 15 or np.random.rand() < 0.18) else 0
            
        data.append({
            'visitor_id': visitor_ids[i],
            'timestamp': timestamps[i].strftime('%Y-%m-%d %H:%M:%S'),
            'group': group,
            'session_duration_sec': duration,
            'bounce': bounce,
            'converted': converted
        })
        
    df = pd.DataFrame(data)
    df.to_csv('website_ab_test_data.csv', index=False)
    print("Successfully generated 'website_ab_test_data.csv' with 1,000 visitor sessions.")

if __name__ == "__main__":
    generate_ab_test_data()
