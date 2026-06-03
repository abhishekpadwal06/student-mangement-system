def update_student(name, field, new_value, cursor, conn):
    try:
        # Cannot use traditional '?' method because we cannot use placeholder for column name!
        query = f"""
            UPDATE students
            SET {field} = ?         
            WHERE name = ?
        """
        cursor.execute(query, (new_value, name))        
        conn.commit()

        return("Student Data Updated Successfully!")

    except Exception as e:
        print(f"Error updating Student: {e}")