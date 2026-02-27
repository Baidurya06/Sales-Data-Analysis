import pandas as pd

# Load dataset
df = pd.read_csv('sales_data.csv')

# Display first 5 rows
print("First 5 rows of dataset:")
print(df.head())

# Check dataset shape
print("\nDataset Shape (Rows, Columns):")
print(df.shape)

# Check column names
print("\nColumn Names:")
print(df.columns)

# Check data types
print("\nData Types:")
print(df.dtypes)

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Fill missing values (if any)
df.fillna(0, inplace=True)

#Remove duplicate rows
df.drop_duplicates(inplace=True)

# Create new column Total_Sales
df['Total_Sales'] = df['Quantity'] * df['Price']

#Total revenue
total_revenue = df['Total_Sales'].sum()
print(f"\nTotal Revenue: ₹{total_revenue:,.2f}")

#Best selling product
best_product = df.groupby('Product')['Quantity'].sum().idxmax()
print(f"Best Selling Product (by Quantity): {best_product}")

#highest revenue product
top_revenue_product = df.groupby('Product')['Total_Sales'].sum().idxmax()
print(f"Highest Revenue Product: {top_revenue_product}")

#Average product value
avg_order_value = df['Total_Sales'].mean()
print(f"Average Order Value: ₹{avg_order_value:,.2f}")