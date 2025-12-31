# String immutable not change
print('hello')
print("hello's world") # both will work or use \' this will cancel special effect of '
'hello ' * 10 # this will print hello 10 times
print('c:\users\priyanka') # will give error
print('c:\\users\\priyanka')
'hello' 'hello' # hellohello
name = 'priyanka'
name + ' shewale' # +concatenate 'priyanka shewale'
HELLOTEST     
#012345678 
#H E L L O T E S T
#-9-8-7-6-5-4-3-2-1
#String Indexing: Access individual characters using both positive and negative indices, retrieving characters from the beginning or end of a string
text[0] #H
text[4] #O
text[5] #IndexError: string index out of range
text[-1] #O
text[-5] #H
#String Slicing: Extract substrings using ⁠ [start:end] ⁠ syntax, and understand why Python includes the start index but excludes the end
text[3:9] #include 3 exclude 9 LOTEST
text[0:4] #include 0 exclude 4 HELL
text[5:10] # no error it is like don't care what is last
text[4:] #OTEST
text[:5] #HELLO
#String Immutability: Why strings can’t be changed in place, and how to create new strings by combining existing ones.
text[0:3] = 'TEL' # TypeError : str object does not support item assignment
#Essential Functions: Use ⁠ len() ⁠ to count characters, and create clean, readable multiline strings with triple quotes (""") or parentheses.
len(text) #9 len is function
text = 'Hello world,\n My name is Peaches' # \n for new line
text = """
Hello world
My name is Peaches
"""
#'\nHello world,\nMy name is Peaches'
print(text)
#Hello world
#My name is Peaches
