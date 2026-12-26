#max number = 2026
#there are 1681 total numbers

import re

connections = [[] for _ in range(2027)]
remaining = []
counter = 41

with open("day6_input.txt") as numbers:
    for line in numbers:
        split = re.split(r"\W+", str(line))

        first = int(split[0])
        if first not in remaining:
            remaining.append(first)
        
        for i in range(1,len(split)):
            number = split[i]

            if (number!="") and (int(number) not in remaining):
                remaining.append(int(number))
            
            if (number!="") and (int(number) not in connections[first]):
                connections[first].append(int(number))
                connections[int(number)].append(first)

def strip(arr):
    to_strip = []
    
    for i in range(len(arr)):
        if (len(arr[i])==2) or (len(arr[i])==3):
            to_strip.append(i)

    return to_strip


while (counter>1):
    for i in strip(connections):
        if (i==3):
            print(counter)
        remaining.remove(i)
        for j in connections[i]:
            connections[j].remove(i)
        connections[i]=[]
    
    counter -= 2

'''

new_remain = strip(connections)
remove = []
for i in new_remain:
    if len(connections[i])==2:
        remove.append(i)

for i in remove:
    new_remain.remove(i)

not_corner = True
distance = 0
recent = 2026
past = 0

#counter for 2026: 21
#counter for 1:33

while (not_corner):
    temp = True
    for i in connections[recent]:
        if (i in new_remain) and (i!=past) and temp:
            temp = False
            past = recent
            recent = i
            print(i)
            distance+=1

    if temp:
        not_corner = False
        distance+=1

print(distance) '''
        
