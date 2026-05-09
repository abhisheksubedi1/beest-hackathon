N = int(input("Enter the number: "))

for i in range(1, N+1):
    if  i%3 == 0 and  i%5 == 0:
        print("CodeOlympiad")
    elif i%3 == 0:
        print('Code')

    elif i%5 == 0:  
        print('Olympiad')  
   
    else:
        print(i)    
        