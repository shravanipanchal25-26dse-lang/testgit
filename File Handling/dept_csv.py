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

        '''INSERT_QUERY = """INSERT INTO Employees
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

        # update
        query = "UPDATE employees SET LastName = 'Sharma' where FirstName = 'Shreya'"
        cursor.execute(query)
        connection.commit()

        # delete
        parent_query = "Delete From employee_project where EmployeeID = 1 "
        cursor.execute(parent_query)
        connection.commit()

        query = "Delete From employees where FirstName = 'Rahul' "
        cursor.execute(query)
        connection.commit()

        # fetch all
        cursor.execute("SELECT * FROM departments")
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)

        query = "SELECT * FROM departments where location = 'Delhi'"
        cursor.execute(query)
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)

        #Order by FirstName
        query = "SELECT * FROM employees ORDER BY FirstName"
        cursor.execute(query)
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)

        # join      
        query = """SELECT E.EmployeeID, E.FirstName, E.LastName,P.ProjectName 
        FROM Employees E 
        JOIN Employee_Project EP 
        ON E.EmployeeID= EP.EmployeeID 
        JOIN Projects P ON EP.ProjectID=P.ProjectID"""
        cursor.execute(query)
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)  '''

        query = """ CREATE TABLE """     

except Error as e:
    print(f"Error occurred: {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
