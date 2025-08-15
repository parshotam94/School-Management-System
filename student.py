from db import get_connection

class Student:
    def new_admission(self, fname, lname, dob, sclass):
        conn = get_connection()
        cur = conn.cursor()
        sql = "INSERT INTO studentDetails(first_name, last_name, DOB, Class) VALUES(%s, %s, %s, %s)"
        cur.execute(sql, (fname, lname, dob, sclass))
        conn.commit()

        cur.execute("SELECT RollNo FROM studentDetails WHERE first_name=%s AND DOB=%s", (fname, dob))
        roll = cur.fetchone()[0]

        conn.close()
        return roll

    def get_student_detail(self, roll):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM studentDetails WHERE RollNo=%s", (roll,))
        result = cur.fetchone()
        conn.close()
        return result

    def cancel_admission(self, roll):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("DELETE FROM studentDetails WHERE RollNo=%s", (roll,))
        conn.commit()
        deleted = cur.rowcount
        conn.close()
        return deleted

    def get_all_students(self):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute("SELECT * FROM studentDetails")
        result = cur.fetchall()
        conn.close()
        return result

    def set_sign_up_details(self, fname, lname, email, password):
        conn = get_connection()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO sign_up(fname, lname, email, password) VALUES (%s, %s, %s, %s)",
            (fname, lname, email, password)
        )
        conn.commit()
        conn.close()

    def get_login_info(self, email):
        conn = get_connection()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM sign_up WHERE email=%s", (email,))
        user = cur.fetchone()
        conn.close()
        return user

    
