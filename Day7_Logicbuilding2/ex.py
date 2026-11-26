# i=6
# while i>0:
#     j=6
#     while j>0:
#         if i>=j:
#             print('*',end=' ')
#         j-=1
#     print()
#     i-=1 


'''
* * * * *
* * * *
* * *
* *
*
'''  

'''
Ascii
'''

'''
1
1 2
1 2 3
1 2 3 4
1 2 3 4 5


1
2 3
4 5 6
7 8 9 10
11 12 13 14 15
'''
# i=1
# while i<6:
#     j=1
#     while j<6:
#         if i>=j:
#             print(j,end=' ')
#         j+=1
#     print()
#     i+=1        

# i=1
# count=1
# while i<6:
#     j=1
#     while j<6:
#         if i>=j:
#             print(count,end=' ')
#             count+=1
#         j+=1
#     print()
#     i+=1        


# chr()
# ord()

# print(chr(65))
# print(ord('A'))

# i=1
# count=65
# while i<6:
#     j=1
#     while i>=j:
#         print(count,end=' ')
#         count+=1
#         j+=1
#     print()
#     i+=1   

# i=1
# count=65
# while i<6:
#     j=1
#     while i>=j:
#         print(chr(count),end=' ')
#         count+=1
#         j+=1
#     print()
#     i+=1      


# string concatination
# string repetation

# v1='a'
# v2='b'
# print(v1+v2)

# v1='a'
# print(v1*3)

# for i in range(1,6,1):
#     print('* '*i)

# for i in range(5,0,-1):
#     print('* '*i)

'''
        *
      *   *
    *   *  *
  * *  *  *
   * * * * *            

'''

# for i in range(1,6):
#     print(' '*(5-i)+'* '*i)

# year=int(input('Enter the year: '))
# if year%100==0:
#     if year%400==0:
#         print(year,'is a leap year')
#     else:
#         print(year,'is not a leap year')
# elif year%4==0:
#     print(year,'is a leap year')
# else:
#     print(year,'is not a leap year')                   


for i in range(1,11): 
    if i==3:
        continue
    else:
        print(i)