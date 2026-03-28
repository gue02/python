import numpy as np
import openpyxl
import pandas

file = openpyxl.load_workbook('./data_set_train.xlsx')
ws = file.active

data = []

for row in ws.iter_rows(min_row = 2):
    ls = []
    for cell in row:
        ls.append(cell.value)
    data.append(ls)

arr = np.array(data)

dataset = arr[:, :9]


