#!/usr/bin/env python3

import re

testcase = False
if testcase:
    file = "test.txt"
else:
    file = "input.txt"

def TestWorks():
    return True

class Location:
    def __init__(self,id):
        self.id = id
        self.frm = None
        self.btw = None
        self.jmp = None
        self.done = False
        self.x = None
        self.y = None
        self.fromx = None
        self.fromy = None
    def Print(self):
        print(self.id,self.x,self.y)
        print("  frm",self.frm)
        print("     fromx",self.fromx)
        print("     fromy",self.fromy)
        print("  btw",self.btw)
        print("  jmp",self.jmp)

def FindShovel(locations,id,ignore,depth):
    if(depth > 100):  # set a max recursion depth
        return False
    if(id not in locations):
        print(f"{id} not found")
        return False
    if(locations[id].done):
        return (locations[id].x,locations[id].y)
    if(locations[id].frm is not None):

        # Okay, for Part 2 we may have multiple 'from' entries.

        # Ugh, one or more of these may just be a dead end...
        # We need to allow for FindShovel to not find id at all
        # and return False in some cases.

        # crap, this can also result in an endless loop so we added a an
        # 'ignore' this id argument to FindShovel
        for i in range(len(locations[id].frm)):
            if(locations[id].frm[i] == ignore):
                continue
            res = FindShovel(locations,locations[id].frm[i],id,depth+1)
            if(res != False):
                (fx,fy) = res
            else:
                continue
            m = re.match(r'([\+\-])(\d+)',locations[id].fromx[i])
            if(m):
                op = m.group(1)
                val = int(m.group(2))
            else:
                print("something wrong somewhere")
                exit()
            if(op == '+'):
                locations[id].x = fx + val
            else:
                locations[id].x = fx - val
            m = re.match(r'([\+\-])(\d+)',locations[id].fromy[i])
            op = m.group(1)
            val = int(m.group(2))
            if(op == '+'):
                locations[id].y = fy + val
            else:
                locations[id].y = fy - val
            locations[id].done = True

    if(locations[id].btw is not None):
        
        for i in range(len(locations[id].btw)):
            (a,b) = locations[id].btw[i]

            ## Add the ignore check here also.
            if(a == ignore or b == ignore):
#                print("not sure how to ignore just one thing here")
                continue

            resa = FindShovel(locations,a,id,depth+1)
            resb = FindShovel(locations,b,id,depth+1)
            if(resa != False and resb != False):
                (ax,ay) = resa
                (bx,by) = resb
            else:
                continue

            locations[id].x = (ax+bx)/2
            locations[id].y = (ay+by)/2
            locations[id].done = True

    if(locations[id].jmp is not None):
        for i in range(len(locations[id].jmp)):
            (a,b) = locations[id].jmp[i]
            if(a == ignore or b == ignore):
#                print("not sure how to ignore just one thing here either")
                continue
            resa = FindShovel(locations,a,id,depth+1)
            resb = FindShovel(locations,b,id,depth+1)
            if(resa != False and resb != False):
                (x2,y2) = resa
                (x1,y1) = resb
            else:
                continue
            locations[id].x = 2*x2 - x1
            locations[id].y = 2*y2 - y1
            locations[id].done = True

    if(locations[id].x == None):
#        print("Nonetype id",id)
        return False

    return (locations[id].x,locations[id].y)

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

    locations = {}
    for line in lines:
        m = re.match(r'^(\w+) is at (\d+),(\d+)',line)
        if(m):
            id = m.group(1)
            loc = Location(id)
            loc.x = int(m.group(2))
            loc.y = int(m.group(3))
            loc.done = True
            locations[id] = loc
        else:
            m = re.match(r'^(\w+) is ([\+\-]\d+),([\+\-]\d+) from (\w+)',line)
            if(m):
                id = m.group(1)
                if(id not in locations):
                    loc = Location(id)
                else:
                    loc = locations[id]
                if(loc.frm == None):
                    loc.frm = []
                    loc.fromx = []
                    loc.fromy = []
                loc.frm.append(m.group(4))
                loc.fromx.append(m.group(2))
                loc.fromy.append(m.group(3))
                locations[id] = loc

                # And the reverse...
                id = m.group(4)
                if(id not in locations):
                    loc = Location(id)
                else:
                    loc = locations[id]
                if(loc.frm == None):
                    loc.frm = []
                    loc.fromx = []
                    loc.fromy = []
                # invert the changes
                fromx = list(m.group(2))
                if(fromx[0] == '+'):
                    fromx[0] = '-'
                else:
                    fromx[0] = '+'
                fromx = ''.join(fromx)
                fromy = list(m.group(3))
                if(fromy[0] == '+'):
                    fromy[0] = '-'
                else:
                    fromy[0] = '+'
                fromy = ''.join(fromy)
                loc.frm.append(m.group(1))
                loc.fromx.append(fromx)
                loc.fromy.append(fromy)
                locations[id] = loc

            else:
                m = re.match(r'^(\w+) is between (\w+) and (\w+)',line)
                if(m):
                    id = m.group(1)
                    if(id not in locations):
                        loc = Location(id)
                    else:
                        loc = locations[id]

                    if(loc.btw == None):
                        loc.btw = []
                    loc.btw.append((m.group(2),m.group(3)))

                    locations[id] = loc

                # TODO, for Part 2, the reverse of a 'between' is two 'jumps'
                    id = m.group(2)
                    if(id not in locations):
                        loc = Location(id)
                    else:
                        loc = locations[id]
                    if(loc.jmp == None):
                        loc.jmp = []
                    loc.jmp.append((m.group(1),m.group(3)))
                    locations[id] = loc

                    id = m.group(3)
                    if(id not in locations):
                        loc = Location(id)
                    else:
                        loc = locations[id]
                    if(loc.jmp == None):
                        loc.jmp = []
                    loc.jmp.append((m.group(1),m.group(2)))
                    locations[id] = loc
                
                else:
                    print("Something is broken")
                    exit()

                

    # Part 1
    total = FindShovel(locations,'SHOVEL',None,0)

    # For Part 2 it seems we're missing some locations, but we might be able to find
    # them by interpreting some instructions backwards?
    # For instance PSDP only shows up here:
    # WBJ is +166,-60 from PSDP
    # there's also some 'double' instructions I didn't notice before:
    # GNS is between FTDTQ and WBJ
    # GNS is between WJT and BCKCF
    # How will we do a 'between' backwards?
    # each location could have multiple between's and multiple from's
    
    done = 0
    total2 = FindShovel(locations,'X',None,0)
    for l in locations:
        if(locations[l].done):
            done+=1
    print("done",done)

    # first leg
    locations['PSDP'].Print()
    locations['WBJ'].Print()
    locations['FMRK'].Print()

    # second leg
    locations['TKQPJF'].Print()
    locations['FTDTQ'].Print()
    # missing a jmp entry w/ WBJ and GNS
    locations['GNS'].Print()

    return (total, total2)

if(__name__ == '__main__'):    
    (total,total2) = run_with_file(file)

    print(f"Total 1: {total}\nTotal 2: {total2}")



    



