import csv



file_path = "D:/Userss/shravani/COLLEGE/Saraswati/Python/py/testgit/File Handling/departments.csv"

with open (file_path,mode="r", newline="", encoding="utf-8") as csvfile:
    data = csv.reader(csvfile, delimiter=",")
    for row in data:
        print(row)