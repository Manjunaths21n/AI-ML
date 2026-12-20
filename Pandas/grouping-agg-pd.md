Consider the following data frame:

data = {
    'Department': ['HR', 'HR', 'IT', 'IT', 'Finance', 'Finance', 'Finance'],
    'Product': ['ChatBot', 'Autoflagger', 'ChatBot', 'Autoflagger', 'ChatBot', 'Autoflagger', 'Autoflagger'],
    'Employee': ['Ashok', 'Bob', 'Chandni', 'Dawood', 'Esha', 'Falak', 'Girish'],
    'Salary': [50000, 55000, 60000, 65000, 70000, 72000, 80000],
    'Bonus': [5000, 6000, 7000, 8000, 9000, 9500, 10000]
}

df = pd.DataFrame(data)
 

You can find the sums for each column of every category of Department as follows:

department_sum = df.groupby('Department').sum()
 

Similarly, you could get the count per category as follows:

department_count = df.groupby('Department').count()
 

There are various other aggregation functions that you can use. You can explore grouping data in Pandas here. In case the webpage is not working, you may refer to any LLM of your choice and use the following prompt: Explain how grouping data works in Pandas and describe the different aggregation functions that can be applied to grouped data.

 

You can reshape the data frame in various ways, using methods like .pivot() and .pivot_table(). Try out these commands and try to understand the outputs: 

df_pivoted = df.pivot(index = 'Department', columns = 'Employee', values = 'Salary')
You can perform multiple aggregations in the same line of code. You could even define custom aggregation functions of your own. Let’s ask a large language model (LLM) about this: Ask an LLM of your choice and use the following prompt: Explain how to perform multiple aggregations using regular and custom functions using .groupby() in Pandas.

 

Next, let’s wrap up with a session summary highlighting all key concepts covered.