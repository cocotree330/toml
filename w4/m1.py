'''
Math:
We go through each number below 2700 to find the divisors, and go through that list of divisors to find the total answer.
'''
ans = 0
for i in range(1,2701):
    if (2700 % i != 0):
        continue
    curr = 0
    for j in range(1, i+1):
        if (i % j == 0):
            curr += 1
            if curr > 4:
                ans += 1
                print(i)
                break
                
print(ans)