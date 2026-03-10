def f1(n):
    if n==0 or n==1:
        return 1
    else:
        return n * f1(n-1)
    

n=int(input("Enter the number"))
print(f1(n))


'''


f1(5)
= 5 * f1(4)
= 5 * (4 * f1(3))
= 5 * (4 * (3 * f1(2)))
= 5 * (4 * (3 * (2 * f1(1))))
= 5 * 4 * 3 * 2 * 1
= 120



'''