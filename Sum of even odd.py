n = int(input())
ans1 = 0
ans2 = 0
ans = 0
for i in range(1, n+1):
    if i % 2 == 0:
        ans2 = ans2 + i
for j in range(1, n+1):
    if j % 2 != 0:
        ans1 = ans1 + j
ans = ans1 + ans2
print(ans)
