import numpy as np
print("Numpy imported successfully", np.__version__)

list = [1,2,3,4]
list = list * 2
print(list)

list_1 = np.array([1,2,3,4])
print(list_1)

array_1 = list_1 * 2
print(array_1)
array = np.array([['A', 'B', 'C'],
                  ['D', 'E', 'F'],
                  ['G', 'H', 'I']])
print(array.ndim)
print(array.shape)
print(array[0][1]) #multidimensional indexing
print(array[0,1])

word = array[0,1] + array[1,1] + array[1,1]
print(word)

slicing = np.array([[1,2,3,4],
                    [5,6,7,8],
                    [9,10,11,12],
                    [13,14,15,16]])
print(slicing[-1])
#array[start:end:step], exclusive
print(slicing[1:])
print(slicing[1:4])
print(slicing[0:4:2])
print(slicing[::2])
print(slicing[::-1])
#columns 
print(slicing[:, 2])
print(slicing[:, 0:3])
print(slicing[:, ::-1])
print(slicing[0:2, 2:4])

#Scalar arithmetic 
#list_1 = np.array([1,2,3,4])
print(list_1 + 1)
print(list_1 - 2)
print(list_1 * 3)
print(list_1 / 4)
print(list_1 ** 5) #power 5

#vectorised math functions
new = np.array([1.01, 2.5, 3.99])
print(np.sqrt(new))
print(np.round(new))
#floor = round down 
#ceil = round up 
print(np.pi) #returns pi = 3.14blahblah
radii = list_1
print(np.pi * radii ** 2) #area of circle for example 

#element wise arithmetic 
#list_1 = np.array([1,2,3,4])
list_2 = np.array([5,6,7,8])
print(list_1 + list_2)
print(list_1 - list_2)
print(list_1 * list_2)
print(list_1 / list_2)
print(list_1 ** list_2)

#comparison operators
scores = np.array([87, 67, 94, 10, 100, 80])
print(scores == 100)
print(scores >= 35)
scores[scores < 35] = 0
print(scores) 

#broadcasting, 
# either the dimensions of both the arrays are same or one of them has size 1 (then its streched to match the other)
array1 = np.array([[1,2,3,4],
                   [5,6,7,8]])
array2 = np.array([[1], [2], [3], [4]])
array3 = np.array([[1,2,3,4]])
print(array1.shape)
print(array2.shape)
print(array.shape)
# print(array1 * array2), not possible
print(array2 * array3)

#aggregate functions
no = np.array([[1, 2, 3, 4, 5],
               [6, 7, 8, 9, 10]])
print(np.sum(no))
print(np.mean(no))
print(np.std(no)) #standard deviation, var for variance
print(np.min(no)) #max for MAXIMUM
print(np.argmin(no)) #position of min value 

print(np.sum(no, axis = 0)) #0 is for column 
print(np.sum(no, axis = 1)) #1 is for rows 

#filtering

ages = np.array([[22, 48, 82, 81, 91],
                [32, 43, 12, 10, 58]])

grandpas = ages[ages > 60]
print(grandpas)
uncles = np.where(ages >= 18, ages, -1) #to retain the original shape
print(uncles)

#random numbers generation 

rng = np.random.default_rng()
#rng = np.random.default_rng(seed=1), repetitive reproductive output hehe


print(rng.integers(1,7)) #exclusive second number 
print(rng.integers(low = 1,high = 7, size = (3,2)))
print(np.random.uniform(low=-1, size = 3))

shuffling = np.array([1, 2, 3, 4, 5])
rng.shuffle(shuffling)
print(shuffling)

number = rng.choice(shuffling)
numbers = rng.choice(shuffling, size = (3,3))
print(number)
print(numbers)



