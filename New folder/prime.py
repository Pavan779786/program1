n=int(input("Enter the number"))


count=0

for i in range(2,n-1):
    if(n%i==0):
        count+=1
if count==0:
    print("Prime")       
    
else:
    print("Not a prime")





n=int(input("Enter the number"))

for j in range (2,n+1):
    count=0

    for i in range(2,j):
        if(j%i==0):
            count+=1
    if count==0:
        print(j)       
    



