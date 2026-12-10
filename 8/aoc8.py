#!/usr/bin/env python3

import re

testcase = False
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

    # Part 2
#    print(my_string,len(my_string))

    step = 1
    end = 100000000000000 + start
#    end = start
    my_string = seed
    fake_string_len = len(seed)
    while(fake_string_len < (end + length)):
        # we're going to modify my_string in place so we aren't passing around copies
        if(len(my_string) < 2*14142137 + length):
#        if(len(my_string) < 19 + length):
#        if(len(my_string) < 19 + length):
            i = step-1
            s = my_string[i:i+step]
            s=s[::-1]
            my_string = my_string + s
        prev_string_len = fake_string_len
        fake_string_len = fake_string_len + step
        step += 1

    print("len",len(my_string))
    step = step - 1
    print("endstep",step)
    offset = end - prev_string_len
    print("offset",offset)
    print("prev_string_len",prev_string_len)
    blaa = my_string[step:step+step]
    blaa=blaa[::-1]
#    print("blaa",blaa)

    total2 = blaa[offset:offset+length]
#    total2 = my_string[159:159+8]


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



    



