import pandas as pd
import random
from datetime import datetime, timedelta
import json
import os

# --- Configuration ---
NUM_TRANSACTIONS = 10_000_000
CHUNK_SIZE = 100_000  # Process 100,000 rows at a time
START_TIMESTAMP = datetime(2020, 1, 1, 0, 0, 0)
OUTPUT_CSV = 'data/transactions_final.csv'

# --- File Paths ---
CUSTOMERS_CSV = 'data/customers.csv'
PRODUCTS_CSV = 'data/products.csv'
LOCATIONS_CSV = 'data/locations.csv'

# --- Load base data ---
try:
    customers_df = pd.read_csv(CUSTOMERS_CSV)
    products_df = pd.read_csv(PRODUCTS_CSV)
    locations_df = pd.read_csv(LOCATIONS_CSV)
except FileNotFoundError as e:
    print(f"Error: Required CSV file not found: {e.filename}")
    exit()

# --- Pre-processing for faster generation ---
product_prices = products_df.set_index('pid')['base_price'].to_dict()
customer_locids = customers_df.set_index('cid')['locid'].to_dict()

# --- Data Skew Configuration ---
skewed_products = ['p901', 'p908', 'p925']
all_products = skewed_products + [p for p in products_df['pid'] if p not in skewed_products]
skewed_product_weights = [0.8] * len(skewed_products) + [0.2] * (len(products_df) - len(skewed_products))

# --- Main Generation Logic ---
transactions_chunk = []
current_timestamp = START_TIMESTAMP
header_written = False

# Ensure the output directory exists
os.makedirs(os.path.dirname(OUTPUT_CSV), exist_ok=True)


print(f"Generating {NUM_TRANSACTIONS} sequential transactions in chunks of {CHUNK_SIZE}...")
for i in range(NUM_TRANSACTIONS):
    # Increment timestamp for each transaction
    current_timestamp += timedelta(seconds=random.randint(1, 60))
    tdate = current_timestamp.strftime('%Y-%m-%d %H:%M:%S')

    # Generate a single transaction record
    tid = f"t{i+1:07d}"
    random_pid = random.choices(all_products, weights=skewed_product_weights, k=1)[0]
    random_cid = random.choice(customers_df['cid'].tolist())
    base_price = product_prices.get(random_pid, 0.0)
    quantity = random.choices([1, 2, 3, 4, 5], weights=[0.7, 0.15, 0.08, 0.05, 0.02], k=1)[0]
    amount = round(base_price * quantity, 2)
    channel = random.choice([ 'Web', 'Mobile','Store'])
    payment_type = random.choices(['credit-card', 'cash', 'Online', None], weights=[0.4, 0.3, 0.2, 0.1], k=1)[0]
    locid = customer_locids.get(random_cid)

    transactions_chunk.append({
        'tid': tid, 'cid': random_cid, 'pid': random_pid, 'quantity': quantity,
        'amount': amount, 'tdate': tdate, 'channel': channel,
        'payment_type': payment_type, 'locid': locid
    })

    # When the chunk is full, write it to the CSV and clear the list
    if len(transactions_chunk) >= CHUNK_SIZE:
        chunk_df = pd.DataFrame(transactions_chunk)
        # Write header only for the first chunk, then append for subsequent ones
        chunk_df.to_csv(OUTPUT_CSV, mode='a', header=not header_written, index=False)
        header_written = True
        transactions_chunk = []  # Clear the list to free up memory
        print(f"  ... Wrote chunk. Total rows: {i + 1}")

# After the loop, write any remaining transactions left in the list
if transactions_chunk:
    chunk_df = pd.DataFrame(transactions_chunk)
    chunk_df.to_csv(OUTPUT_CSV, mode='a', header=not header_written, index=False)
    print(f"  ... Wrote final chunk. Total rows: {NUM_TRANSACTIONS}")

print(f"Successfully generated transactions and saved to '{OUTPUT_CSV}'.")
