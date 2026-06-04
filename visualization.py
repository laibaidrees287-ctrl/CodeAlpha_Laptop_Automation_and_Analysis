import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Theme configuration for professional looking visuals
sns.set_theme(style="darkgrid")

def generate_visuals():
    print("==================================================")
    print("   TASK 3: DATA VISUALIZATION & STORYTELLING     ")
    print("==================================================\n")

    try:
        df = pd.read_csv("laptop_data.csv")
    except FileNotFoundError:
        print("[ERROR] 'laptop_data.csv' missing. Cannot generate charts.")
        return

    # Extract brand for targeted visuals
    df['Brand'] = df['Title'].apply(lambda x: x.split()[0])

    # --- CHART 1: Average Price by Brand (Bar Chart) ---
    print("[PROCESSING] Generating Chart 1: Average Price by Brand...")
    plt.figure(figsize=(11, 6))
    
    # Calculating mean directly inside the barplot for accuracy
    sns.barplot(
        data=df, 
        x='Brand', 
        y='Price_USD', 
        estimator='mean', 
        errorbar=None, 
        palette='magma'
    )
    
    plt.title('Market Insights: Average Laptop Price by Brand', fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('Laptop Brand', fontsize=12, labelpad=10)
    plt.ylabel('Average Price (USD)', fontsize=12, labelpad=10)
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    chart1_name = "average_price_by_brand.png"
    plt.savefig(chart1_name, dpi=300)
    print(f"[SUCCESS] Chart saved as '{chart1_name}'\n")
    plt.close()

    # --- CHART 2: Price vs Reviews (Scatter Plot to test correlation) ---
    print("[PROCESSING] Generating Chart 2: Price vs Reviews Scatter Plot...")
    plt.figure(figsize=(11, 6))
    
    sns.scatterplot(
        data=df, 
        x='Price_USD', 
        y='Reviews', 
        hue='Brand', 
        style='Brand', 
        s=100, 
        palette='deep'
    )
    
    plt.title('Hypothesis Testing: Does Higher Price Mean More Reviews?', fontsize=14, fontweight='bold', pad=15)
    plt.xlabel('Price (USD)', fontsize=12, labelpad=10)
    plt.ylabel('Total Review Count', fontsize=12, labelpad=10)
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left', title='Brands')
    plt.tight_layout()
    
    chart2_name = "price_vs_reviews_correlation.png"
    plt.savefig(chart2_name, dpi=300)
    print(f"[SUCCESS] Chart saved as '{chart2_name}'\n")
    plt.close()

    print("==================================================")
    print("All tasks successfully completed and visualized!")
    print("==================================================")

if __name__ == "__main__":
    generate_visuals()