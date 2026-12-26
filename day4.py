def minNeeded(barcode):
    for i in range (1,len(barcode)+1):
        temp = True

        for j in range(i):
            count = j
            temp2 = "?"
            while (count<len(barcode)):
                if (temp2 == "?" and barcode[count]!="?"):
                    temp2 = barcode[count]
                elif (temp2 != "?" and barcode[count]!="?"):
                    if (temp2 != barcode[count]):
                        temp = False

                count += i

        if temp:
            return i

bigBarcode = ""
with open("day4_input.txt") as barcodes:
    for barcode in barcodes:
        bigBarcode += barcode.strip()
    
print(minNeeded(bigBarcode))
