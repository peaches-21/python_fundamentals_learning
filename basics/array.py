from array import *
arr = array('i', [10, 12, 34, 24, 65]) # i is for signed integer
for item in arr:
    print(item)

ls = arr.tolist() # convert array to list
for i in range(len(ls)):
    print(ls[i])

arr2 = arr

arr[2] = 45 # modify value at index 2

print (arr)
print(arr2)  # arr2 reflects the change made to arr
#arr 2 will also reflect the change because both arr and arr2 point to the same array in memory

arr3 = array(arr.typecode, arr.tolist()) # create a new array arr3 from the list representation of arr
arr[0] = 99 # modify value at index 0 of arr
print(arr)  # arr reflects the change
print(arr3)  # arr3 does not reflect the change because it is a separate copy
# arr3 is a separate copy of arr created from its list representation

arr4 = array(arr.typecode, (n for n in arr)) # create a new array arr4 using a generator expression
arr[1] = 88 # modify value at index 1 of arr
print(arr)  # arr reflects the change
print(arr4)  # arr4 does not reflect the change because it is a separate copy
# arr4 is a separate copy of arr created using a generator expression