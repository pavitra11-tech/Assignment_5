#Task 1: Create a Dictionary of Student Marks
student_details = {
    "Alice": 85,
    "Bob": 78,
    "Charlie": 92
}
students_name = input("Enter the student's name: ").title()

if students_name in student_details:
    marks = student_details.get(students_name)
    print(f"{students_name}'s marks {marks}")
else:
    print("student not found")

#Task 2: Demonstrate List Slicing

Original_list = []
for i in range(1,11):
    Original_list.append(i)
print(f"Original list: {Original_list}")
five_elements = Original_list[0:5]
print(f"Extracted first five elements: ",five_elements)
five_elements.reverse()
print(f"Reversed extracted elements: ", five_elements)
