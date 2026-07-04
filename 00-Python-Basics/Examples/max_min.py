A, B, C = map(int, input().split())

# Find minimum
if A <= B and A <= C:
    minimum = A
elif B <= A and B <= C:
    minimum = B
else:
    minimum = C

# Find maximum
if A >= B and A >= C:
    maximum = A
elif B >= A and B >= C:
    maximum = B
else:
    maximum = C

print(minimum, maximum)