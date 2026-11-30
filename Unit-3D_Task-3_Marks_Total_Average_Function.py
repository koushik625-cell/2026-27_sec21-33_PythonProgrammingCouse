def calculate(m1, m2, m3):
    total = m1 + m2 + m3
    average = total / 3
    return total, average

a = int(input("Enter subject 1 marks: "))
b = int(input("Enter subject 2 marks: "))
c = int(input("Enter subject 3 marks: "))

total, avg = calculate(a, b, c)

print("Total Marks:", total)
print("Average Marks:", avg)