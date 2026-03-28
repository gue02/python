import pandas as pd
import numpy as np

df = pd.read_csv("data_set_train.xlsx - data_set.csv")
arr = df.to_numpy()

yyyyqrt = arr[:,1].astype(str)

mask_2006Q1 = (yyyyqrt == '2006Q1')  
dataset_2006Q1 = arr[mask_2006Q1]

mask_2007 = np.char.startswith(yyyyqrt, '2007')
dataset_2007 = arr[mask_2007]