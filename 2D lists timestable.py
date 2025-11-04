timestable = []


for i in range (1, 101):

    row = []

    for j in range(1, 21):

        row.append(i * j)
        
    timestable.append(row)

for row in timestable:

    print(row)
