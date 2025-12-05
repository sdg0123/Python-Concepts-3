x = 5 
if x> 3:
    if x < 10:
        x += 2
    else:
        x -=1
else:
    x = 0
    
print(x)

s = 0
for i in range(1,6):
    if i % 2 == 0:
        continue
    s += i
print(s)
