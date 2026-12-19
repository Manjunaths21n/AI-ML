import pandas as pd

def p(t):
    print(t)

emptyPd = pd.Series()
p("Empty Series:")
p(emptyPd)

p("type :", type(emptyPd))
emptyPd.dtype
emptyPd.ndim
emptyPd.size
emptyPd.shape
emptyPd.index
emptyPd.values
emptyPd.name # None is the default name for a Series without a specified name
emptyPd.describe()

# indexing and slicing

# integer-location based indexing (iloc) or position-based indexing
emptyPd.iloc[3]
emptyPd.iloc[:3]
emptyPd.iloc[1:3] # slice from index 1 to 2 (3 is exclusive)
emptyPd.loc[::-1] # reverse the Series

# label-based indexing (loc) or label-based slicing
emptyPd.loc[3]
emptyPd.loc[:3]
emptyPd.loc[1:3] # slice from label 1 to 3 (inclusive)
emptyPd.loc[::-1] # reverse the Series

pdSeries = pd.Series([1, 2, 3, 4, 5])
pdSeries.sort_values()
pdSeries.sort_values(ascending=False)

pdSeries.sort_index()
pdSeries.sort_index(ascending=False)

pdSeries.rank()
pdSeries.isin([1, 3, 5])
pdSeries.notna() # check for non-missing values
pdSeries.isna() # check for missing values
pdSeries.loc[~pdSeries.isin([1, 3, 5])] # get values not in the list [1, 3, 5]

pdSeries.unique() # get unique values in the Series
pdSeries.value_counts() # get counts of unique values in the Series
pdSeries.dropna() # drop missing values
pdSeries.fillna(0) # fill missing values with 0 and return a new Series
pdSeries.replace(1, 100) # replace value 1 with 100
pdSeries.astype(float) # convert Series to float type
pdSeries.astype(int) # convert Series to int type

# ---------- Operations on Series --------------
s2 = pd.Series([5, 4, 3, 2, 1])
s2 + pdSeries
s2.add(pdSeries) # addition with alignment on index
s2.add(pdSeries, fill_value=0) # fill missing values with 0

s2.sub(pdSeries) # subtraction with alignment on index
s2.mul(pdSeries) # multiplication with alignment on index
s2.div(pdSeries) # division with alignment on index
s2.floordiv(pdSeries) # floor division with alignment on index
s2.mod(pdSeries) # modulo with alignment on index
s2.pow(pdSeries) # exponentiation with alignment on index
s2 - pdSeries
s2 * pdSeries
s2 / pdSeries
s2 // pdSeries
s2 % pdSeries
s2 ** pdSeries


# --------------
# ---------- np.linalg operations on Series --------------
import numpy as np

# what is linear algebra (linalg) in numpy
# Linear algebra in numpy provides functions for matrix and vector operations, 
# such as norms, dot products, matrix multiplication, eigenvalues, embeddings, and more.


np.linalg.norm(pdSeries) # compute the Frobenius norm (L2 norm) of the Series
np.linalg.norm(pdSeries, ord=1) # compute the L1 norm of the Series
np.linalg.norm(pdSeries, ord=np.inf) # compute the L-infinity norm of the Series
