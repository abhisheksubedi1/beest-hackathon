

array = [1,2,3,0,0,-2,-3,-5,0]

n= 0
p=0
z=0

for i in array:

    if i <0 :
        n = n+1
    elif i>0:
        p=p+1
    elif i == 0:
      z = z+1

print( "negative:", n)
print("positive", p)
print("negative", z)      



