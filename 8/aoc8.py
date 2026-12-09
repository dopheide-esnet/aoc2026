#!/usr/bin/env python3

import re

testcase = True
if testcase:
    file = "test.txt"
else:
    file = "input.txt"

def TestWorks():
    return True

def DoStep(my_string,step):
    i = step - 1
    s = my_string[i:i+step]
    s=s[::-1]
    my_string = my_string + s

    return my_string

def run_with_file(input_file):
    try:
        stuff = open(input_file,"r")
    except FileNotFoundError:
        print("Gonna need an input file there, Bud.")
        exit(0)
    else:
        with stuff:
            lines = stuff.read().splitlines()

    total2=0

    m = re.match(r'Seed: (\w+)',lines[0])
    seed = m.group(1)
    m = re.match(r'.*start: (\d+)',lines[1])
    start = int(m.group(1))
    m = re.match(r'.*length: (\d+)',lines[2])
    length = int(m.group(1))

    my_string = seed
    i=1
    while(len(my_string) < (start + length)):
        my_string = DoStep(my_string,i)
        i+=1

    password = my_string[start-1:start-1+length]

    # Part 2... is this one where we have to find a repeating pattern?

    step = 1
    end = 100000000000000 + start
    my_string = seed
    fake_string_len = 1
    while(fake_string_len < end):
        # we're going to modify my_string in place so we aren't passing around copies
        if(len(my_string) < 14142137 + length):
            i = step-1
            s = my_string[i:i+step]
            s=s[::-1]
            my_string = my_string + s
        step += 1
        prev_string_len = fake_string_len
        fake_string_len = fake_string_len + step
    print("endstep",step)
    print("prev_string_len",prev_string_len)
    print("fake_string_len",fake_string_len)
    offset = (end-prev_string_len)
    print("offset",offset)

    total2 = my_string[offset:offset+length]


    # we'll reach the end after 14142137 steps (for a start of 60, our start is bigger )
    # can we realistically keep track of strings that large?
    #
    # at the 14142137th step, we'd only be reading starting at the 14142137-1 index
    # so we don't need to actually append to our string beyond that point.
    # 

    return (password, total2)

if(__name__ == '__main__'):    
    (total,total2) = run_with_file(file)

    print(f"Total 1: {total}\nTotal 2: {total2}")



    



