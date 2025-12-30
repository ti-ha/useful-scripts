import json
import sys
import subprocess
from pprint import pprint


filename = "C:\\Users\\Conk\\Downloads\\workshop_items (1).csv"

with open(filename, 'r') as f:
    items = []
    iolist = f.readlines()
    items = [i.split()[0].strip('"') for i in iolist]
    args = ["steamctl", "workshop", "unsubscribe"]

    if (len(items) != 0): 
        for i in items:
            try:
                subprocess.run(args + [i])
                print("Unsubscribed "+i)
            except:
                print("Unsusbscribe failed on "+i)



          
    
    
        
