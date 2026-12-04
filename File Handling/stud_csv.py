# DAY 9
# MySQL connection
import mysql.connector
from mysql.connector import Error


try:
    connection = mysql.connector.connect(
        host='localhost',
        database='StudentManagement',
        user='root1',
        password='root@123'   
    )

    if connection.is_connected():
        cursor = connection.cursor()

        '''    
        #insert query
        INSERT_QUERY = """INSERT INTO Students
            (first_name, last_name, email, date_of_birth, major)
            VALUES (%s, %s, %s, %s, %s)"""
        data_to_insert = ('Shreya', 'Amre', 'Shreya@gmail.com', '2001-04-27', 'Computer Science')
                       
        cursor.execute(INSERT_QUERY, data_to_insert)
        connection.commit()            
            

            #insert multiple query
        INSERT_QUERY = """INSERT INTO Students
            (first_name, last_name, email, date_of_birth, major)
            VALUES (%s, %s, %s, %s, %s)"""
            
        data_to_insert = [
            ('Rahul', 'Sharma', 'Aahul@gmail.com', '2000-01-01',  'Computer Science'),
            ('Vriya', 'Verma', 'Vriya@gmail.com', '1999-11-09',  'Computer Science'),
            ('Omit', 'Patel', 'Omit@gmail.com', '2002-09-20', 'Computer Science')
        ]
                       
        cursor.executemany(INSERT_QUERY, data_to_insert)
        connection.commit()   
        '''
        
        # update
        query = "UPDATE Students SET last_name = 'Sharma' where first_name = 'Shreya'"
        cursor.execute(query)
        connection.commit()

        # delete
        parent_query = "Delete From employee_project where EmployeeID = 1 "
        cursor.execute(parent_query)
        connection.commit()

        query = "Delete From employees where FirstName = 'Rahul' "
        cursor.execute(query)
        connection.commit()
               



            
except Error as e:
    print(f"Error occurred: {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()