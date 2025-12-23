# 10 first triangular numbers recursion

def rec(n):
    if n == 1:
        return 1
    else:
        return n + rec(n-1)         # debuguj tak: n = 2:

def main():
    for n in range(1, 11):
        ans = f"#{n} = "
        if n > 1:
            for i in range(1,n):
                ans += f"{i} + "
            ans += str(n) + " = "
        ans += str(rec(n))
        print(ans)
main()