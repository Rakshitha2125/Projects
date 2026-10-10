
student_name = input("Enter student name: ")

mark1 = int(input("Enter first subject mark: "))
mark2 = int(input("Enter second subject mark: "))
mark3 = int(input("Enter third subject mark: "))

total = mark1 + mark2 + mark3
average = total / 3

print("\n--- Student Report ---")
print("Name:", student_name)
print("Total Marks:", total)
print("Average:", round(average, 2))
