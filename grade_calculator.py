# Student Grade Calculator
# Week 2 Project
# Created by: Prem Balu Nale

def calculate_grade(avg):
    if avg >= 90:
        return "A", "Excellent"
    elif avg >= 80:
        return "B", "Very Good"
    elif avg >= 70:
        return "C", "Good"
    elif avg >= 60:
        return "D", "Needs Improvement"
    else:
        return "F", "Failed"

def get_marks(subject):
    while True:
        try:
            marks = float(input(f"Enter {subject} marks (0-100): "))
            if 0 <= marks <= 100:
                return marks
            else:
                print("Marks must be between 0 and 100")
        except ValueError:
            print("Please enter numbers only")

def main():
    print("\nSTUDENT GRADE CALCULATOR")
    print("------------------------")

    while True:
        try:
            total_students = int(input("Enter number of students: "))
            if total_students > 0:
                break
            else:
                print("Enter a positive number")
        except ValueError:
            print("Invalid input")

    names = []
    results = []

    for i in range(total_students):
        print(f"\nStudent {i+1}")

        name = input("Enter student name: ")
        names.append(name)

        math = get_marks("Math")
        science = get_marks("Science")
        english = get_marks("English")

        average = (math + science + english) / 3
        grade, comment = calculate_grade(average)

        results.append([average, grade, comment])

    print("\nRESULTS")
    print("Name | Average | Grade | Comment")
    print("--------------------------------")

    for i in range(total_students):
        print(f"{names[i]} | {results[i][0]:.1f} | {results[i][1]} | {results[i][2]}")

    averages = [r[0] for r in results]

    print("\nCLASS STATISTICS")
    print("---------------")
    print("Class Average:", round(sum(averages)/len(averages), 1))
    print("Highest Average:", max(averages))
    print("Lowest Average:", min(averages))

    save = input("\nSave results to file? (y/n): ")
    if save.lower() == 'y':
        with open("results_sample.txt", "w") as file:
            for i in range(total_students):
                file.write(f"{names[i]} - {results[i][0]:.1f} - {results[i][1]}\n")
        print("Results saved successfully!")

if __name__ == "__main__":
    main()
