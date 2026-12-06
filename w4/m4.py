'''
Math:
If after 9 steps it becomes 1, and the number is positive, and the only way to gow down is to divide by 2, 
we can say that the mathematical limit is 2**9, and we can do 2**10 to be sure.
We can then loop over numbers below 2**10, and see if it goes to 1 in less than 9 moves.
'''

ans = 0
for i in range(1, 2**10):
    curr = i
    count = 0
    while True:
        if curr % 2 == 0:
            curr /= 2
            count += 1
        else:
            curr *= 3
            curr += 1
            count += 1
        if count == 9:
            break
        if curr == 1:
            ans += 1
            break
print(ans)