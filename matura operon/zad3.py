from math import *

file_name = "hasla.txt"
file_name2 = 'wyniki3.txt'

def is_prime(current):
    prime = True
    for c in current:
        n = ord(c)
        for j in range(2,n):
            print(n, j)
            if n % j == 0:
                prime = False
            if not prime:
                break
        if not prime:
            break
    return prime

passes = []

with open(file_name, mode='r') as file1:
    c = 0
    data = file1.readlines()
    print(data)
    for i in range(1,len(data)): # len(data)
        curr = data[i]
        if i != (len(data)-1):
            curr = curr[:-1]
        if len(curr) >= 12 and (curr.find('$') > 0 or curr.find('!') > 0 or curr.find('%') > 0):
            c += 1

print(c)
        # print(curr)
        # if is_prime(curr):
        #     passes.append(curr)

with open(file_name2, mode='a') as file2:
    file2.write("asdfsadfsa")
    # for l in passes:
    #     file2.write(l)
    #     file2.write('\n')