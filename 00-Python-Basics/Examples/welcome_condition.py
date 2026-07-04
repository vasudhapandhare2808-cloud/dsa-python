T = int(input())

for _ in range(T):
    A,B = map(int, input().split())
    if A>=B:
        print("Yes")
    else:
        print("No")