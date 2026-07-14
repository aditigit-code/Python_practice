import math
print("===============")
print("Area Calculator")
print("===============")
print("1) Triangle")
print("2) Rectangle")
print("3) Square")
print("4) Circle")
print("5) Quit")
area=0
shape=int(input("Which shape:  "))
if shape==1:
    height=float(input("Enter height: "))
    base=float(input("Enter the base: "))
    area=(height*base)/2
elif shape==2:
    length=float(input("Enter the length: "))
    width=float(input("Enter the width: "))
    area=length*width
elif shape==3:
    side=float(input("Enter the side: "))
    area=side**2
elif shape==4:
    radius=float(input("Enter the radius: "))
    area=math.pi*(radius**2)
else:
    print("Quit")

print("The area is: ",area)
