even_count = 0
odd_count = 0

while True:
    num = int(input("Enter a number (0 to stop): "))

    if num == 0:
        break
    elif num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print("Even numbers entered:", even_count)
print("Odd numbers entered:", odd_count)

#________________________________________________________________________________
blocks = int(input("Enter number of blocks: "))

layers = 0
used_blocks = 0

while used_blocks + (layers + 1) <= blocks:
    layers += 1
    used_blocks += layers

print("Number of layers:", layers)
#_________________________________________________________________________________
student_names = []
student_grades = []

while True:
    name = input("Enter student name (or type 'done' to finish): ")

    if name.lower() == "done":
        break

    grade = float(input("Enter student grade: "))

    student_names.append(name)
    student_grades.append(grade)

print("\nAll Student Names:")
for name in student_names:
    print(name)

print("\nAll Grades:")
for grade in student_grades:
    print(grade)

print("\nStudents with Their Grades:")
for i in range(len(student_names)):
    print(student_names[i], "-", student_grades[i])

# Optional: Sorting
ascending = sorted(student_grades)
descending = sorted(student_grades, reverse=True)

print("\nGrades in Ascending Order:", ascending)
print("Grades in Descending Order:", descending)

#_______________________________________________________________________________________

word = input("Enter a word: ")

word = word.upper()
vowels = "AEIOU"

result = ""

for letter in word:
    if letter not in vowels:
        result += letter

print(result)
