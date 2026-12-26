instructions = ""

with open("day2_input.txt","r") as lines:
    for line in lines:
        instructions = str(line.strip())

dictionary = {"r":0, "o":1, "y":2, "g":3, "b":4, "v":5}
count = [0,0,0,0,0,0]

for i in range(len(instructions)):
    count[int(dictionary[instructions[i]])]+=1

instructions = ""
for k in range(count[0]):
    instructions+="r"
for k in range(count[5]):
    instructions+="v"
for k in range(count[4]):
    instructions+="b"
for k in range(count[3]):
    instructions+="g"
for k in range(count[2]):
    instructions+="y"
for k in range(count[1]):
    instructions+="o"

for number in count:
    print(number)
print(instructions)

distance = 0
previous = 0
temp = 0

for i in range(len(instructions)):
    temp = int(dictionary[instructions[i]])

    if temp > previous:
        distance += (temp-previous)
    else:
        distance += (6+temp-previous)

    previous = temp

print(distance)
