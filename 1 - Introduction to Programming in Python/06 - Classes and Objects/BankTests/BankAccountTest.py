import unittest

from BankAccount import BankAccount

class BankAccountTest(unittest.TestCase):

    __nextId = 1
    __OVERDRAFT_LIMIT = -1000

    def test_DefaultBankAccountHasAnonymousHolderandZeroBalance(self):

        # GIVEN
        # -- a default BankAccount
        acc = BankAccount()

        # WHEN
        # - Nothing happens

        # THEN
        self.assertEqual(acc.accountHolder, 'Anonymous')
        self.assertEqual(acc.currentBalance(), 0)

    def test_NonDefaultBankAccountHasNamedHolderandZeroBalance(self):

        # GIVEN
        # -- a named BankAccount
        mary = 'Mary'
        acc = BankAccount(accountHolder=mary)

        # WHEN
        # - Nothing happens

        # THEN
        self.assertEqual(acc.accountHolder, mary)
        self.assertEqual(acc.currentBalance(), 0)

    def test_CanDepositCash(self):

        # GIVEN
        # - an empty Bank Account
        acc = BankAccount()

        # WHEN
        # - I deposit some cash into it
        deposit = 100
        acc.deposit(amount=deposit)

        # THEN
        # - the balance is equal to the amount deposited
        self.assertEqual(acc.currentBalance(), deposit)

    def test_CanWithDrawCash(self):

        # GIVEN
        # - an empty Bank Account
        acc = BankAccount()

        # WHEN
        # - I deposit some cash into it and then withdraw some
        deposit = 100
        acc.deposit(amount=deposit)

        # - I withdraw some cash from it
        withdraw = 25
        acc.withdraw(amount=withdraw)

        # THEN
        # - the balance is equal to the amount deposited less the amount withdrawn
        self.assertEqual(acc.currentBalance(), deposit - withdraw)

    def test_toString(self):

        # GIVEN
        # - a named BankAccount
        mary = 'Mary'
        acc = BankAccount(accountHolder=mary)

        # WHEN
        # - I deposit 125 into it
        deposit = 125
        acc.deposit(amount=deposit)

        # THEN
        # - the toString() returns
        details = 'Mary, 125.0'
        print(acc.toString())
        self.assertEqual(acc.toString(), details)

    def test_CannotOverDraw(self):

        # Given
        # - a named BankAccount
        mary = 'Mary'
        acc = BankAccount(accountHolder=mary)

        # WHEN
        # - I deposit 125 into it
        # - Try to withdraw more than I am allowed
        deposit = 125
        acc.deposit(amount=deposit)
        oldBal = acc.currentBalance()
        overdraftLimit = BankAccount.getOverdraftLimit()
        withdraw = abs(overdraftLimit) + deposit + 1
        acc.withdraw(amount=withdraw)


        # THEN
        # - The balance is unchanged
        newBal = acc.currentBalance()
        self.assertEqual(oldBal, newBal)

    def test_Banner(self):

        # GIVEN
        # - A Bank Account Class

        # WHEN
        # - Nothing

        # THEN
        # - I can get a Banner
        banner = BankAccount.getBanner()
        self.assertEqual(banner, "\nThis is the BankAccount Banner")




if __name__ == '__main__':
    unittest.main()
