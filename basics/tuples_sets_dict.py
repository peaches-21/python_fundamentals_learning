# Tuple is immutable
tup = [1,2,3,4]
type(tup) # class 'list'
tup = 1,2,3,4 
type(tup) # class 'tuple'
tup = (1,2,3,4)
type(tup) # class 'tuple'
min(tup) # 1
max(tup) # 4
tup[2] # 3
tup[2] = 6 # TypeError: 'tuple object does not support item assignment'
len(tup) # 4
tupA = (2,'navin',7.9) # (2,'navin',7.9)
num, name, float = tupA
num # 2
name # 'navin'
float # 7.9
num, name, float, n1 = tupA
# ValueError: not enough values to unpack(expected 4, got 3)
#vyou can have tuple inside list and list inside tuple
tup = (3,'hello',[6,7,8,9])
tup[2][1] = 5
tup(3,'hello',[6,5,8,9])
3 in tup # return true
tup(2) # type(tup) class int
tup(2,) # type(tup) class tuple

# Set : collection of value, collection of unique element, collection of unordered unique elements
set1 = {23,56,78,21,56} # {56,21,78,23}
23 in set1 # true
len(set1) # 4
type(set1) # class 'set'
set2 = set() # declare as empty set
set2 = set('abcdef') #  {'f','b','c','e','d','a'}
set3 = set('aeiou') # {'e','i','a','u','o'}
set2-set3 # {'b','f','c','d'}
set2|set3 # {'f','b','a','c','e','i','u','o','d'}
set2&set3 # {'a','e'}
set2^set3 # {'i','f','b','c','o','u','d'}

# Dictionary key:value
data = {0:34,1:35,2:67,3:8}
data[2] # 67
data = {'A':34,'B':23,'C':10,'D':37,'E':12}
data[1] # keyError: 1
data['D'] # 37
data.get('D') # 37 get is function
data.get('A','not found') # 34
data.get('Y','not found') # 'not found'
data = {'A':34,'B':23,'C':10,'D':37,'E':12,'C':34} # {'A':34,'B':23,'C':34,'D':37,'E':12} key will unique value update
data.pop('E') # 12 {'A':34,'B':23,'C':10,'D':37,'C':34}
del data['E'] # {'A':34,'B':23,'C':10,'D':37,'C':34}
keys = {'A','B','C','D'}
values = [1,2,3,4]
dict1=dict(zip(keys,values)) # {'B':1,'C':2,'A':3,'D':4}