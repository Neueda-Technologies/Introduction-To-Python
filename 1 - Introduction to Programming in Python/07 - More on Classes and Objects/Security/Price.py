#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Jan 22 20:01:18 2019

@author: patmckillen
"""

class Price:
    """Simple Security class"""
    
    __price = 0.0
    
    def __init__(self, price=0.0):
        self.__price = price 
    
    
    def toString(self):
        return "[price={0]".format(self.__price) 
    
    def __str__(self) -> str:
        return 'Price[' + str(self.__price) + ']'
    
    def __add__(self, other):
        newValue = self.__price + other.__price
        return Price(newValue)

    def __sub__(self, other):
        newValue = self.__price - other.__price
        return Price(newValue)

    def __mul__(self, other):
        newValue = self.__price * other.__price
        return Price(newValue)

    def __truediv__(self, other):
        newValue = self.__price / other.__price
        return Price(newValue)

    def __floordiv__(self, other):
        newValue = self.__price // other.__price
        return Price(newValue)

    def __mod__(self, other):
        newValue = self.__price % other.__price
        return Price(newValue)
    
    def __pow__(self, other):
        newValue = self.__price ** other.__price
        return Price(newValue)
    
    def __lt__(self, other):
        return self.__price < other.__price

    def __le__(self, other):
        return self.__price <= other.__price

    def __eq__(self, other):
        return self.__price == other.__price    

    def __ne__(self, other):
        return self.__price != other.__price
    
    def __gt__(self, other):
        return self.__price > other.__price    

    def __ge__(self, other):
        return self.__price >= other.__price