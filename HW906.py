#The author's name is Therese Burns


#Given a list of integers and a target sum,
#use itertools to find all unique combinations
#of the integers that add up to the target sum.

import numpy as np
import pandas as pd
from itertools import combinations
#I will be using the combinations function from itertools to do this

#This is the list of numbers I will be using
ml = [1,2,3,4,5,6,7,8,9]

#This will be my target sum

t = 10
#here i create two lists
a = []#this one will store all our combinations
z = []#this one will store only the combinations that add up to our target number


#this for loop creates a list of combinations for every possible length and adds those lists to a
for x in ml:
    if ml.index(x) != len(ml):
        q = list(combinations(ml,ml.index(x)))#this part creates a list of all combinations with lengths equal to the index of x
        a = a + q#this adds each new list to a

#This for loop sorts through our list of combinations and selects only those that sum to our target number to add to our final list, z
for i in a:
    if sum(i) == t:
        z.append(i)
print(z)#finally, we print our list of combinations that add up to our target
