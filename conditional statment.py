# is the person eligible to vote or not
age=int(input("enter a number:"))
if age>=18:
     print("eligible for vote")
else:
    print("not eligible for vote")

#wap to check if a given year is leap year or not
year=eval(input("enter a year"))
if year%4==0 and year%100!=0:
       print(f"{year}is leap year")
elif year%5==0 and year%2004!=0:
       print(f"{year}is not leap year")
       

#wap to check a number is even or odd 
num = int(input("Enter a number: "))

if num % 2 == 0:
    print(f"{num} is an even number")
else:
    print(f"{num} is an odd number")

#wap to find the largest of three number 
a=(input("Enter a numbr"))
b=eval(input("Enter a numbr"))
c=eval(input("Enter a numbr"))
if a > b and a > c:
    print(f"{a}is largest number")
elif b > a and b > c:
    print(f"{b}is largest number")
else:
    print("c is largest number")

# #wap check whether person get bonus based on year of experience
year=int(input("Enter a year"))
bonus=float(input("Enter a bonus"))
salary=float(input("Enter a salary"))
if year>=2005 and bonus==0.05 and salary==7000:
   print(f"{year}and{bonus}and{salary}")
else:
   print(f"{year}and{bonus}and{salary}")

# #find second largest among 3 number
num1=eval(input("Enter a number"))
num2=eval(input("Enter a number"))
num3=eval(input("Enter a number"))
if num1>=num2 and num1>=num3:
    print(f"{num1} is  largest number")
elif num2>=num1 and num2>=num3:
    print(f"{num2} is  largest number")
else:
    print(f"{num3} is  largest number")



     



   
         




     







    


    


    
