t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    even = []
    neither = []
    three = []
    both = []

    for x in a:
        if x % 6 == 0:
            both.append(x)
        elif x % 2 == 0:
            even.append(x)
        elif x % 3 == 0:
            three.append(x)
        else:
            neither.append(x)

    ans = even + neither + three + both

    print(*ans)
  
