# first 10 nums of fibonacci seq rec

def fibonacci(n):
    if n == 1:
        return 1
    else:
        return n + fibonacci(n-1)

def main():
    n = 10
    for i in range(1,n+1):
        print(f"f({i}) = {fibonacci(n)}")

main()