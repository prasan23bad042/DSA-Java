t = int(input())

for _ in range(t):
    l, r = map(int, input().split())
    print(r.bit_length() - 1)
  
