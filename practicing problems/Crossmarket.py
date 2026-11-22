t = int(input())

for _ in range(t):
    n, m = map(int, input().split())

    if n == 1 and m == 1:
        print(0)
    else:
        print(n + m - 2 + min(n, m))
      
