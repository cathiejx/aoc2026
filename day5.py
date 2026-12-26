def append(n, A):
    return 10*n + A

def mult(n, A):
    return n*A

def div(n, A):
    return n // A

def replace(n, A, B):
    string_ver = list(str(n))

    for i in range(len(string_ver)):
        if string_ver[i]==str(A):
            string_ver[i]=str(B)

    return int("".join(string_ver))

def octa(n):
    count = 0
    octal = 0
    remaining = n

    while (remaining>0):
        octal += (remaining % 8) * (10**count)
        count += 1
        remaining = remaining // 8

    return octal

def bksp(n):
    return n//10

def new(arr):
    possible = arr[:]
    for n in arr:
        if div(n,2) not in possible and len(str(div(n,2)))<5: possible.append(div(n,2))
        if replace(n,0,1) not in possible and len(str(replace(n,0,1)))<5: possible.append(replace(n,0,1))
        if replace(n,1,9) not in possible and len(str(replace(n,1,9)))<5: possible.append(replace(n,1,9))
        if bksp(n) not in possible and len(str(bksp(n)))<5: possible.append(bksp(n))
        if mult(n,5) not in possible and len(str(mult(n,5)))<5: possible.append(mult(n,5))
        if append(n,2) not in possible and len(str(append(n,2)))<5: possible.append(append(n,2))
        if append(n,9) not in possible and len(str(append(n,9)))<5: possible.append(append(n,9))
        if mult(n,8) not in possible and len(str(mult(n,8)))<5: possible.append(mult(n,8))
        if octa(n) not in possible and len(str(octa(n)))<5: possible.append(octa(n))
    return possible

arr = [0]

while (len(arr)!=len(new(arr))):
    arr = new(arr)

print(arr)

total = 0
for i in arr:
    total +=i

print(total)
