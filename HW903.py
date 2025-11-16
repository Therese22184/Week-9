#The author's name is Therese Burns
#Calculate the total sales for each product category in a DataFrame
#containing sales data with columns for product name, category, and sales amount.

import numpy as np
import pandas as pd

#I am using the same dataframe that I created in previous problems and adding columns for category and product name

df = pd.DataFrame({"Date":["1/08/25","10/05/25","6/04/25","13/10/25","7/11/25","3/06/25","14/08/25","25/02/25","9/10/25","8/07/25"],
                   "customer":["Bob Dale","Sally Ride","Reba Macintire","Nerissa Malley","Trisha Giovanni", "Haley Carter","Josh Winter","Lenny Malone","Stewart Little","Kinsley Francis"],
                   "Sale_amnt":[25.0,98.14,213.0,67,425,101.50,76.92,99.10,275.4,158.20],
                   "transaction_ID":[1,2,3,4,5,6,7,8,9,10],
                   "Product name":["Desk Lamp","Side Table","Couch","Standing Lamp","Vanity","Chair","Coffee Table","Mirror","Couch","Dining Table"],
                   "Category":["Lighting","Table","Seating","Lighting","Misc","Seating","Table","Misc","Seating","Table"]}
                  )

#Here I group our data by category and sum the total sale amount for each category and print the result

print(df.groupby("Category")["Sale_amnt"].sum())

