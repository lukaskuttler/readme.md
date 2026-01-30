#for examples
#lts print the numbers 1-10
num = 0
while num < 10:
    print(num)
    num = num +1
    #num += 1

for i in range(10):
    print(i)

#examples 2
for i in range(-10,10,2): #initial , end, step
    print(i)

#example 3 , print multiplication table
for i in range(1, 11):
    for j in range(i, 11):
        print(f"{i} x {j} = {i * j}")
        print()