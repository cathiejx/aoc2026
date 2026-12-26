grid = []

with open("day3_input.txt") as trees:
    for line in trees:
        grid.append(line.strip())

count = 0

for i in range(len(grid[0])):
    if i==0:
        continue

    for j in range(len(grid[0])-i):
        for k in range(len(grid[0])-i):
            if (grid[j][k]=="."):
                continue
            if (grid[j+i][k]=="."):
                continue
            if (grid[j][k+i]=="."):
                continue
            if (grid[j+i][k+i]=="."):
                continue
            count+=1

#-b to +a in x-direction
#0 to a+b in y-direction

for a in range(1,len(grid[0])):
    for b in range(1,len(grid[0])):
        for j in range(b,len(grid[0])-a):
            for k in range(len(grid[0])-(a+b)):
                if (grid[j][k]=="."):
                    continue
                if (grid[j+a][k+b]=="."):
                    continue
                if (grid[j-b][k+a]=="."):
                    continue
                if (grid[j+a-b][k+a+b]=="."):
                    continue

                count+=1

print(count)
