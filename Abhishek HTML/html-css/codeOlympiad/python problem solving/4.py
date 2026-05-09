# N = int(input("Enter the number:"))
N = 5678


digit = N 
rev = 0


while N>0:

    digit = N%10
    rev = rev*10 +digit
    N = N // 10

print(rev)


 



