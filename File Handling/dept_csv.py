'''
import csv
import mysql.connector
from mysql.connector import Error

# Reading CSV file
file_path = "D:/Userss/shravani/COLLEGE/Saraswati/Python/py/testgit/File Handling/departments.csv"

with open(file_path, mode="r", newline="", encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        print(row)'''

# MySQL connection
import mysql.connector
from mysql.connector import Error


try:
    connection = mysql.connector.connect(
        host='localhost',
        database='employeedb',
        user='root1',
        password='root@123'   
    )

    if connection.is_connected():
        cursor = connection.cursor()

        INSERT_QUERY = """INSERT INTO Employees
(FirstName, LastName, Email, Salary, Gender, DepartmentID)
VALUES (%s, %s, %s, %s, %s, %s)"""
        data_to_insert = ('Shreya', 'Amre', 'Shreya@gmail.com', 80000, 'F', 2)
           
        cursor.execute(INSERT_QUERY, data_to_insert)
        connection.commit()
        
        
        INSERT_QUERY = """INSERT INTO Employees
(FirstName, LastName, Email, Salary, Gender, DepartmentID)
VALUES (%s, %s, %s, %s, %s, %s)"""
        data_to_insert = [
            ('Rahul', 'Sharma', 'Aahul@gmail.com', 70000, 'M', 1),
            ('Vriya', 'Verma', 'Vriya@gmail.com', 60000, 'F', 2),
            ('Omit', 'Patel', 'Omit@gmail.com', 55000, 'M', 3)
        ]
        cursor.executemany(INSERT_QUERY, data_to_insert)
        connection.commit()


except Error as e:
    print(f"Error occurred: {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
