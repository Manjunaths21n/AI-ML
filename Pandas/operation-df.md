Consider the following data frame:

data1 = {
    'Name': ['Ashok', 'Bob', 'Chandni', 'Dawood', 'Esha'],
    'Age': [25, 30, 18, 22, 30],
    'City': ['Mumbai', 'Kolkata', 'Delhi', 'Bengaluru', 'Agra'],
    'Income June': [30000, 40000, 50000, 60000, np.nan],
    'Income July': [30500, 40000, 50000, np.nan, 70000]
}

df1 = pd.DataFrame(data1)
 

We could add two columns together, multiply them with a scalar and assign them to a new column as follows:

df1['Tax on Income'] = 0.1 * (df1['Income June'] + df1['Income July'])
 

All Series methods are valid. So we could ensure that addition considers NaN values as 0 as follows:

df1['Tax on Income'] = 0.1 * df1['Income June'].add(df1['Income July'], fill_value = 0) 
 

We could perform mathematical operations along any Series using Series methods. For instance:

df1['Income June'].sum()
 

df1['Income June'].mean()
 

df1['Age'].sort_values()
 

We could use .apply() and .map() to use functions on a complete row or column:

df1['Tax in Dollars'] = df1['Tax on Income'].apply(lambda x: x / 84)
 

We could also apply functions across each row by specifying the correct axis parameter. For instance, if we wanted to type out a tax statement for every row:

df1['Tax Statement'] = df1.apply(lambda row: f"{row['Name']}, aged {row['Age']}, owes a tax of ${row['Tax in Dollars']:.2f}.", axis = 1)
 

You could read up on the axis parameter here. In case the webpage is not working, you may refer to any LLM of your choice and use the following prompt: Explain what the axis parameter means in Pandas and how axis=0 differs from axis=1 when performing operations.

 

We can also chain methods on data frames, much like we can on series:

df2 = df1.loc[df1['Age'] > 20, ['Name', 'City', 'Income June + July']].sort_values('Income June + July').reset_index(drop = True)
 

Next, let’s explore data frame merging techniques.