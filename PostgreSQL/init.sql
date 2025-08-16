--craete staging table for raw transaction data
CREATE TABLE stage_transactions (
    tid TEXT, cid TEXT, pid TEXT, quantity INTEGER,amount NUMERIC(10,2), 
    tdate TIMESTAMP, channel TEXT,
    payment_type TEXT, locid TEXT
);

--dates dimention which will make date related queries faster
CREATE TABLE dim_dates (
    datekey SERIAL PRIMARY KEY, full_date DATE UNIQUE NOT NULL,
    day_of_week INTEGER, month INTEGER, quarter INTEGER, year INTEGER
);

--customer data dim
CREATE TABLE dim_customers (
    customer_key SERIAL PRIMARY KEY, cid TEXT UNIQUE NOT NULL, cname TEXT,
    email TEXT, gender TEXT, age INTEGER, signup_date DATE, locid TEXT
);

--products data dim
CREATE TABLE dim_products (
    products_key SERIAL PRIMARY KEY, pid TEXT UNIQUE NOT NULL, pname TEXT,
    category TEXT, subcategory TEXT, brand TEXT, base_price NUMERIC(10,2)
);

--locations data dim
CREATE TABLE dim_locations (
    location_key SERIAL PRIMARY KEY, locid TEXT UNIQUE NOT NULL, city TEXT,
    state_region TEXT, country TEXT
);

--Final fact table using data from above dimentions
CREATE TABLE fact_sales (
    transaction_key SERIAL PRIMARY KEY, tid TEXT,
    date_key INTEGER REFERENCES dim_dates(data_key),
    customer_key INTEGER REFERENCES dim_customers(customer_key),
    product_key INTEGER REFERENCES dim_products(products_key),
    location_key INTEGER REFERENCES dim_locations(location_key),
    tdate TIMESTAMP, channel TEXT, payment_type TEXT,
    quantity INTEGER, amount NUMERIC(10,2)
);