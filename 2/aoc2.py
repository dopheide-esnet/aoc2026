#!/usr/bin/env python3

import re

testcase = False
if testcase:
    file = "test.txt"
else:
    file = "input.txt"

def TestWorks():
    return True

def CountIt(program):
    rainbow = {'r':0,'o':1,'y':2,'g':3,'b':4,'v':5}
    total = 0
    cur = 'r'

    path = list(program)
    while(len(path) > 0):
        new = path.pop(0)
#        print("cur new",cur,new,rainbow[cur],rainbow[new])

        c = rainbow[cur]
        n = rainbow[new]

        if(c < n):
            total += n - c
        elif(c == n):
            total += 6
        else:
            total += 6 - (c - n)

        cur=new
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
    total=CountIt(lines[0])

    color_counts = {'r':0,'o':0,'y':0,'g':0,'b':0,'v':0}
    program = list(lines[0])

    for c in program:
        color_counts[c] += 1

    new_program = ('r' * color_counts['r']) + ('v' * color_counts['v']) + ('b' * color_counts['b']) + ('g' * color_counts['g']) + ('y' * color_counts['y']) + ('o' * color_counts['o'])
    total2=CountIt(new_program)


    return (total, total2)

if(__name__ == '__main__'):    
    (total,total2) = run_with_file(file)

    print(f"Total 1: {total}\nTotal 2: {total2}")



    



