'''
methods available within the class we can use dir()
'''
'''
joins & splits
replace
join
split list exluding given substring each part will be reprasented in a list
rsplit
splitlines
'''

# s1='/'
# s2='python' ##add after every char of a string
# print(s1.join(s2))

# s='python'
# print(s.split('t',maxsplit=1))

# s='python is easy to learn'
# print(s.rsplit(' ',1))

# para='''Hi there!
# hello world
# the world is butiful
# and i am grateful to see it.'''
# print(para.splitlines())

'''
prefix and sufix
startswith
endswith
removeprefix
removesufix
'''
# s='python'
# print(s.startswith('P'))

# print(s.endswith('n'))'

# print(s.removeprefix('py'))
# print(s.removesuffix('on'))


'''partition
it is going to include the represnted subtring as an element in a tuple'''

# email='james@gmail.com'
# print(email.partition('@'))

# rpartition last occorence

'''
font and family
upper convert the text into upper case
lower convert the test into lower case
title captalizing the first charter from every word
captalize: it is going to convert the first charter as upper case
swapecase: it is going to convert the uppper case aphlabets as lower case and viseversa
'''
# s='pyTHon Is easY tO learN'
# print(s.upper())
# print(s.lower())
# print(s.title())
# print(s.capitalize())
# print(s.swapcase())
# print(s.casefold())

'''
enquiry method
'1233' 'kvnakdfjv' /!@#$%^&*
'''
# print('123'.isnumeric())
# print('abc'.isalpha())
# print('abc123'.isalnum())
# print('helloworld'.islower())

# isinstance('data',str)
print(isinstance(12,int))