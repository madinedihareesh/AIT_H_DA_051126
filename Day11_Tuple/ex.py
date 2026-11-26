'''
Tuple:
A combination ordered collection of immutable hetroginous elemnts,accpects duplicates
'''
# t=(1,2,3,4,5)
# t1=(1,'one',12+9j,True)
# print(type(t))
# print(type(t1))
# print(t[0])
# t2=(1,1,'one','one')
# print(type(t2))
# t2[0]=10 ## tuple is immutable
# print(t2)


# t=(1,2,3,4,5) ## Literal Way
# t1=tuple([1,2,3,4,5,6])
# t2=tuple('python') ## combination of chars represented in an arrya
# print(t1)
# print(t2)
# t3=()
# print(type(t3))
# t4=('string',) 
# print(type(t4))
# t=10,20,30,40,50 ## packing leads to create tuple
# print(type(t))
# print(t)
# unpacking
t5=1,2,3,4,5
# a,b,c,d,e=t5 ## a=1,b=2,c=3,d=4,e=5
# print(a,b,c,d,e)
# a,*b,c=t5 #a=1,b=2,c=(3,4,5)
# print(a,b,c)


'''
operators:
+,*
'''
# t=(1,2,3)
# t1=(4,5,6)
# print(t+t1)
# print(t1*3)

'''
tuple Traversing
'''
# t=(1,2,3,4,5,6)
# for i in t:
#     print(i)



# print(dir(tuple))

# t=(1,2,3,4,5,1,6,7,2,1)
# print(t.count(1))
# print(t.count(2))

# print(t.index(1,))


# comprahenssions


# l=[]
# for i in range(1,11):
#     l.append(i)

# print(l)

# [condition for item in range]

# l=[x for x in range(1,11)]
# print(l)

# l1=[x**2 for x in range(1,11)]
# print(l1)

# l3=[x for x in (10,20,30,40,50)]
# print(l3)

# l4=[x for x in 'hello world']
# print(l4)

# l5=[x for x in range(1,11) if x%2==0]
# print(l5)


# tuple comprahension is not available but we achive it
# by converting genarator using explict convestion

# by using the upking genarators

# t=tuple(x for x in range(1,11)) ## forcing it to convert
# print(type(t))
# print(t)

# t1=(*(x for x in range(1,11)),) ##
# print(t1)


# t=((1,2,3),(4,5,6),(7,8,9))
# for i in t:
#     for j in i:
#         print(j)


# l=[(1,2,3),(4,5,6),(7,8,9)]
# t=([1,2,3],[4,5,6],[7,8,9])

# print(l[0])
# print(t[0])


# two list add the elements into a new nested list format

t=[[1,2,3],[4,5,6],[7,8,9]] #t[0]=[1,2,3] t[0][0]=1
t1=[[9,8,7],[6,5,4],[3,2,1]] ## t1[0][0]=9  
t2=[] ## [[10,10,10]]
for i in range(0,3):
    l=[] ## empty list
    for j in range(0,3):
        s=t[i][j]+t1[i][j] ## 10 10 10
        l.append(s) ## [10] [10,10] [10,10,10]
    t2.append(l)

print(t2)        
