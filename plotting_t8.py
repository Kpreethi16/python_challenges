import pandas as pd
import matplotlib.pyplot as plt

data= {
    'Category':['electronics', 'furniture', 'clothing', 'groceries', 'toys'],
    'Sales':[15000, 12000, 8000, 20000, 5000]
}

df= pd.DataFrame(data)
print(df)

Category_sales= df.groupby('Category')['Sales'].sum()
print(Category_sales)

Category_sales.plot(kind='bar', color='skyblue')

plt.title('Total Sales by Product Category')
plt.xlabel('Category')
plt.ylabel('Total Sales ($)')
plt.show()
