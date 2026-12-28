import pandas as pd

data = {
    'customer': ['Rahul','Priya','Amit','Sneha','Kiran','Ananya','Vikram','Divya','Rohan','Meera'],
    'region': ['West','East','West','Central','South','West','East','Central','South','West'],
    'category': ['Technology','Furniture','Technology','Office Supplies','Furniture','Furniture','Technology','Technology','Office Supplies','Office Supplies'],
    'sales': [1200,800,1500,400,950,1100,2000,1300,300,500],
    'profit': [300,120,450,80,140,200,600,350,60,110]
}

df = pd.DataFrame(data)
print(df)
print("\nTotal Sales:", df['sales'].sum())
print("Total Profit:", df['profit'].sum())
print("\nSales by Region:")
print(df.groupby('region')['sales'].sum().sort_values(ascending=False))
print("\nSales by Category:")
print(df.groupby('category')['sales'].sum().sort_values(ascending=False))
print("\nTop Customer:")
print(df.sort_values('sales', ascending=False).head(1))
print("\nAverage Sales:", df['sales'].mean())
print("Profit Margin %:", round(df['profit'].sum()/df['sales'].sum()*100, 2))