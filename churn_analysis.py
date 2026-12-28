import pandas as pd

data = {
 'customer': ['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O'],
 'contract': ['Monthly','Monthly','Yearly','Monthly','Yearly','Monthly','Yearly','Monthly','Monthly','Yearly','Monthly','Yearly','Monthly','Monthly','Yearly'],
 'monthly_charge': [80,90,50,85,45,95,55,70,88,48,92,52,78,85,50],
 'tenure_months': [2,3,24,1,36,4,18,6,2,30,3,20,5,2,28],
 'churn': ['Yes','Yes','No','Yes','No','Yes','No','No','Yes','No','Yes','No','Yes','Yes','No']
}
df = pd.DataFrame(data)
print(df)
print("\nChurn Count:")
print(df['churn'].value_counts())
print("\nChurn Rate %:", round((df['churn']=='Yes').mean()*100,2))
print("\nChurn by Contract:")
print(df.groupby(['contract','churn']).size())
print("\nAvg Monthly Charge by Churn:")
print(df.groupby('churn')['monthly_charge'].mean())

print("\nAvg Tenure by Churn:")
print(df.groupby('churn')['tenure_months'].mean())

print("\nHigh Risk Customers (Monthly + Charge > 80):")
print(df[(df['contract']=='Monthly') & (df['monthly_charge']>80)])