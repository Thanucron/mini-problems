# signum dla x e R

def sgn(x):
    if x < 0:
        x = -1
    elif x == 0:
        x = 0
    else:
        x = 1
    return x

def main():
    n = int(input("Wpisz liczbe: "))
    n = sgn(n)
    print(f"Po wyw funkcji: {n}")

if __name__ == "__main__":
    main()

# łatwe poza ostatnim if