#Write a program to input eight numbers from the user and display all the unique
#numbers (once).

n = int(input("Enter the number : "))
a=set()
while n>0:
    b=int(input("Enter "))
    a.add(b)
    n-=1
print(a)
