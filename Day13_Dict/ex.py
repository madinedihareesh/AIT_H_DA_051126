'''
dict:
idct is a combination of key and value pairs where key can be any datatype and value can be any datatype
'''
# d={1:"One","two":2,"complex":12+9j,"boolen":True,"List":[1,2,3,4,5],"tuple":(1,2,3,4,5)}
# print(d)

# '''
# traversing
# '''
# for i in d:
#     print(i)


'''
ways to create a dict
'''
# d=dict([[1,"one"],[2,"two"],[3,"three"],[4,"four"]])
# print(d)

# t=dict([('one',1),('two',2),('three',3),('four',4)])
# print(t)


'''
zip
'''
# l=[1,2,3,4,5]
# l1=['one','two','three','four','five']

# z=dict(zip(l,l1))
# print(z)

# '''
# enumarate: ganarating numaric values
# '''
# res1=enumerate(l1,start=1)
# e=dict(res1)
# print(e)

# d={"one":1,"two":2,"three":3,"one":'I'} ## if you are entering the same value agian it is going to replace it
# print(d)

# '''
# how to read the values in a dict
# '''
# d={"name":"james","age":23,"job":"Junior Asst Enginner"}
# print(d["name"])

# '''
# adding a new value
# '''
# d['salary']=50000
# print(d)

print(dir(dict))
'''
'clear', 'copy', 'fromkeys', 'get', 'items', 
'keys', 'pop', 'popitem', 'setdefault', 
'update', 'values'
'''
d={"name":"james","age":24,"job":'Engg',"sal":50000}
# key=d.keys()
# print(key)
# values=d.values()
# print(values)
# items=d.items()
# print(items)

# for i in d:
#     print(f'{i} : {d[i]}')

# print(d.fromkeys(['name','age']))

# print(d.get('name'))
# d.update({'name':"sam"})
# print(d)

# d.pop('sal')
# print(d)
# d.popitem()
# print(d)

# d1=d.copy()
# print(d1)

# d1.clear()
# print(d1)

# del(d1)
# print(d1)
# d1={'loc':'Hyd'}
# d2=d+d1
# print(d2)

# l=[('one',1),('two',2),('three',3),('four',4)]
# d={x:y for x,y in l}
# print(d)


# l=[1,2,3,4,5]
# l1=['one','two','three','four','five']
# d={y:x for x,y in zip(l,l1)}

# print(d)

# d={x:y for x,y in enumerate(l1,start=101)}
# print(d)


# s={x for x in range(1,11)}
# print(s)

