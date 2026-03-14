import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
import datetime

def generate_synthetic_data(filename="synthetic_sales_data.csv"):
    np.random.seed(42)
    
    # Generate 1000 rows
    num_rows = 1000
    
    product_categories = ['Electronics', 'Clothing', 'Home & Garden', 'Sports', 'Toys']
    regions = ['North', 'South', 'East', 'West', 'Central']
    
    # Dates for 2023
    start_date = datetime.datetime(2023, 1, 1)
    end_date = datetime.datetime(2023, 12, 31)
    date_list = [start_date + datetime.timedelta(days=int(x)) for x in np.random.randint(0, (end_date - start_date).days, num_rows)]
    
    products = np.random.choice(product_categories, size=num_rows)
    regions_sel = np.random.choice(regions, size=num_rows)
    
    quantity = np.random.randint(1, 10, size=num_rows)
    unit_price = np.random.uniform(10.0, 500.0, size=num_rows)
    
    # Introduce seasonality logic for Electronics in Nov/Dec
    for i in range(num_rows):
        if products[i] == 'Electronics' and date_list[i].month in [11, 12]:
            quantity[i] = quantity[i] * 2  # Higher quantity during holidays
    
    df = pd.DataFrame({
        'Date': date_list,
        'Region': regions_sel,
        'Product_Category': products,
        'Quantity': quantity,
        'Unit_Price': unit_price
    })
    
    df['Revenue'] = df['Quantity'] * df['Unit_Price']
    df.to_csv(filename, index=False)
    print(f"Generated {filename}")
    return filename

def perform_analysis(filename):
    df = pd.read_csv(filename)
    df['Date'] = pd.to_datetime(df['Date'])
    df['Month'] = df['Date'].dt.to_period('M').astype(str)
    
    # KPIs
    total_revenue = df['Revenue'].sum()
    average_order_value = df['Revenue'].mean()
    
    top_regions = df.groupby('Region')['Revenue'].sum().sort_values(ascending=False)
    top_products = df.groupby('Product_Category')['Revenue'].sum().sort_values(ascending=False)
    
    monthly_sales = df.groupby('Month')['Revenue'].sum().reset_index()
    
    return {
        'total_revenue': total_revenue,
        'aov': average_order_value,
        'top_regions': top_regions,
        'top_products': top_products,
        'monthly_sales': monthly_sales
    }

def create_pdf_report(analysis_results, pdf_filename="Project1_Sales_Summary.pdf"):
    with PdfPages(pdf_filename) as pdf:
        # Page 1: KPIs and Text
        fig1 = plt.figure(figsize=(8.5, 11))
        fig1.clf()
        plt.axis('off')
        
        y_pos = 0.95
        plt.text(0.5, y_pos, "Project 1: Sales Analysis Summary", ha='center', va='top', fontsize=20, fontweight='bold')
        y_pos -= 0.1
        
        plt.text(0.1, y_pos, "Key Performance Indicators (KPIs)", fontsize=16, fontweight='bold')
        y_pos -= 0.05
        plt.text(0.1, y_pos, f"Total Revenue: ${analysis_results['total_revenue']:,.2f}", fontsize=12)
        y_pos -= 0.03
        plt.text(0.1, y_pos, f"Average Order Value: ${analysis_results['aov']:,.2f}", fontsize=12)
        
        y_pos -= 0.08
        plt.text(0.1, y_pos, "Top Region Performance", fontsize=16, fontweight='bold')
        y_pos -= 0.05
        top_region_name = analysis_results['top_regions'].index[0]
        top_region_rev = analysis_results['top_regions'].iloc[0]
        plt.text(0.1, y_pos, f"Leading Region: {top_region_name} (${top_region_rev:,.2f})", fontsize=12)
        
        y_pos -= 0.08
        plt.text(0.1, y_pos, "Business Recommendations", fontsize=16, fontweight='bold')
        y_pos -= 0.05
        plt.text(0.1, y_pos, "1. Focus marketing efforts in top-performing regions like " + top_region_name + ".", fontsize=12)
        y_pos -= 0.03
        top_product_name = analysis_results['top_products'].index[0]
        plt.text(0.1, y_pos, f"2. Continue stocking and promoting {top_product_name} as it drives the most revenue.", fontsize=12)
        y_pos -= 0.03
        plt.text(0.1, y_pos, "3. Prepare inventory for seasonal spikes, observing the trend in the line chart.", fontsize=12)
        
        pdf.savefig(fig1)
        plt.close()
        
        # Page 2: Charts
        fig2, axes = plt.subplots(3, 1, figsize=(8.5, 11))
        fig2.tight_layout(pad=5.0)
        
        # Monthly trend
        axes[0].plot(analysis_results['monthly_sales']['Month'], analysis_results['monthly_sales']['Revenue'], marker='o', linestyle='-')
        axes[0].set_title('Revenue Seasonality / Trends', fontsize=14)
        axes[0].set_ylabel('Revenue ($)')
        axes[0].tick_params(axis='x', rotation=45)
        
        # Top Products
        analysis_results['top_products'].plot(kind='bar', ax=axes[1], color='skyblue')
        axes[1].set_title('Revenue by Product Category', fontsize=14)
        axes[1].set_ylabel('Revenue ($)')
        axes[1].tick_params(axis='x', rotation=0)
        
        # Top Regions
        analysis_results['top_regions'].plot(kind='bar', ax=axes[2], color='lightgreen')
        axes[2].set_title('Revenue by Region', fontsize=14)
        axes[2].set_ylabel('Revenue ($)')
        axes[2].tick_params(axis='x', rotation=0)
        
        pdf.savefig(fig2)
        plt.close()
        
    print(f"Generated {pdf_filename}")

if __name__ == "__main__":
    data_file = generate_synthetic_data()
    results = perform_analysis(data_file)
    create_pdf_report(results)
    print("Project 1 completed successfully.")
