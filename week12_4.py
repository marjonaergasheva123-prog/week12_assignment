def process_exam_scores(filename):
    subject_totals = {}
    failing_students = []
    try:
        with open(filename, "r") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) < 4:
                    continue
                name, subject, score1, score2 = parts
                try:
                    p1 = float(score1)
                    p2 = float(score2)
                    total_score = p1 + p2
                    if subject in subject_totals:
                        subject_totals[subject] += total_score
                    else:
                        subject_totals[subject] = total_score
                    if total_score < 100:
                        failing_students.append((name, total_score))
                except ValueError:
                    print(f"Skipping invalid data for {name}: {score1}, {score2}")
    except FileNotFoundError:
        print(f"Error: The file '{filename}' was not found.")

    return subject_totals, failing_students

def save_grade_report(subject_totals, failing_students):
    with open("grade_report.txt", "w") as file:
        file.write("SUBJECT TOTAL POINTS\n")
        file.write("--------------------\n")
        for subject, total in subject_totals.items():
            file.write(f"{subject}: {total:.2f}\n")
        file.write("\n")
        file.write("AT RISK STUDENTS (< 100 pts)\n")
        file.write('----------------------------\n')
        for name, score in failing_students:
            file.write(f"{name}: ({score:.2f}) pts \n")

totals, failing = process_exam_scores('exam_scores.txt')
if totals or failing:
    save_grade_report(totals, failing)
    print("Report generated successfully as 'grade_report.txt'.")