n = int(input("Enter the number of terms: "))

a = 0
b = 1
count = 0 

if n <=0 :
    print("Number of terms must be greater than 0 .")

elif n == 1 :
    print(a)

else :

    while count < n :
        print(a)
        next = a + b

        
        a = b
        b = next
        count += 1