'''
String= A group of characters represented in a array
it is immutable in python
'''
# s='Hello world'
# print(type(s))

'''
class=class is a combination of attributes and methods
mehtod =method is a functions defined in a class
'''
# print(dir(s))

'''
capitalize', 'casefold', 'center', 'count', 'encode', 'endswith',
'expandtabs', 'find', 'format', 'format_map', 'index', 'isalnum',
'isalpha', 'isascii', 'isdecimal', 'isdigit', 'isidentifier', 'islower',
'isnumeric', 'isprintable', 'isspace', 'istitle', 'isupper', 'join',
'ljust', 'lower', 'lstrip', 'maketrans', 'partition', 'removeprefix',
'removesuffix', 'replace', 'rfind', 'rindex','rjust', 'rpartition',
'rsplit', 'rstrip', 'split', 'splitlines', 'startswith', 'strip',
'swapcase', 'title', 'translate', 'upper', 'zfill'
'''
# string traversing
# s='hello world'
# for i in s:
#     print(i)

# how to read characters from an exsting string
# since we already discussed that string contains indexes
# 'Hello world'

#  012345678910

# print(len('hello world'))

# sub script operator 
# 1. reading the charters in a string with help of Indexs
# 2. you can get a peice of string (slicing)
# range(start,stop,step)
# string[start:stop:step] [0:len(string):1]
# s='wow'
# print(s[0])
# print(s[1])
# print(s[2])
# print(s[len(s)-1])
# s1=s[::-1]
# print(s1)

# if s==s[::-1]:
#     print('string is a palndrome')
# else:
#     print('string is not a palndrome')    


'''
string commaprision

A 65
a 97

Lexography
12
A
AA
AB
APPLE
apple

'''
# s='APPLE' 
# s1='apple'
# print(s1>s)


# finding and indexing
# s='Python is easy to learn'
# res=s.find('o') ## find the first occorence by default 
# print(res)

# print(s.rfind('o')) ## finds the last occorence of the substring

# second occourance of a string 
# print(s.find('o',5)) ## hard coded value
# print(s.find('o',s.find('o')+1)) ##4+1

# print(s.find('b'))
# print(s.rfind('b'))

# print(s.index('o'))
# print(s.rindex('o'))

# print(s.index('b'))


# print(s.count('b'))

# formatting
# ljust
# print(s.ljust(25,'$'))
# # rjust
# print(s.rjust(25,'$'))
# # center
# print(s.center(25,'$'))

# # Zfill
# print(s.zfill(25))
# # lstrip ## white spaces
# print('   Hello world'.lstrip())
# # rstrip 
# print('Hello world   '.rstrip())
# # strip
# print('  hello world  '.strip())

