'''
Math:
Each prize can go to one student, so we can have a list with each index for the prize.
We can loop over possibilities, and see if all students get the prize. We then print the answer.
'''

#also note that 0, 1, 2, and 3 can mean ana, ben, cai, and dee.
ans = 0
prize = [4, 4, 4, 4, 4, 4] # 4 means unchosen
for first in (0, 1, 3):
    prize[0] = first
    for second in (0, 2):
        prize[1] = second
        for third in (1, 2, 3):
            prize[2] = third
            for fourth in (0, 1, 2):
                prize[3] = fourth
                for fifth in (2, 3):
                    prize[4] = fifth
                    for sixth in (0, 1, 3):
                        prize[5] = sixth
                        if 0 in prize and 1 in prize and 2 in prize and 3 in prize:
                            ans += 1

print(ans)