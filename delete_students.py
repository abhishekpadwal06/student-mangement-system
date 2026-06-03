def delete_student(name, cursor, conn):
    try: 
        cursor.execute(" DELETE FROM students WHERE name = ?", (name,))
        conn.commit()

        return ("Student Data Deleted Successfully!")
    
    except Exception as e:
        print(f"Error Deleting Student: {e}")