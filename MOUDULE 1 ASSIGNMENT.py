def calculate_average(marks):
    return round(sum(marks) / len(marks), 2)


def get_grade(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"


# Main program
while True:
    values = input("Enter marks for 5 subjects: ").split()

    # Check that there are exactly 5 marks
    if len(values) != 5:
        print("Please enter exactly 5 marks.")
        continue

    marks = []
    try:
        for value in values:
            mark = float(value)          # check that it is a number
            if 0 <= mark <= 100:         # check the range
                marks.append(mark)
    except ValueError:
        print("Please enter numbers only.")
        continue
    if len(marks) == 5:
        break

    print("Marks must be between 0 and 100.")

average = calculate_average(marks)
grade = get_grade(average)

print("Average Marks:", average)
print("Grade:", grade)

