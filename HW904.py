#The author's name is Therese Burns

#Handle missing data in a DataFrame by either filling missing values
#with a specific value or dropping rows/columns containing missing data.
#Hint: You may use fillna or dropna.

import numpy as np
import pandas as pd 

#I am once again using the same data frameas previous problems, but edited it to include null values for the purposes of this excercise

df = pd.DataFrame({"Date":["1/08/25","10/05/25","6/04/25","13/10/25","7/11/25","3/06/25","14/08/25","25/02/25","9/10/25","8/07/25"],
                   "customer":[None,"Sally Ride","Reba Macintire","Nerissa Malley","Trisha Giovanni", None,"Josh Winter","Lenny Malone","Stewart Little","Kinsley Francis"],
                   "Sale_amnt":[25.0,98.14,213.0,67,425,101.50,76.92,99.10,275.4,158.20],
                   "transaction_ID":[1,2,3,4,5,6,7,8,9,10],
                   "Product name":["Desk Lamp","Side Table","Couch","Standing Lamp","Vanity","Chair","Coffee Table","Mirror","Couch","Dining Table"],
                   "Category":["Lighting","Table","Seating","Lighting",None,"Seating","Table",None,"Seating","Table"]})



df_dropped = df.dropna()#this dropps the entire row that includes the null values


#I print all three dataframes so we can compare the before and after of filling the values, dropping the values, and leaving them as is

print(df)#original dataframe will null values

print(df_dropped)#Data frame with missing values dropped

df_filled = df.fillna({"Category":"Misc","customer":"Anonymous"}, inplace = False)
#I replaced missing values in the customer column with "anonymous", and missing values in the category column with "misc"
#I used inplace = False so that it would not alter the original dataframe

print(df_filled)#data frame with missing values filled in



