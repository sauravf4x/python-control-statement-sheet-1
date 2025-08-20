a = int(input("Enter angle A: "))
b = int(input("Enter angle B: "))
c = int(input("Enter angle C: "))
if a == 90 or b == 90 or c == 90:
    print("Right triangle")
elif a > 90 or b > 90 or c > 90:
    print("Obtuse triangle")
else:
    print("Acute triangle")