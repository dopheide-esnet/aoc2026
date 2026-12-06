#!/usr/bin/env python3

import re
import sys

sys.setrecursionlimit(5000)

testcase = False
if testcase:
    buttons = ["9","*9","/2","1->9","oct","bksp"]
else:
    buttons = ["9","bksp","oct","1->9","4","/3","*7","*9","0->7"]

class Button:
    def __init__(self,b):
        self.raw = b
        self.value = None
        self.values = []
        m = re.match(r'^(\d)$',b)
        if(m):
            self.type = "append"
            self.value = int(m.group(1))
        elif(b=='bksp'):
            self.type = "backspace"
        elif(b=='oct'):
            self.type = "oct"
        else:
            m = re.match(r'([\*\/])(\d)',b)
            if(m):
                if(m.group(1) == '*'):
                    self.type = "mult"
                else:
                    self.type = "divide"
                self.value = int(m.group(2))
            else:
                m = re.match(r'(\d)\-\>(\d)',b)
                if(m):
                    self.type = "switch"
                    self.values = [int(m.group(1)),int(m.group(2))]
                else:
                    print("Unknown button type",b)
                    exit()
    def Print(self):
        print(self.type,self.value,self.values)
    def Calc(self,value):
        if(self.type == "append"):
            if value == 0:
                value = self.value
            else:
                svalue = str(value)
                appval = str(self.value)
                value = int(svalue + appval) # append as string, then convert to int
        elif(self.type == "backspace"):
            svalue = str(value)
            if(len(svalue) == 1):
                value = 0
            else:
                value = int(svalue[:-1])  # remove leftmost digit
        elif(self.type == "oct"):
            value = int(oct(value)[2:])  # convert to oct representation
        elif(self.type == "mult"):
            value = value * self.value
        elif(self.type == "divide"):
            value = int(value / self.value)
        else:  #switch values
            svalue = list(str(value))
            for i in range(len(svalue)):
                if(svalue[i] == str(self.values[0])):
                    svalue[i] = str(self.values[1])
                blaa = "".join(svalue)
                value = int(blaa)
            
        # We could have an edge case with leading 0's where we'd want to remove them
        # but none of the buttons have a 'switch' like number->0

        return value

def TestWorks():
    return True

def PressButtons(buttons,presses,max,value,poss_values):
    for b in buttons:
        new_value = b.Calc(value)
        if(len(str(new_value)) > 4):
            # value too long (for part2)
            continue
        if(new_value in poss_values):
            # we already have this value, no sense repeating it
            continue
        poss_values[new_value] = 1

        if(presses < max - 1):
        # do it again
            PressButtons(buttons,presses+1,max,new_value,poss_values)

def run(buttons):
    total=0
    total2=0

    for i in range(len(buttons)):
        buttons[i] = Button(buttons[i])

    poss_values = {}
    value = 0
    presses = 0 
    max = 3

    poss_values = {0: 1}  # even with no buttons pressed we have '0'
    PressButtons(buttons,presses,max,value,poss_values)

    for pv in poss_values:
        total += pv

    # Part 2
    poss_values = {0: 1}
    max = 4700
    # Interestingly, you can get repeating totals or even totals that go down
    # until your max recursion gets high enough
    PressButtons(buttons,presses,max,value,poss_values) 
    for pv in poss_values:
        total2 += pv
    
    return (total, total2)

if(__name__ == '__main__'):
    (total,total2) = run(buttons)

    print(f"Total 1: {total}\nTotal 2: {total2}")



    



