t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))

    ones_a = sum(a)
    ones_b = sum(b)

    diff = abs(ones_a - ones_b)

    if diff == 0:
        print(0)
    else:
        print(diff)
