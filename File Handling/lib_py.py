# DAY 10
# MySQL connection
import mysql.connector
from mysql.connector import Error


try:
    connection = mysql.connector.connect(
        host='localhost',
        user='root1',
        password='root@123'   
    )

    if connection.is_connected():
        cursor = connection.cursor()

        '''
        # create DB
        cursor.execute("CREATE DATABASE IF NOT EXISTS LibraryDB")
        print("Database created successfully")
        '''
        
        # Connect database
        connection.database = "LibraryDB"
                
        '''
        # create table - Books
        query = """CREATE TABLE IF NOT EXISTS Books(
        BookID INT AUTO_INCREMENT PRIMARY KEY,
        Title VARCHAR(50) NOT NULL,
        Author VARCHAR(50) NOT NULL,
        Publication INT,
        Price FLOAT
        )"""
        cursor.execute(query)
        connection.commit()
        
        # create table - Students
        query = """CREATE TABLE IF NOT EXISTS Students(
        first_name VARCHAR(50) NOT NULL,
        last_name VARCHAR(50) NOT NULL,
        email VARCHAR(100) UNIQUE NOT NULL,
        date_of_birth DATE,
        branch VARCHAR(50)
        )"""
        cursor.execute(query)
        connection.commit()
        
        # insert query
        insert_query = """INSERT INTO Books(Title, Author, Publication, Price) VALUES(%s, %s, %s, %s)"""
        values = ("The Dark Knight", "Tom Cruise", 2020, 500)
        cursor.execute(insert_query, values)
        connection.commit()
        print("Values inserted successfully")
        

        # Drop Table
        cursor.execute("DROP TABLE IF EXISTS Books")
        print("Table dropped successfully")
        cursor.execute("DROP TABLE IF EXISTS Students")
        print("Table dropped successfully")
        '''

        # Drop Database
        cursor.execute("DROP DATABASE IF EXISTS LibraryDB")
        print("Database dropped successfully")

except Error as e:
    print(f"Error occurred: {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()