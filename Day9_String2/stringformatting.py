'''
python supports c style formatting
f''

'''
productname='USB'
price=34.56
storage=1

print('i have purchased a',productname,'and it cost about',price,'it is having the storage space of',storage,'TB')


'''
%d - digits
%s=string
%f,%F,%g=float
'''
print('i have purchased a %s and it costs about %f it stores upto %d tb'%(productname,price,storage))
print('i have purchased a {} and it costs about {} it stores upto {} tb'.format(productname,price,storage))
print('i have purchased a {2} and it costs about {0} it stores upto {1} tb'.format(price,storage,productname))


'''
f''
'''
print(f'i have purchased a {productname} it costs around {price} and it stores upto {storage} tb')

