def search_student(name, cursor, conn):
    try: 
        cursor.execute("SELECT * FROM students WHERE name = ?", (name, ))
        row = cursor.fetchone()
        print(row)
    
    except Exception as e:
        print(f"Error Deleting Student: {e}")