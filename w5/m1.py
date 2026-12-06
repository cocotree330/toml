"""
Math:
Try all possibilities of 4 digits.
Turn into string, then iterate the string to find the product of numbers
If product == 108 then add 1 to total answer.
"""
ans = 0
for i in range(1, 10000):
    product = 1
    for j in str(i):
        product *= int(j)
    if product == 108:
        ans+= 1
print(ans)