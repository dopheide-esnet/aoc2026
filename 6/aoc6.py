#!/usr/bin/env python3

import copy
import math

testcase = False
if testcase:
    file = "test.txt"
else:
    file = "input.txt"

class Light:
    def __init__(self,id):
        self.id = id
        self.conns = []
        self.x = None
        self.y = None
        self.dir = None # heading
        self.level = None # level
    def Print(self):
        print("id,conns:",self.id,self.conns,self.x,self.y)

def TestWorks():
    return True

def AddConnections(lights,a,b):
    if(a not in lights):
        lights[a] = Light(a)
    if(b not in lights):
        lights[b] = Light(b)

    if(b not in lights[a].conns):
        lights[a].conns.append(b)
    if(a not in lights[b].conns):
        lights[b].conns.append(a)

def DoLevel(lights,this_level):

    next_level = []
    # Find commonalities
    for i in this_level:
        for j in this_level:
            if(i == j):
                continue
            common = list(set(lights[i].conns) & set(lights[j].conns))
            if(len(common) != 0):
                common = common[0]
                # print("i,j common",i,j,common)

                next_level.append(common)
                if(lights[i].x < lights[j].x):
                    lights[common].x = lights[i].x+1
                    lights[common].y = lights[j].y+1
                else:
                    lights[common].x = lights[j].x+1
                    lights[common].y = lights[i].y+1
                lights[i].conns.remove(common)
                lights[j].conns.remove(common)
                lights[common].conns.remove(i)
                lights[common].conns.remove(j)                 

    # If we're at the final corner we're done, otherwise
    # see if this_level's x=0 and y=0 still have a connection left.

    # Find the x=0 and y=0
    for l in this_level:
        if(lights[l].x == 0):
            if(len(lights[l].conns) > 1):
                print("whoops")
                exit()
            elif(len(lights[l].conns)==1):
                n = lights[l].conns[0]
                next_level.append(n)
                lights[n].x = 0
                lights[n].y = lights[l].y + 1
                lights[n].conns.remove(l)
                lights[l].conns.remove(n)
        elif(lights[l].y == 0):
            if(len(lights[l].conns) > 1):
                print("whoops")
                exit()
            elif(len(lights[l].conns)==1):
                n = lights[l].conns[0]
                next_level.append(n)
                lights[n].y = 0
                lights[n].x = lights[l].x + 1
                lights[n].conns.remove(l)
                lights[l].conns.remove(n)            

    return next_level

def FindPoints(lights,a,b,c):
    # radius of circles A and B
    ra = math.sqrt((lights[c].x-lights[a].x)**2 + (lights[c].y-lights[a].y)**2)
    rb = math.sqrt((lights[c].x-lights[b].x)**2 + (lights[c].y-lights[b].y)**2)
    # distance between A and B centers
    d = math.sqrt((lights[a].x-lights[b].x)**2 + (lights[a].y-lights[b].y)**2)

#    print("ra, rb, d",ra,rb,d)
    aa = (ra**2 - rb**2 + d**2) / (2*d)
    h = math.sqrt(ra**2 - aa**2)

    x0 = lights[a].tx + aa * ((lights[b].tx - lights[a].tx) / d)
    y0 = lights[a].ty + aa * ((lights[b].ty - lights[a].ty) / d)

    cx1 = x0 - h * ((lights[b].ty - lights[a].ty) / d)
    cy1 = y0 + h * ((lights[b].tx - lights[a].tx) / d)
    cx2 = x0 + h * ((lights[b].ty - lights[a].ty) / d)
    cy2 = y0 - h * ((lights[b].tx - lights[a].tx) / d)

    # round to nearest integer
    return [(int(cx1),int(cy1)),(int(cx2),int(cy2))]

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

    lights = {}
    for line in lines:
        (a,b) = line.split('-')
        bs = b.split(',')
        for b in bs:
            AddConnections(lights,a,b)

    # Part 1
    # So let's build up a list of Lights and their connections.
    # Anything on the edge is only going to have 2-3.
    # So we'll "delete" those and remove connections to those lights from
    # the rest.  Now we have a new 'edge'.  Repeat.
    temp_lights = copy.deepcopy(lights)
    while(len(temp_lights) != 1):
        to_remove = []
        to_check = []
        for l in temp_lights:
            if(len(temp_lights[l].conns) < 4):
                # this is an edge, stage removal
                to_remove.append(l)
                # we could be more efficient by only checking lights these are connected to
                to_check = list(set(to_check) | set(temp_lights[l].conns))
        to_check = list(set(to_check)-set(to_remove))
        for check in to_check:
            for r in to_remove:
                if(r in temp_lights[check].conns):
                    temp_lights[check].conns.remove(r)
        for r in to_remove:
            del temp_lights[r]

    for l in temp_lights:
        total = l

    ########
    # Part 2
    ########
    # I think we actually have to build the grid now

    # Pick a corner and start in the bottom left.
    for l in lights:
        if(len(lights[l].conns) == 2):
            start = l
            break

    lights[start].x = 0
    lights[start].y = 0

    # randomly select orientation of first two connections
    north = lights[start].conns[0]
    east = lights[start].conns[1]
    next_level = [north,east]
    lights[north].x = 0
    lights[north].y = 1
    lights[north].dir = north
    lights[north].level = 1
    lights[north].conns.remove(start)
    lights[east].x = 1
    lights[east].y = 0
    lights[east].dir = east
    lights[east].level = 1
    lights[east].conns.remove(start)

    # So now we have:
    #  B                B and C are considered part of the next_level
    #  |                for the build out. 
    #  A -- C 

    next_level = DoLevel(lights,next_level)
    while(len(next_level) != 0):    
        next_level = DoLevel(lights,next_level)

#    for l in lights:
#        lights[l].Print()    

    # Math, something something, circles.
    # We can find the distances between our points using the calculated positions
    # then find the possible points based on the shifted/flipped points.

    if(testcase == True):
        # Test case positions
        # 1: 
        (lights['1'].tx,lights['1'].ty) = (11,20)
        # 2:
        (lights['2'].tx,lights['2'].ty) = (10,22)
        # 3:
        (lights['3'].tx,lights['3'].ty) = (12,20)
        target = '7'
    else:
        (lights['1'].tx,lights['1'].ty) = (47,30)
        # 2:
        (lights['2'].tx,lights['2'].ty) = (29,59)
        # 3:
        (lights['3'].tx,lights['3'].ty) = (56,35)
        target = '2026'       

    # Find the two possible points using 1 and 2
    points1 = FindPoints(lights,'1','2',target)
    print(points1)
    # Find the two possible points using 1 and 3
    points2 = FindPoints(lights,'1','3',target)
    print(points2)
    # There should be an matching option.

    for (x,y) in points1:
        for (x2,y2) in points2:
            if (x,y) == (x2,y2):
                total2 = (x,y)

    return (total, total2)

if(__name__ == '__main__'):    
    (total,total2) = run_with_file(file)

    print(f"Total 1: {total}\nTotal 2: {total2}")



    



