#!/usr/bin/env python3

import re

testcase = True
if testcase:
    file = "test.txt"
else:
    file = "input.txt"

def TestWorks():
    return True

def BuildGrid(lines):
    grid = []
    for line in lines:
        grid.append(list(line))
    return grid

def PrintGrid(grid):
    for y in range(len(grid)):
        print(''.join(grid[y]))

def FindTraces(grid):
    changed = False
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if(grid[y][x] != '.'):
                continue
            count=0
            dots=0
            up = False
            down = False
            left = False
            right = False
            dup = False
            ddown = False
            dleft = False
            dright = False
            if(y>0 and grid[y-1][x] in ['.','|','7','F']):
                # check up
                if(grid[y-1][x] == '.'):
                    dots+=1
                    dup = True
                else:
                    count+=1
                    up = True
            if(y<len(grid[0])-1 and grid[y+1][x] in ['.','|','L','J']):
                # check down
                if(grid[y+1][x] == '.'):
                    dots+=1
                    ddown = True
                else:
                    count+=1
                    down = True
            if(x>0 and grid[y][x-1] in ['.','-','F','L']):
                # check left
                if(grid[y][x-1] == '.'):
                    dots+=1
                    dleft = True
                else:
                    count+=1
                    left = True
            if(x<len(grid)-1 and grid[y][x+1] in ['.','-','7','J']):
                # check right
                if(grid[y][x+1] == '.'):
                    dots+=1
                    dright = True
                else:
                    count+=1
                    right = True
            if(count == 2):
                # we can make this connection
                changed = True
                if(up and down):
                    grid[y][x] = '|'
                elif(left and right):
                    grid[y][x] = '-'
                elif(up and left):
                    grid[y][x] = 'J'
                elif(up and right):
                    grid[y][x] = 'L'
                elif(down and left):
                    grid[y][x] = '7'
                elif(down and right):
                    grid[y][x] = 'F'
            elif(dots == 2 and count == 0):
                if(dup and ddown):
                    grid[y][x] = '|'
                elif(dleft and dright):
                    grid[y][x] = '-'
                elif(dup and dleft):
                    grid[y][x] = 'J'
                elif(dup and dright):
                    grid[y][x] = 'L'
                elif(ddown and dleft):
                    grid[y][x] = '7'
                elif(ddown and dright):
                    grid[y][x] = 'F'
            elif(dots == 1 and count == 1):
                if((up or dup) and (down or ddown)):
                    grid[y][x] = '|'
                elif((left or dleft) and (right or dright)):
                    grid[y][x] = '-'
                elif((up or dup) and (left or dleft)):
                    grid[y][x] = 'J'
                elif((up or dup) and (right or dright)):
                    grid[y][x] = 'L'
                elif((down or ddown) and (left or dleft)):
                    grid[y][x] = '7'
                elif((down or ddown) and (right or dright)):
                    grid[y][x] = 'F'                               

    return changed

def CountGrid(grid):
    total = 0
    costs = {'|':2, '-':3, 'F':5, '7':7, 'L':11, 'J':13}
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if(grid[y][x] in ['.','#']):
                continue
            position_factor = 1 + x*1000 + y
            total += costs[grid[y][x]] * position_factor
    return total

def DeepTraces(grid):
    changed = False
    # each row needs an equal number of up's and down's
    # each column needs an equal number of left's and right's
    # so let's get those totals and see if we have any obvious gains
    # still not sure this is the right idea.

    for y in range(len(grid)):
        up = 0
        down = 0
        openings = 0
        for x in range(len(grid[0])):
            if(grid[y][x] in ['J','L']):
                up+=1
            elif(grid[y][x] in ['F','7']):
                down+=1
            elif(grid[y][x] == '.'):
                openings += 1
        print("row",y,up,down,openings)

    return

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

    grid = BuildGrid(lines)
    
    res = FindTraces(grid)
    while(res):
        res = FindTraces(grid)

    PrintGrid(grid)

    DeepTraces(grid)

    total = CountGrid(grid)

    return (total, total2)

if(__name__ == '__main__'):    
    (total,total2) = run_with_file(file)

    print(f"Total 1: {total}\nTotal 2: {total2}")



    



