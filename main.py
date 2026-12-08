print("student grade calculator")
name = input("enter your name:")
m1 = int(input("enter your subject1 marks:"))
m2 = int(input("enter your subject2 marks:"))
m3 = int(input("enter your subject3 marks:"))
total = m1+m2+m3
print("Total marks:", total)
average = total/3
print("Average marks:", average)
if average >= 90:
    print("grade:A")
elif average >= 75:
    print("grade:B")
elif average >= 50:
    print("grade:c")
elif average >= 30:
    print("grade:D")
else:
    print("Fail")