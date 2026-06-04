import pyodbc

# SQL Server Connection
conn = pyodbc.connect(
    'DRIVER={SQL Server};'
    'SERVER=DESKTOP-FF7MQHC\SQLEXPRESS;'
    'DATABASE=school1;'
    'Trusted_Connection=yes;'
)
print("connected")

cur = conn.cursor()


# Create table
cur.execute("""
IF NOT EXISTS (
    SELECT * FROM sysobjects 
    WHERE name='student' AND xtype='U'
)
CREATE TABLE student(
    id INT PRIMARY KEY,
    name VARCHAR(50),
    marks INT
)
""")

conn.commit()

# Add student
def add_student():
    id = int(input("Enter ID: "))
    name = input("Enter Name: ")
    marks = int(input("Enter Marks: "))

    cur.execute(
        "INSERT INTO student VALUES (?, ?, ?)",
        (id, name, marks)
    )

    conn.commit()
    print("Student Added Successfully")

# View students
def view_students():
    cur.execute("SELECT * FROM student")

    data = cur.fetchall()

    print("\nStudent Records")
    for row in data:
        print(row)

# Update student
def update_student():
    id = int(input("Enter Student ID: "))
    marks = int(input("Enter New Marks: "))

    cur.execute(
        "UPDATE student SET marks=? WHERE id=?",
        (marks, id)
    )

    conn.commit()
    print("Record Updated")

# Delete student
def delete_student():
    id = int(input("Enter Student ID: "))

    cur.execute(
        "DELETE FROM student WHERE id=?",
        (id,)
    )

    conn.commit()
    print("Record Deleted")

# Main Menu
while True:

    print("""
1.add
2.view
3.update
4.delet
5.eixt
""")

    choice = int(input("Enter Choice: "))

    if choice == 1:
        add_student()

    elif choice == 2:
        view_students()

    elif choice == 3:
        update_student()

    elif choice == 4:
        delete_student()

    elif choice == 5:
        print("Thank You")
        break

    else:
        print("Invalid Choice")

conn.close()
