from Accounts.Account import Account

a1 = Account(10)
a2 = Account(100)
a1.deposit(100)
a1.withdraw(40)
a2.deposit(400)

print('Balance is ', a1.get_balance())
print('Balance is ', a2.get_balance())

#print(Account.__doc__)

#print(Account.__doc__)
#print(Account.__module__)
#print(Account.__name__)
#print(Account.__bases__)
#print(Account.__dict__)


print(a1)
