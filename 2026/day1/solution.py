import pandas as pd
import numpy as np

## Part 1

input_file = "input_1.txt"

data = pd.read_csv(input_file, sep=" ", header=None)

#res = data.value_counts()[:3].values.prod()

res = data.value_counts().index.get_level_values(0)[:3].to_numpy().prod()

print(f"The result of the product of the three most common numbers is: {res}")

""" The result of the product of the three most common numbers is: 126865256 """

## Part 2

res_2 = data.value_counts().index.get_level_values(0)[-3:].to_numpy().prod()

print(f"The result of the product of the three least common numbers is: {res_2}")

""" The result of the product of the three least common numbers is: 22929900 """