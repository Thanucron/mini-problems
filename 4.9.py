# 5x rec

def rec(n):
    print(f"Call number: {n}")
    if n == 1:
        return n
    else:
        return rec(n-1)         # opt: if n > 0

def main():
    n = 5
    rec(n)

main()