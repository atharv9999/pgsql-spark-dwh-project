import csv
import os

# --- Configuration ---
# The name of your large source CSV file.
SOURCE_FILE_NAME = 'D:/dwh-project/scripts/data/transactions_final.csv'
# The name of the smaller test file you want to create.
OUTPUT_FILE_NAME = 'D:/dwh-project/scripts/data/Transactions_test20.csv'
# The row number where you want to start copying from (this is the first problematic row).
# Note: This number includes the header. So, 2590001 is the 2,590,001st line in the file.
START_ROW = 2590001
# The number of data rows you want to copy into the new file.
NUM_ROWS_TO_COPY = 20
# --- End of Configuration ---

def create_test_csv():
    """
    Extracts a specific range of rows from a large CSV file to create a smaller test file.
    This helps in isolating and debugging problematic data during bulk imports.
    """
    # Check if the source file exists before proceeding.
    if not os.path.exists(SOURCE_FILE_NAME):
        print(f"Error: The source file '{SOURCE_FILE_NAME}' was not found.")
        print("Please make sure the script is in the same directory as your CSV file.")
        return

    try:
        # Open the large source file for reading and the new output file for writing.
        with open(SOURCE_FILE_NAME, 'r', newline='', encoding='utf-8') as infile, \
             open(OUTPUT_FILE_NAME, 'w', newline='', encoding='utf-8') as outfile:

            # Create CSV reader and writer objects to handle the data properly.
            reader = csv.reader(infile)
            writer = csv.writer(outfile)

            print(f"Reading from '{SOURCE_FILE_NAME}'...")

            # 1. Read and write the header row.
            header = next(reader)
            writer.writerow(header)

            # Calculate the start and end line numbers for data rows (0-indexed).
            # We subtract 2: 1 for the header and 1 because enumeration is 0-indexed.
            start_index = START_ROW - 2
            end_index = start_index + NUM_ROWS_TO_COPY

            # 2. Iterate through the source file to find the target rows.
            rows_written = 0
            for i, row in enumerate(reader):
                # Check if the current row is in our desired range.
                if i >= start_index and i < end_index:
                    writer.writerow(row)
                    rows_written += 1
                
                # 3. Stop reading the large file once we have all the rows we need.
                if rows_written >= NUM_ROWS_TO_COPY:
                    break
            
            if rows_written > 0:
                print(f"\nSuccess! Created '{OUTPUT_FILE_NAME}' with {rows_written} rows.")
                print(f"This file contains rows from {START_ROW} to {START_ROW + rows_written - 1} of the original file.")
            else:
                print(f"\nWarning: No rows were written. The file '{SOURCE_FILE_NAME}' may have fewer than {START_ROW} rows.")

    except FileNotFoundError:
        print(f"Error: Could not find the file '{SOURCE_FILE_NAME}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Run the function
if __name__ == "__main__":
    create_test_csv()
