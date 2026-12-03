#!/usr/bin/env python3

testcase = False
if testcase:
    file = "test3.txt"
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

    total=0
    total2=0

    map = []
    for line in lines:
        map.append(list(line))

    for y in range(len(map)-1):
        for x in range(len(map[0])-1):
            if(map[y][x] == '.'):
                continue

            ## Find normal squares
            # determine the max square size from this starting point
            max = len(map) - y
            if(len(map[0])-x < max):
                max = len(map[0])-x

            for d in range(1,max):
                if(map[y+d][x] == "#" and map[y][x+d] == "#" and map[y+d][x+d] == "#"):
                    total += 1

            ## For rotated squares, our first corner acts as a clockwise pivot point
            # The 'max' can now be diagonal, so it's more of a limit and we'll need
            # to check bounds.
            max = len(map) - y
            if(len(map[0])-x > max):  # note we're keeping the larger of the two now
                max = len(map[0])-x

            # TESTING
#            if(not(y==0 and x==2)):
#                continue
#            print("y,x",y,x)

            for d in range(1,max):
                # 'd' is our side length, we need y,x offsets for rotation
                for offset in range(1,d):  # the 1,1 drops off, which is fine, you can't rotate that square

                    # upper right:
                    ur_y = y+offset
                    ur_x = x+d-offset
                    # From there... bottom right
                    br_y = ur_y + d - offset
                    br_x = ur_x - offset
                    # From there... bottom left
                    bl_y = br_y - offset
                    bl_x = br_x - (d-offset)

                    # bounds checking
                    if(ur_x > len(map)-1 or br_y > len(map)-1 or bl_x < 0):
                        continue

                    # remember to swap to y,x on lookups
                    if(map[ur_y][ur_x] == '#' and
                       map[br_y][br_x] == '#' and
                       map[bl_y][bl_x] == '#'):
                        total2 += 1
                        #print((y,x,ur_y,ur_x,br_y,br_x,bl_y,bl_x))

    total2 += total # add back in the normal squares
    return (total, total2)

if(__name__ == '__main__'):    
    (total,total2) = run_with_file(file)

    print(f"Total 1: {total}\nTotal 2: {total2}")



    



