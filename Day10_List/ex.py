'''
List:
list is a mutable ordered collection of hetrogenious elements,accpects duplicates
'''
# l=[1,2,3,4,5,6] ## same type
# l1=[1,'one',12+9j,12.54,True] ## Hetro 
# l3=[1,'one',1,'one']
# print(l3)
# print(id(l3))
# l3[0]=11 ## mutable
# print(l3)
# print(id(l3)) ## sequencial order
# print(l3[0])
# print(l3[1])
# print(l3[2])
# print(l3[3])

'''
+,*
'''
# l1=[1,2,3] ## l1*3=[1*3,2*3,3*3]
# print(l1*3) 
# l2=[4,5,6]
# print(l1+l2)

'''
[] slicing
curd(create,update,read,delete) exisiting
'''
# l=[1,2,3,4,5]
# # replacing
# # l[0:3]=[11]
# # print(l)

# # insert staring and ending indexs must be same
# l[0:0]=[10]
# print(l)
# l[3:3]=[11]
# print(l)
# # at the ending of the list
# l[100:100]=[15]
# print(l)

# del(l[0])
# print(l)

# in how amny ways we can create a list
# l=[1,2,3,4,5] ## literal way of writing
# l1=list((1,2,3,4)) ## list method
# print(type(l1))
# l2=[1]
# print(l2)
# l3=[]
# print(type(l3))
# print(l3)

# list travaersing
# l=[1,2,3,4,5]
# for item in l:
#     print(item)


# methods available in list
# print(dir(list))
'''
 'append', 'clear', 'copy', 'count', 'extend', 'index', 'insert',
 'pop', 'remove', 'reverse', 'sort'
'''
# mehtods used for instering the values
'''
append
extend
insert
# '''
# l=[1,2,3,4,5]
# # l.append(6) ## add the element at the ending of the list
# # print(l)

# # extends
# l.extend([6,7,8,9]) ## a group of elements at the ending of the list
# print(l)

# # insert
# l.insert(0,11)
# print(l)

# l=[1,2,3,4,5,6,7,1]
# print(l.count(1)) ## prints count of the elements in a list

# l=[1,2,3,4,5]
# print(l.index(1))

# l1=[90,10,30,70,60,50,40,20,80]
# l1.sort(reverse=True)
# print(l1)

# l=[1,2,3,4,5]
# l.reverse()
# print(l)
# lr=l[::-1]
# print(lr)

'''
clear pop remove
'''
# l=[1,2,3,4,5]
# l.pop() ## remove the last element
# print(l)

# l.remove(3)
# print(l)

# remove all the elements from the list

# l.clear() ## remove the elements but not the structure
# print(l)

# del(l)

# print(l)

# nested conditional statements,nested loops , nested list

l=[[1,2,3],[4,5,6],[7,8,9]] ## one outer list and 3 inner lists
# print(l[1][0]) ## indexing the nested list chaining index

# for item in l:
#     for j in item:
#         print(j,end=' ')
#     print()  
l2=[[9,8,7],[6,5,4],[3,2,1]]
# addition of matrix
# 
# 
# addition of two 3*3 matrixs
# how to find the lowest element in a list
# how to find the highest element in alist
# how to sort the elements in a list
# with out using exiting methods


# Aggregation
# l=[1,2,3,4,5,6]
# # summerizing making it into a single value
# print(sum(l))
# print(min(l))
# print(max(l))


l=[1,2,3,4,5]
l1=l ## deep copy
l2=l.copy() ## shallow copy
print(id(l))
print(id(l1))

l1.append(10)
print(l1)
print(l)

print(l2)


