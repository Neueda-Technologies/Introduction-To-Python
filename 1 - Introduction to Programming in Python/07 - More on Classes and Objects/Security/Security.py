#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Jan 22 19:54:16 2019

@author: patmckillen
"""

class Security:
    """Simple Security class"""
    
    __nextId = 1
    
    def __init__(self, ticker="XXX"):
        self.__id = Security.__nextId
        Security.__nextId += 1
        self.ticker = ticker  
        
    def __del__(self):
        print("Destructing object")
    
    
    def toString(self):
        return "[id={0}, ticker={1}]".format(self.__id, self.ticker)
    
    @classmethod
    def getNextID(cls):
        return Security.__nextId 
    
    @staticmethod
    def getLogo():
        return "\nThis is the Security Logo"
    
    def __str__(self) -> str:
        return 'Security[' + str(self.__id) + ',' + self.ticker + ']'

    def __repr__(self) -> str:
        return "{0} instance, id: {1},  ticker: {2}".format( \
                self.__class__.__name__,\
                self.__id, self.ticker)
