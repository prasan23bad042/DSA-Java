t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    if all(x == 0 for x in a):
        print(0)

    elif 0 not in a:
        print(1)

    else:
        first = a.index(next(x for x in a if x != 0))
        last = n - 1 - a[::-1].index(next(x for x in a[::-1] if x != 0))

        if all(x != 0 for x in a[first:last + 1]):
            print(1)
        else:
            print(2)
          
