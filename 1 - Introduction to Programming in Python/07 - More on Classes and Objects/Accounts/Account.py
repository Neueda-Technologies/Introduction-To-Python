#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Jan 22 19:39:54 2019

@author: patmckillen

A class to represent a bank account.
Offers deposit and withdraw methods,
keeps track of balance based on an
initial value supplied on construction

"""

class Account(object):
    """    
    A class to represent a bank account.
    Offers deposit and withdraw methods,
    keeps track of balance based on an
    initial value supplied on construction.
    """

    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount

    def get_balance(self):
        return self.balance
