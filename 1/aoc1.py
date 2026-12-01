#!/usr/bin/env python3

import re

testcase = False
if testcase:
    file = "test.txt"
else:
    file = "input.txt"


        
def TestWorks():
    return True

def run_with_file(input_file):
    try:
        stuff = open(input_file,"r")
    except FileNotFoundError:
        print("Gonna need an input file there, Bud.")
        exit(0)
    else:
        with stuff:
            lines = stuff.read().splitlines()

    stuff = {}
    keys = []
    for line in lines:
        num = int(line)
        if(num in stuff):
            stuff[num]+=1
        else:
            stuff[num] = 1
            keys.append(num)

    keys_sorted = sorted(keys, key=lambda num: stuff[num], reverse=True)
    total = keys_sorted[0] * keys_sorted[1] * keys_sorted[2]

    total2 = keys_sorted[-1] * keys_sorted[-2] * keys_sorted[-3]

    return (total, total2)

if(__name__ == '__main__'):    
    (total,total2) = run_with_file(file)

    print(f"Total 1: {total}\nTotal 2: {total2}")



    



