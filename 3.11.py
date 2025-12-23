# all 1233 = 12^2 + 33^2 and how many of them (1000,9999)

count = 0
for n in range(1000,9999):
    n_str = str(n)
    n_str_list = []
    n_str_list.append(n_str[:2])
    n_str_list.append(n_str[2:])
    # n_str.split(2)           # master in practice all the string methods (and concepts from the course)
    if int(n_str_list[0])**2 + int(n_str_list[1])**2 == n:
        count += 1
        print(n, ', ', end="")
print(f"\nThere are {count} numbers that meet the condition")           # how do i print it cleanly

# recursion ex like fibonacci or prev
# caret options like \r tasks with it