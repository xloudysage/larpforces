
def solve():
    s = input().strip()
    x = 1

    for c in reversed(s):
        if c == 'S':
            x = 2 * x + 1
        else:
            if x == 1:
                print(-1)
                return
            x += 1

    print(x)


t = int(input())

for _ in range(t):
    solve()

