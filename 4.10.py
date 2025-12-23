# n! wartosci dla n = 10

def factorial(n):
    if n == 1 or n == 0:        # return 1 not n when ykw damn
        return n
    elif n < 0:
        return f"Undefined for n = {n}"
    elif n > 1:
        return n * factorial(n-1)

def main():
    for n in range(11):
        print(f"{n}! = {factorial(n)}")

main()

# how recursion works with this return n * factorial(n-1) and call stack
