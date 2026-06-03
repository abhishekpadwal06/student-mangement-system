def view_student(cursor, conn):
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()
    for r in rows:
        print(r)