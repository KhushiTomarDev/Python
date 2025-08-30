#Write a program to accept marks of 6 students and display them in a sorted
#manner.

n=6
l=[]
while(n>0):
    a=int(input("Enter the marks of student :"))
    l.append(a)
    n-=1
print(sorted(l))