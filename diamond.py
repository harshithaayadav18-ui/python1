n = 5

# Upper half
i = 1
while i <= n:
    space = n - i
    while space > 0:
        print(" ", end="")
        space -= 1

    ch = 65  # ASCII value of 'A'
    j = 1
    while j <= (2 * i - 1):
        print(chr(ch), end="")
        ch += 1
        j += 1

    print()
    i += 1

# Lower half
i = n - 1
while i >= 1:
    space = n - i
    while space > 0:
        print(" ", end="")
        space -= 1

    ch = 65
    j = 1
    while j <= (2 * i - 1):
        print(chr(ch), end="")
        ch += 1
        j += 1

    print()
    i -= 1