'''
set:
set is an unordered collection of hteroginious elements. which can not allow duplicates
'''
# s={1,11,111,12,15} ## unordered
# s1={1,'hello',12+9j,False,12.95}
# print(type(s))
# print(type(s1))
# for i in s:
#     print(i)


# s={1,11,111,12,15}
# print(s)

'''
DSA : Data Structures and algorithums

linked list:
array list,tuple
stack
heap set
'''

'''
way to create a set
'''

# s={1,2,3,4,5}
# s1=set([1,2,3,4,5,6])
# print(type(s1))
# s2={1}
# print(type(s2))
# s3=set('python')
# print(s3)
# s4=set()
# print(type(s4))

# s={1,2,3}
# s1={4,5,6}
# '''
# +,* we can not perform any oparetions on the sets
# '''
# print(s*3)


# print(dir(set))


'''
'add', 'clear', 'copy', 'difference', 'difference_update', 
'discard', 'intersection', 'intersection_update', 'isdisjoint', 
'issubset', 'issuperset', 'pop', 'remove', 'symmetric_difference', 
'symmetric_difference_update', 'union', 'update
'''

# A={1,2,3,4,5,6,7,8,9,10}
# b={1,2,3,4,5}
# c={6,7,8,9,10}

# print(b.issubset(A))
# print(A.issuperset(b)) ## a=10 a+=10 a=a+10 update




a={1,2,3,4,5}
b={4,5,6,7,8}
# unions(union,union with operator, union update with operator)
# c=a.union(b)
# print(c)
# d=a|b ## bar symbol can also perform the union oparation
# print(d)

# a|=b
# print(a)

# d=a&b
# print(d)
# c=a.intersection(b)
# print(c)
# a.intersection_update(b)
# print(a)
# a&=b
# print(a)

# diffrence
# c=a.difference(b)
# print(c)
# d=a-b
# print(d)
# # a.difference_update(b)
# # print(a)
# a-=b
# print(a)

# sematicdiffrence
# c=a.symmetric_difference(b)
# print(c)
# d=a^b
# print(d)
# # a.symmetric_difference_update(b)
# # print(a)
# a^=b
# print(a)

'''
add
copy
update
pop
remove
'''
# a={1,2,3,4,5}
# a.add(6)
# print(a)
# a.update([7,8,9])
# print(a)
# a.remove(9)
# print(a)
# a.pop()
# print(a)