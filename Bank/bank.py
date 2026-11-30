'''
withdraw
diposite
check bal

loop control statements
pass
continue
break  
for i in range(1,11): 
if i>=3:
    break
else:
 print(i)    
'''

name = input('Enter your name: ')
username = input('Enter your username: ')
password = input('Enter your password: ')
cpassword = input('Confirm your password: ')

if password == cpassword:
       print('Account created successfully.')
       bal = int(input('Enter your deposit amount: '))
       print('Initial amount deposited successfully.')
       print('PLEASE LOGIN')
       uname = input('Enter the username for login: ')
       pword = input('Enter your password for login: ')

       if username == uname and password == pword:
              while True:
                     print('''****Welcome to Python Bank****
Please choose your service
1. Withdrawal
2. Deposit
3. Check balance
4. Exit''')
                     choose = input('Select your service: ')

                     match choose:
                            case '1':
                                   amount = int(input('Enter your withdrawal amount: '))
                                   if bal >= amount:
                                          bal -= amount
                                          print('Your withdrawal was successful.')
                                   else:
                                          print('Insufficient funds.')
                            case '2':
                                   amount = int(input('Enter your deposit amount: '))
                                   if amount>0:
                                            bal += amount
                                            print('Your deposit was successful.')
                                   else:
                                            print('Invalid deposit amount.') 
                            case '3':
                                   print('Your current balance is:', bal)
                            case '4':
                                   print('Thank you for banking with us.')
                                   break
                            case _:
                                      print('Invalid option. Please try again.')
       else:
               print('Invalid username or password. Please try again.')                              
                                                          
                   