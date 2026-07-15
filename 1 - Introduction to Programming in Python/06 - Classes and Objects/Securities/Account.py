#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Jan 21 20:25:21 2019

@author: patmckillen
"""

class Account(object):
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount

    def get_balance(self):
        return self.balance


a1 = Account(0)
a2 = Account(300)
a1.deposit(100)
a1.withdraw(40)
a2.deposit(400)
print('Balance is ', a1.get_balance())
print('Balance is ', a2.get_balance())


a3 = Account(0)
a4 = a3
a4.deposit(100)
print('a3 balance is ', a3.get_balance())
print('a4 balance is ', a4.get_balance())



a1 = Account(300)
a2 = Account(300)
a3 = Account(300)
print('a1 id is ', id(a1))
print('a2 id is ', id(a2))
print('a3 id is ', id(a3))


