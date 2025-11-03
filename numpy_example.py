import numpy as np

 
a = np.array([0.5,0.8, 0.9])
b = np.array([0.1,0.2,0.3])
c = a+b
print(c)

print(c.shape   ) #shape of array
print(c.ndim) #number of dimensions
print(c.size) #number of elements
print(c.dtype) #data type of elements
