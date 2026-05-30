import pandas as pd
import json
import os

# --- 1. Configuration: File Names ---
# Ensure your CSV files are named exactly like this
MECH_FILE = 'mechanical_properties.csv'
META_FILE = 'metadata.csv'
OUTPUT_FILE = 'alloy_database.json'

def clean_data(value):
    """
    Helper function to handle empty cells (NaN) in Excel.
    Replaces them with 'Not Reported' for text or null for missing numbers.
    """
    if pd.isna(value) or value == "":
        return "Not Reported"
    return value

def main():
    print("--- Starting Data Curation Process ---")

    # --- 2. Check if files exist ---
    if not os.path.exists(MECH_FILE):
        print(f"Error: Could not find '{MECH_FILE}'. Make sure it is in this folder.")
        return
    if not os.path.exists(META_FILE):
        print(f"Error: Could not find '{META_FILE}'. Make sure it is in this folder.")
        return

    try:
        # --- 3. Read the CSV files ---
        print(f"Reading {MECH_FILE}...")
        df_mech = pd.read_csv(MECH_FILE)
        
        print(f"Reading {META_FILE}...")
        df_meta = pd.read_csv(META_FILE)

        # --- 4. Validate Data_ID ---
        # Both files must have 'Data_ID' to link them together
        if 'Data_ID' not in df_mech.columns or 'Data_ID' not in df_meta.columns:
            print("Error: Both CSV files must have a 'Data_ID' column.")
            return

        # --- 5. Merge the Data ---
        # This combines rows where Data_ID matches (e.g., WEB_01 to WEB_01)
        print("Merging data...")
        merged_df = pd.merge(df_mech, df_meta, on='Data_ID', how='outer')

        # --- 6. Clean the Data ---
        # Convert the DataFrame to a list of dictionaries
        raw_data = merged_df.to_dict(orient='records')
        
        cleaned_data = []
        for row in raw_data:
            clean_row = {}
            for key, value in row.items():
                # Apply the cleaning function to every cell
                clean_row[key] = clean_data(value)
            cleaned_data.append(clean_row)

        # --- 7. Generate JSON File ---
        print(f"Writing to {OUTPUT_FILE}...")
        with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
            # indent=4 makes it easy for humans to read
            json.dump(cleaned_data, f, indent=4, ensure_ascii=False)

        print("-" * 30)
        print("SUCCESS! Assignment Complete.")
        print(f"Total Data Points: {len(cleaned_data)}")
        print(f"File generated: {os.path.abspath(OUTPUT_FILE)}")
        print("-" * 30)

    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()