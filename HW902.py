#The author's name is Therese Burns

#Given a DataFrame with sales data
#filter the rows to show only transactions where the sale amount is greater than 100.

import numpy as np
import pandas as pd

#I am going to create a dataframe with sales information here

df = pd.DataFrame({"Date":["1/08/25","10/05/25","6/04/25","13/10/25","7/11/25","3/06/25","14/08/25","25/02/25","9/10/25","8/07/25"],
                   "customer":["Bob Dale","Sally Ride","Reba Macintire","Nerissa Malley","Trisha Giovanni", "Haley Carter","Josh Winter","Lenny Malone","Stewart Little","Kinsley Francis"],
                   "Sale_amnt":[25.0,98.14,213.0,67,425,101.50,76.92,99.10,275.4,158.20],
                   "transaction_ID":[1,2,3,4,5,6,7,8,9,10]})



#This code selects only the rows where the value in the sale amount category is greater than 100
more_than_100 = df[df["Sale_amnt"]>100]

#Here we print to show us the results
print(more_than_100)

