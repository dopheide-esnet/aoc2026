#!/usr/bin/env python3

import re
import copy

testcase = False
if testcase:
    file = "test3.txt"
else:
    file = "input.txt"

def TestWorks():
    return True

def Compare(a,b):
    # compare two lists
    # if the values are equal or '?' we're good

    for i in range(len(b)):  # remember, the pattern 'a' could be longer than b

        # okay, not that easy.  If 'a' has a ? and 'b' has a color
        # we need to set 'a' to that color for the rest of the matching
        # so instead of True/False here we need to return an updated pattern
        if(not(a[i] == '?' or b[i] == '?' or a[i]==b[i])):
            return False

        if(a[i] == '?' and b[i] != '?'):
            a[i] = b[i]

    return a # updated pattern
    

def RePrint(line):
    total=0

    barcode = list(line)

    for l in range(1,len(barcode)+1):
        pattern = barcode[:l]
        bc = copy.copy(barcode) # make a copy
        match = True
#        print("Trying length",l)
        while(len(bc) > 0):
            subcode = bc[:len(pattern)]
            del bc[:len(pattern)]
#            print("Compare",pattern,subcode)
            pattern = Compare(pattern,subcode)
            if(pattern == False):
                match = False
                break
        if(match==True):
            return len(pattern)

    return total


def run_with_file(input_file):
    try:
        stuff = open(input_file,"r")
    except FileNotFoundError:
        print("Gonna need an input file there, Bud.")
        exit(0)
    else:
        with stuff:
            lines = stuff.read().splitlines()
    total=0
    total2=0

    for line in lines:
        total += RePrint(line)

    long_barcode = "".join(lines)
    total2 = RePrint(long_barcode)

    return (total, total2)

if(__name__ == '__main__'):    
    (total,total2) = run_with_file(file)

    print(f"Total 1: {total}\nTotal 2: {total2}")



    



