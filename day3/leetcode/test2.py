height = [1,8,6,2,5,4,8,3,7]

n = len(height)
x = sorted(height)
h1 = {}
for i in range(n):
    h1[height[i]] = i
h1_sorted = sorted(h1)
max = 0
for i in range(n) :
    for j in range(i+1,n):
        area = min(height[j],height[i])*(j-i)
        if area > max:
            max = area
print(max,x,height)
print(h1)
print(h1_sorted)