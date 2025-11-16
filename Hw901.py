#The author's name is Therese Burns

#Create a Pandas DataFrame from a dictionary of lists,
#where each list represents a column of data.
#Perform basic operations such as displaying the first few rows
#and obtaining summary statistics.


import numpy as np
import pandas as pd

#here I create the initial dictionary that will become our dataframe
di = {"a":[5,8,6,10],"b":[12,18,4,9],"c":[12,14,14,16],"d":[20,15,8,10],"e":[17,14,18,15],"f":[6,17,13,19]}

#here I put the dictionary in the form of a dataframe
df = pd.DataFrame(di)

#this displays the first 2 rows of our dataframe
print(df.head(2))

#this displays the last 3 rows of our dataframe
print(df.tail(3))

#this code gives us the summary statistics for each column of our dataframe
print(df.describe())


#I printed these functions so that I could see the results when I ran the code
