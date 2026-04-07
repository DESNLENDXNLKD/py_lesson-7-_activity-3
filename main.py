m1=int(input("Enter the marks for math: "))
m2=int(input("Enter the marks for ai: "))
m3=int(input("Enter the marks for history: "))
m4=int(input("Enter the marks for english: "))
m5=int(input("Enter the marks for french: "))

total=m1+m2+m3+m4+m5
print("The total marks are: ",total)

avg=total/5
print("The avarage is: ",avg)


if avg>=91 and avg<=100:
    print("Your grade will be A1")
elif avg>=81 and avg<91:
    print("Your grade will be A2")
elif avg>=71 and avg<81:
    print("Your grade will be B1")
elif avg>=61 and avg<71:
    print("Your grade will be B2")
elif avg>=51 and avg<61:
    print("Your grade will be C1")
elif avg>=41 and avg<51:
    print("Your grade will be C2")
elif avg>=31 and avg<41:
    print("Your grade will be D")
elif avg>=21 and avg<31:
    print("Your grade will be E")
else:
    print("Invalid input")
