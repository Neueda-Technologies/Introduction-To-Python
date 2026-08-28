#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Jan 21 14:09:39 2019

@author: patmckillen
"""
'''
class Security :
    def foo(self, x):
        print("TODO: implement foo() code")
        
    def bar(self, x):
        print("TODO: implement  bar() code")
'''
        
'''       
class Security :
    def __init__(self, id="1234567898", ticker="XXX"):
        self.id = id
        self.ticker = ticker
        
'''           

'''
class Security :
    def __init__(self, id="1234567898", ticker="XXX"):
        self.__id = id
        self.ticker = ticker  
'''

'''
class Security:
    """Simple Security class"""
    def __init__(self, id="1234567898", ticker="XXX"):
        self.__id = id
        self.ticker = ticker  
    
    
    def toString(self):
        return "[id={0}, ticker={1}]".format(self.__id, self.ticker)
        
'''

'''
class Security:
    """Simple Security class"""
    
    __nextId = 1
    
    def __init__(self, ticker="XXX"):
        self.__id = Security.__nextId
        Security.__nextId += 1
        self.ticker = ticker  
    
    
    def toString(self):
        return "[id={0}, ticker={1}]".format(self.__id, self.ticker)
    
    def getNextID():
        return Security.__nextId 
'''

class Security:
    """Simple Security class"""
    
    __nextId = 1
    
    def __init__(self, ticker="XXX"):
        self.__id = Security.__nextId
        Security.__nextId += 1
        self.ticker = ticker  
    
    
    def toString(self):
        return "[id={0}, ticker={1}]".format(self.__id, self.ticker)
    
    @classmethod
    def getNextID(cls):
        return Security.__nextId 
    
    @staticmethod
    def getLogo():
        return "\nThis is the Security Logo"