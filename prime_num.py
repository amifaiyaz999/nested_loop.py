lower = int(input("enter a lower range:"))
upper = int(input("enter a upper range:"))

print("prime no. between" , lower, "and" , upper , "are")
#literate loop from lower limit to uppeer limit
for num in range(lower , upper + 1):
    # all prime numbers are greater than 1
    if num > 1:
        for i in range(2,num):
            if (num % 1) == 0:
                break
            else:
                print(num)   