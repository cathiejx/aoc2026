counts = {}

with open("day1_input.txt","r") as id_nums:
    for number in id_nums:
        tempnum = int(number.strip())
        if tempnum in counts:
            counts[tempnum]+=1
        else:
            counts[tempnum]=1

by_val = sorted(counts.items(), key=lambda item: item[1])
print(by_val[0])
print(by_val[1])
print(by_val[2])
