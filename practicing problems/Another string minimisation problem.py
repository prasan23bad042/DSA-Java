t = int(input())

for _ in range(t):
    n, m = map(int, input().split())
    a = list(map(int, input().split()))

    ans = ['B'] * m

    for x in a:
        p = x - 1
        q = m - x

        if ans[p] == 'B' and ans[q] == 'B':
            ans[min(p, q)] = 'A'
        elif ans[p] == 'B':
            ans[p] = 'A'
        elif ans[q] == 'B':
            ans[q] = 'A'

    print(''.join(ans))
