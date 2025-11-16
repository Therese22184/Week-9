#The author's name is Therese Burns
#Merge two DataFrames using a common column or key (such as an ID or name)
#to combine data from different sources.
#Hint: You may use merge.


import numpy as np
import pandas as pd 

#I am going to use the two dataframes that I created previously and merge then using their common columns

df = pd.DataFrame({"Date":["1/08/25","10/05/25","6/04/25","13/10/25","7/11/25","3/06/25","14/08/25","25/02/25","9/10/25","8/07/25"],
                   "customer":["Bob Dale","Sally Ride","Reba Macintire","Nerissa Malley","Trisha Giovanni", "Haley Carter","Josh Winter","Lenny Malone","Stewart Little","Kinsley Francis"],
                   "Sale_amnt":[25.0,98.14,213.0,67,425,101.50,76.92,99.10,275.4,158.20],
                   "transaction_ID":[1,2,3,4,5,6,7,8,9,10]})


df2 = pd.DataFrame({"Date":["1/08/25","10/05/25","6/04/25","13/10/25","7/11/25","3/06/25","14/08/25","25/02/25","9/10/25","8/07/25"],
                   "transaction_ID":[1,2,3,4,5,6,7,8,9,10],
                   "Product name":["Desk Lamp","Side Table","Couch","Standing Lamp","Vanity","Chair","Coffee Table","Mirror","Couch","Dining Table"],
                   "Category":["Lighting","Table","Seating","Lighting","Misc","Seating","Table","Misc","Seating","Table"]}
                  )

print(df.merge(df2, on = "transaction_ID"))#I use the merge function to combine these dataframes and print the result
