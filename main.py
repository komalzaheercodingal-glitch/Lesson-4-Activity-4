# Write a Python program to take a number as input from the user and check whether it is a prime number or not.


num = int(input("Enter the number : "))
if num>1:
    for i in range (2, int(num**0.5) + 1):
        if num % i == 0:
            print("The number is not prime")
            break
    else:
        print("The number is prime")
else:
    print("The number is not prime")
    