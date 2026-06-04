import pandas as pd

def run_exploratory_analysis():
    print("==================================================")
    print("   TASK 2: EXPLORATORY DATA ANALYSIS (EDA)        ")
    print("==================================================\n")
    
    # 1. Load the dataset
    try:
        df = pd.read_csv("laptop_data.csv")
        print("[SUCCESS] 'laptop_data.csv' successfully loaded.\n")
    except FileNotFoundError:
        print("[ERROR] 'laptop_data.csv' nahi mili. Pehle scraper run karein.")
        return

    # 2. Inspect Data Structure & Variables 
    print("--- 1. DATA STRUCTURE & DATA TYPES ---")
    print(f"Total Records (Rows): {df.shape[0]}")
    print(f"Total Attributes (Columns): {df.shape[1]}\n")
    print("Columns and Data Types:")
    print(df.dtypes)
    print("-" * 50 + "\n")

    # 3. Detect Missing Values / Data Issues 
    print("--- 2. DATA QUALITY & MISSING VALUES DETECTED ---")
    missing_data = df.isnull().sum()
    print(missing_data)
    print("-" * 50 + "\n")

    # 4. Summary Statistics 
    print("--- 3. STATISTICAL SUMMARY OF NUMERIC VARIABLES ---")
    print(df.describe())
    print("-" * 50 + "\n")

    # 5. Feature Engineering: Extract Brand for deeper analysis
    df['Brand'] = df['Title'].apply(lambda x: x.split()[0])

    # 6. Identify Trends & Patterns 
    print("--- 4. IDENTIFYING TRENDS: BRAND-WISE MARKET SHARE & PRICE ---")
    brand_analysis = df.groupby('Brand').agg(
        Total_Products=('Title', 'count'),
        Average_Price_USD=('Price_USD', 'mean'),
        Average_Reviews=('Reviews', 'mean')
    ).reset_index().sort_values(by='Total_Products', ascending=False)
    
    print(brand_analysis.to_string(index=False))
    print("==================================================")

if __name__ == "__main__":
    run_exploratory_analysis()