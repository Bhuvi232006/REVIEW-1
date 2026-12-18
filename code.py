
import csv

with open("students.csv", "r") as f:
    reader = csv.reader(f)

    with open("passed.csv", "w", newline="") as out:
        writer = csv.writer(out)

        for row in reader:
            if row[1] == "marks":
                writer.writerow(row)
            elif int(row[1]) > 60:
                print(row)
                writer.writerow(row)