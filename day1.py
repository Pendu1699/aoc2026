

with open('input1.txt') as f:
    ids = [int(line) for line in f.read().split()]

mydict = {}
for i in ids:
    if i in mydict:
        mydict[i] += 1
    else:
        mydict[i] = 1

by_count = sorted(mydict, key=mydict.get, reverse=True)
output = by_count[0]*by_count[1]*by_count[2]
print(output)

