import numpy as np

arr = np.array([1,2,3,4])

zeros_arr = np.zeros((3,5), dtype=int)
print(zeros_arr)
ones_arr = np.ones((2, 10), dtype = int)
print(ones_arr)
range_arr = np.arange(2, 22).reshape(4, 5)
print(range_arr)

print(np.add(arr,arr))
print(arr + 1)