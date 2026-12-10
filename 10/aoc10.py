#!/usr/bin/env python3

import copy

testcase = True
if testcase:
    file = "test.txt"
else:
    file = "input.txt"

def TestWorks():
    return True

class Grid:
    def __init__(self):
        self.starts = []
        self.ends = []
        self.map = []
        self.paths = []

class Path:
    def __init__(self,sy,sx,ey,ex):
        self.sy = sy
        self.sx = sx
        self.ey = ey
        self.ex = ex
        self.min_length=None
        self.locations=[]

def FindPath(grid,path,cy,cx,cur_locations):

    if(grid.map[cy][cx] == 'S'):
#        print("Found the end")
        # remove (sy,sx) from locations, you wouldn't actually step there
        cur_locations.remove((path.sy,path.sx))
#        print("len",len(cur_locations))
#        print(cur_locations)
        if(path.min_length == None):
            path.min_length = len(cur_locations)
            path.locations = cur_locations
        elif(len(cur_locations) < path.min_length):
            path.min_length = len(cur_locations)
            path.locations = cur_locations  
        return True
    
    if(cy > 0):
        if(grid.map[cy-1][cx] in ['.','S'] and (cy-1,cx) not in cur_locations):
#            print("going up")
            new_locations=copy.copy(cur_locations)
            new_locations.append((cy-1,cx))
            if(FindPath(grid,path,cy-1,cx,new_locations)):
                return True

    if(cy < len(grid.map)-1):
        if(grid.map[cy+1][cx] in ['.','S'] and (cy+1,cx) not in cur_locations):
#            print("going down")
            new_locations=copy.copy(cur_locations)
            new_locations.append((cy+1,cx))
            if(FindPath(grid,path,cy+1,cx,new_locations)):
                return True

    if(cx > 0):
        if(grid.map[cy][cx-1] in ['.','S'] and (cy,cx-1) not in cur_locations):
#            print("going left")
            new_locations=copy.copy(cur_locations)
            new_locations.append((cy,cx-1))
            if(FindPath(grid,path,cy,cx-1,new_locations)):
                return True
            
    if(cx < len(grid.map[0])-1):
        if(grid.map[cy][cx+1] in ['.','S'] and (cy,cx+1) not in cur_locations):
#            print("going right")
            new_locations=copy.copy(cur_locations)
            new_locations.append((cy,cx+1))
            if(FindPath(grid,path,cy,cx+1,new_locations)):
                return True

    return False

def FindPaths(grid):
    total = 0
    for s in range(len(grid.starts)):
        (sy,sx) = grid.starts[s]
        (ey,ex) = grid.ends[s]   

#        print("Finding Path for",sx,sy,ex,ey)

        path = Path(sy,sx,ey,ex)
        FindPath(grid,path,path.sy,path.sx,[(path.sy,path.sx)])
        total += path.min_length
        # print(path.min_length,path.locations)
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

    all_maps = []
    grid = Grid()
    y=0
    for line in lines:
        if(len(line)==0):
            all_maps.append(grid)
            grid = Grid()
            y=0
        else:
            m = list(line)
            if('@' in line):
                indices = [i for i, x in enumerate(m) if x == '@']
                for j in indices:
                    grid.starts.append((y,j))
            elif('S' in line):
                indices = [i for i, x in enumerate(m) if x == 'S']
                for j in indices:
                    grid.ends.append((y,j))
            grid.map.append(m)
            y+=1
    all_maps.append(grid)

#    for map in range(len(all_maps)):
#        grid = all_maps[map]
#        for y in range(len(grid.map)):
#            print(''.join(grid.map[y]))
#        print(grid.starts)
#        print(grid.ends)

    total = 1
    for i in range(len(all_maps)):
        t = FindPaths(all_maps[i])
        total *= t

    return (total, total2)

if(__name__ == '__main__'):    
    (total,total2) = run_with_file(file)

    print(f"Total 1: {total}\nTotal 2: {total2}")



    



