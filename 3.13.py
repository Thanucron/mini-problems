# prime 2 to 150 using all()

prime = True
primes = []
for n in range(2,151):
    for d in range(2,n):
        if n % d == 0:
            prime = False
    if prime:
        primes.append(n)
    prime = True

for i in primes:
    print(i)

# idk how to use all() -> list compr
# sorting algs
# idea vim
