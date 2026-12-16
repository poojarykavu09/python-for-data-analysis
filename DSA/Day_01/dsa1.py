#check whether a number is positive ,negative or zero 
num=int(input("Enter a number:"))
if num>=0:
    print("The number is positive")
elif num<=0:
    print("The number is negative")
else:
    print("The number is zero")

#check whether a number is even or odd
num=int(input("Enter a number:"))
if num % 2==0:
    print("The number is even")
else:
    print("The number is odd")

#find largest of the number 
num1=int(input("Enter a number:"))
num2=int(input("Enter a number:"))
num3=int(input("Enter a number:"))

if num1>num2 and num1>num3:
    print("The number 1 is the largest ")
elif num2>num1 and num2>num3:
    print("The number 2 is the largest")
else:
    print("The number 3 is the largest")

#find the sum of numbers from 1 to 10
n=10
total=0
for i in range(1,n+1):
    total=total+i
print("Sum:",total)

#count the number of vowels in the string 
word="Switzerland"
count=0
for char in word:
    if char in "aeiou":
        count=count+1
print("Number of vowels:",count)

#print all even numbers between 1 and 50 
print("The even numbers between 1 to 50 is :")
for i in range (1,51):
    if i % 2==0:
        print(i)


#Check whether a number is divisible by both 3 and 5.
num=int(input("Enter the number:"))
if num %3==0 and num %5==0:
    print("The number is divisible by 3 and 5")
else:
    print("The number is not divisible by 3 and 5")

#Find the factorial of a number.
num=int(input("Enter a number :"))
factorial=1
for i in range(1,num+1):
    factorial=factorial*i
print("The factorial is:",factorial)

#Reverse a given string without using reversed().
text=input("Enter a string:")
reverse=""
for i in text:
    reverse=i+reverse
print("Reverse string:",reverse)

#5. Count how many numbers in a list are greater than 50.
number=[20,60,45,89,23,78,89]
count=0
for num in number:
    if num>50:
        count=count+1
print("Numbers greater than 50 are:",count)
    
        
