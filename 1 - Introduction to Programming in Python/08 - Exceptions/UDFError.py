#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Jan 23 20:36:47 2019

@author: patmckillen
"""

class UserError(Exception):

    def __init__(self, value):
            self.value = value

    def __str__(self):
            return repr(self.value)