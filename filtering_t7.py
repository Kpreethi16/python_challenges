import pandas as pd

data={
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'Department' : ['HR', 'IT', 'IT', 'Finance', 'HR'],
    'Salary' : [50000, 60000, 55000, 70000, 52000]
}
df= pd.DataFrame(data)

q75= df['Salary'].quantile(0.75)
high_earners= df[df['Salary'] > q75]
print(high_earners)