import pandas as pd
import random
from datetime import datetime, timedelta
import json
import numpy as np

# 1. INCREASED VOLUME
NUM_TRANSACTIONS = 10_000_000 # Increased from 50,000 to 10 million

# --- File Paths ---
CUSTOMERS_CSV = 'data/customers.csv'
PRODUCTS_CSV = 'data/products.csv'
LOCATIONS_CSV = 'data/locations.csv'
OUTPUT_CSV = 'data/transactions_complex.csv' # New output file name

# --- Load base data ---
try:
    customers_df = pd.read_csv(CUSTOMERS_CSV)
    products_df = pd.read_csv(PRODUCTS_CSV)
    locations_df = pd.read_csv(LOCATIONS_CSV)
except FileNotFoundError as e:
    print(f"Error: Required CSV file not found: {e.filename}")
    exit()

# --- Pre-processing for faster generation ---
customers_df['signup_date'] = pd.to_datetime(customers_df['signup_date'])
product_prices = products_df.set_index('pid')['base_price'].to_dict()
customer_info = customers_df.set_index('cid')[['signup_date', 'locid']].to_dict('index')

# --- Main Generation Logic ---
transactions = []
start_date = datetime(2022, 1, 1)
end_date = datetime(2025, 7, 20)
time_delta_days = (end_date - start_date).days

# 2. INTRODUCE DATA SKEW
skewed_products = ['p901', 'p908', 'p925'] # These products will be much more popular
skewed_product_weights = [0.8] * len(skewed_products) + [0.2] * (len(products_df) - len(skewed_products))
all_products = skewed_products + [p for p in products_df['pid'] if p not in skewed_products]


print(f"Generating {NUM_TRANSACTIONS} complex transactions...")
for i in range(NUM_TRANSACTIONS):
    if i % 100000 == 0 and i > 0:
        print(f"  ...generated {i} transactions")

    tid = f"t{i+1:07d}" # Padded for larger number

    # --- Select skewed product and random customer ---
    random_pid = random.choices(all_products, weights=skewed_product_weights, k=1)[0]
    random_cid = random.choice(customers_df['cid'].tolist())

    base_price = product_prices.get(random_pid, 0.0)
    quantity = random.choices([1, 2, 3, 4, 5], weights=[0.7, 0.15, 0.08, 0.05, 0.02], k=1)[0]
    amount = round(base_price * quantity, 2)

    # 3. EXPANDED TIME RANGE (already good, ensuring it's used)
    random_days = random.randint(0, time_delta_days)
    tdate = (start_date + timedelta(days=random_days)).strftime('%Y-%m-%d')

    # 4. ADD DATA QUALITY ISSUES
    # Inconsistent channel names
    channel = random.choice(['web', 'Web', 'mobile', 'Mobile', 'store', 'Store'])
    # Introduce NULLs (blanks in CSV)
    payment_type = random.choices(['credit-card', 'cash', 'Online', None], weights=[0.4, 0.3, 0.2, 0.1], k=1)[0]
    locid = customer_info[random_cid]['locid']

    # 5. ADD SEMI-STRUCTURED DATA (JSON)
    notes = None
    if random.random() < 0.1: # 10% of transactions have notes
        notes_data = {
            'promo_code_used': random.choice(['SAVE10', 'FREESHIP', 'SUMMER25', None]),
            'is_return': random.choice([True, False])
        }
        # Convert dictionary to a JSON string
        notes = json.dumps({k: v for k, v in notes_data.items() if v is not None})


    transactions.append({
        'tid': tid,
        'cid': random_cid,
        'pid': random_pid,
        'quantity': quantity,
        'amount': amount,
        'tdate': tdate,
        'channel': channel,
        'payment_type': payment_type,
        'locid': locid,
        'notes': notes
    })

transactions_df = pd.DataFrame(transactions)
transactions_df.to_csv(OUTPUT_CSV, index=False)
print(f"Successfully generated {NUM_TRANSACTIONS} complex transactions and saved to '{OUTPUT_CSV}'.")