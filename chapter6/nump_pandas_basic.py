import numpy as np
import pandas as pd

# PANDAS: creating a DataFrame
my_data_frame = pd.DataFrame({'first_column' : [1,2,3],
                              'second_column' : [4,5,6]})

# NUMPY: creating an array
my_array = np.array([[1,4],[2,5],[3,6]])

# print(my_data_frame)
# print(my_array)


# Concatenation and reshaping np arrays:
first_array = np.array([ 1, 2, 3, 5, 8, 13])
second_array = np.array([21, 34, 55, 89, 144, 233])
# makes a 2-D array that infers the number of rows from the arrays length (-1) and sets the number of columns to 1 (1)
first_array = np.reshape(first_array,(-1,1))
# # print(first_array)
second_array = np.reshape(second_array,(-1,1))

# Concatenating arrays by columns:
combined_array = np.concatenate((first_array, second_array),axis=1)
# print(combined_array)
# Concatenating both arrays by rows
combined_array = np.concatenate((first_array, second_array), axis = 0)
# print(combined_array)

# Concatenating and reshaping pandas DataFrames:
first_dataframe = pd.DataFrame({'first_column' : [1,2,3], 
                                'second_column' : [4,5,6]})
second_dataframe = pd.DataFrame({'first_column': [7,8,9],
                                 'second_column' : [10,11,12]})

# combine by columns:
combinded_dataframe = pd.concat([first_dataframe, second_dataframe], axis=1)
print('combined by columns')
print(combinded_dataframe)
# combine by rows:
combinded_dataframe = pd.concat([first_dataframe, second_dataframe], axis=0)
print('combined by rows')
print(combinded_dataframe)
