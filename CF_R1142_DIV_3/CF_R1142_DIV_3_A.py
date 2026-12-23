
def solve():
    n = int(input())
    a = list(map(int, input().split()))

    ans = max(a[0]- 1, a[-1]- 1)

    for i in range(1, n - 1):
        ans = max(ans, a[i] - 2)

    print(ans)


t = int(input())
for u in range(t):
    solve()


