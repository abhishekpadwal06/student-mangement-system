def add_student(id, name, branch, div, roll, cgpa, cursor, conn):
    try: 
        cursor.execute(f"""INSERT INTO students (id, name, branch, div, roll, cgpa) 
                        VALUES (?, ?, ?, ?, ?, ?)""", (id, name, branch, div, roll, cgpa))
        conn.commit()

        id = int(id) + 1
        with open("stud_id_count.txt", "r+") as f:
            f.write(str(id))

        return("Student Added Successfully!")
    
    except Exception as e:
        return f"Error adding Student: {e}"