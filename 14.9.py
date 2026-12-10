students = {}

while True:
    print("\n1 - Add student")
    print("2 - Add grade")
    print("3 - Report")
    print("0 - Exit")

    choice = input("Choose: ")

    if choice == "1":
        sid = input("Enter student ID: ")

        if sid in students:
            print("Duplicate ID!")
        else:
            name = input("Enter student name: ")

            if name == "":
                print("Name cannot be empty!")
            else:
                students[sid] = {
                    "name": name,
                    "scores": []
                }
                print("Student added!")

    elif choice == "2":
        sid = input("Enter student ID: ")

        if sid not in students:
            print("Unknown ID!")
        else:
            score = int(input("Enter grade (0-100): "))

            if score < 0 or score > 100:
                print("Invalid grade!")
            else:
                students[sid]["scores"].append(score)
                print("Grade added!")

    elif choice == "3":
        if len(students) == 0:
            print("No students")
        else:
            for sid, record in students.items():
                scores = record["scores"]

                if len(scores) == 0:
                    print(sid, record["name"], "No grades")
                else:
                    average = sum(scores) / len(scores)

                    print(sid, record["name"],
                          "Scores:", scores,
                          "Average:", round(average, 1))

    elif choice == "0":
        print("Goodbye!")
        break

    else:
        print("Unknown command!")