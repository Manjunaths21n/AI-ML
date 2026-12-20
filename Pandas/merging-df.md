Consider the following data frames, which share a column called 'Date':

df_volume = pd.read_csv('GOOGL_volume.csv')
df_prices = pd.read_csv('GOOGL_prices.csv')
 

You can merge them in various ways, using 'Date' as the key for the on parameter. An inner join can be done as follows:

df_inner_join = pd.merge(df_volume, df_prices, on = 'Date', how = 'inner')
 

An outer join can be done as follows:

df_outer_join = pd.merge(df_volume, df_prices, on = 'Date', how = 'outer')
 

A left join can be done as follows:

df_left_join = pd.merge(df_volume, df_prices, on = 'Date', how = 'left')
 

A right join can be done as follows:

df_right_join = pd.merge(df_volume, df_prices, on = 'Date', how = 'right')
 

A cross-join doesn’t require a key and can be done as follows:

df_cross_join = pd.merge(df_volume, df_prices, how = 'cross')

You can read more about these types of joins here. In case the webpage is not working, you may refer to any LLM of your choice and use the following prompt: Explain the different types of joins in Pandas and how they are used to combine data frames.

 

You can also stack data frames one above the other as follows:

df_concat_rows = pd.concat([df_volume, df_prices], axis = 0)
 

You can stack them side-by-side as follows:

df_concat_cols = pd.concat([df_volume, df_prices], axis = 1)
 

Next, let’s explore grouping and aggregation concepts.