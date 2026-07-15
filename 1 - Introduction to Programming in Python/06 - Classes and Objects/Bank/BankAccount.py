class BankAccount:
    """Simple BankAccount class"""

    __nextId = 1
    __OVERDRAFT_LIMIT = -1000

    @classmethod
    def getOverdraftLimit(cls):
        return cls.__OVERDRAFT_LIMIT

    @staticmethod
    def getBanner():
        return "\nThis is the BankAccount Banner"

    def __init__(self, accountHolder="Anonymous"):
        self.accountHolder = accountHolder
        self.__balance = 0.0
        self.__id = BankAccount.__nextId
        BankAccount.__nextId += 1

    def ID(self):
        return self.__id

    def deposit(self, amount):
        self.__balance += amount
        return self.__balance

    def withdraw(self, amount):
        newBalance = self.__balance - amount
        if newBalance < BankAccount.__OVERDRAFT_LIMIT:
            print("Insufficient funds to withdraw %f" % amount)
        else:
            self.__balance = newBalance

        return self.__balance

    def currentBalance(self):
        return self.__balance

    def toString(self):
        return "{0}, {1}".format(self.accountHolder, self.__balance)