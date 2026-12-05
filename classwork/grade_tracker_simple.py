# Grade calculator and GPA tracker


def read_number(message, low, high):
    while True:
        try:
            number = float(input(message))
            if low <= number <= high:
                return number
            else:
                print("Number is outside the allowed range.")
        except ValueError:
            print("Enter a number.")


def read_integer(message, low, high):
    while True:
        try:
            number = int(input(message))
            if low <= number <= high:
                return number
            else:
                print("Choose one of the listed numbers.")
        except ValueError:
            print("Enter a whole number.")


def read_name():
    while True:
        name = input("Course name: ").strip()
        if 1 <= len(name) <= 40:
            return name
        else:
            print("Use 1 to 40 characters.")


def letter_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def grade_points(letter):
    if letter == "A":
        return 4
    elif letter == "B":
        return 3
    elif letter == "C":
        return 2
    elif letter == "D":
        return 1
    else:
        return 0


def add_course(courses):
    name = read_name()
    credits = read_number("Credits from 0.5 to 6: ", 0.5, 6)
    score = read_number("Grade from 0 to 100: ", 0, 100)

    course = {"name": name, "credits": credits, "score": score}
    courses.append(course)


def display_courses(courses):
    if len(courses) == 0:
        print("No courses yet.")
    else:
        for i in range(len(courses)):
            course = courses[i]
            letter = letter_grade(course["score"])
            print(i + 1, course["name"])
            print("Credits:", course["credits"])
            print("Grade:", course["score"], letter)


def choose_course(courses):
    if len(courses) == 0:
        print("No courses yet.")
        return None

    display_courses(courses)
    number = read_integer("Course number: ", 1, len(courses))
    return number - 1


def edit_course(courses):
    i = choose_course(courses)
    if i is None:
        return

    name = read_name()
    credits = read_number("Credits from 0.5 to 6: ", 0.5, 6)
    score = read_number("Grade from 0 to 100: ", 0, 100)
    courses[i] = {"name": name, "credits": credits, "score": score}


def remove_course(courses):
    i = choose_course(courses)
    if i is None:
        return

    answer = input("Remove this course? Type yes: ").strip().lower()
    if answer == "yes":
        courses.pop(i)


def calculate_gpa(courses):
    if len(courses) == 0:
        return None

    credits = 0
    total = 0
    for course in courses:
        letter = letter_grade(course["score"])
        points = grade_points(letter)
        credits = credits + course["credits"]
        total = total + points * course["credits"]

    return total / credits


def show_summary(courses):
    gpa = calculate_gpa(courses)
    if gpa is None:
        print("No courses yet.")
    else:
        display_courses(courses)
        credits = 0
        for course in courses:
            credits = credits + course["credits"]
        print("Total credits:", credits)
        print("GPA:", round(gpa, 2))


def required_final_score(current, target, weight):
    weight = weight / 100
    needed = (target - current * (1 - weight)) / weight
    return needed


def final_exam_planner():
    print("Use your current grade without the final exam.")
    current = read_number("Current grade from 0 to 100: ", 0, 100)
    target = read_number("Wanted grade from 0 to 100: ", 0, 100)
    weight = read_number("Final exam weight from 1 to 100: ", 1, 100)

    needed = required_final_score(current, target, weight)
    print("Final score needed:", round(needed, 2))
    if needed > 100:
        print("You would need more than 100 percent.")
    elif needed <= 0:
        print("Even a zero on the final would meet your goal.")


def show_help():
    print("A is 90 or higher. B is 80 to below 90.")
    print("C is 70 to below 80. D is 60 to below 70.")
    print("F is below 60.")
    print("GPA points are A = 4, B = 3, C = 2, D = 1, F = 0.")
    print("This is a sample scale. Your class may use another one.")
    print("Course entries are lost when you close the program.")


def main():
    courses = []
    choice = 0

    while choice != 8:
        print()
        print("1. Add course")
        print("2. View courses")
        print("3. Edit course")
        print("4. Remove course")
        print("5. GPA summary")
        print("6. Final exam planner")
        print("7. Help")
        print("8. Exit")
        choice = read_integer("Choose: ", 1, 8)

        if choice == 1:
            add_course(courses)
        elif choice == 2:
            display_courses(courses)
        elif choice == 3:
            edit_course(courses)
        elif choice == 4:
            remove_course(courses)
        elif choice == 5:
            show_summary(courses)
        elif choice == 6:
            final_exam_planner()
        elif choice == 7:
            show_help()


if __name__ == "__main__":
    main()
