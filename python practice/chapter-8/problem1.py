a = int(input("enter the first num:"))
b = int(input("enter the second num:"))
c = int(input("enter the third num:"))
def greatest():
   if (a > b) and (a > c):
       print(a, "is the greatest")
   elif (b > a) and (b > c):
       print(b, "is the greatest")
   else:
       print(c, "is the greatest")
greatest()