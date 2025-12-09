print("Sinh vien: Duong Xuan Quang")
print("Ma so SV : 245752021610112")
print("###########################")
#################################
import math;

x1 = int(input("Enter x1 ---> "))
y1 = int(input("Enter y1 ---> "))

x2 = int(input("Enter x2 ---> "))
y2 = int(input("Enter y2 ---> "))

d1 = (x2 - x1) ** 2
d2 = (y2 - y1) ** 2

res = math.sqrt(d1 + d2)
print("Distance between two points:", res)
