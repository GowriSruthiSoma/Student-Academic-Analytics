import sqlite3

DB_NAME = "student_analytics.db"


def get_connection():
    """Helper to get a new DB connection."""
    return sqlite3.connect(DB_NAME)


def create_table():
    con = get_connection()
    cur = con.cursor()

    # create table only if it doesn't already exist
    cur.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            name      TEXT,
            dept      TEXT,
            py_marks  INTEGER,
            sql_marks INTEGER
        )
    """)

    con.commit()
    con.close()


def add_student(name, dept, py_marks, sql_marks):
    con = get_connection()
    cur = con.cursor()

    cur.execute(
        "INSERT INTO students (name, dept, py_marks, sql_marks) VALUES (?, ?, ?, ?)",
        (name, dept, py_marks, sql_marks)
    )

    con.commit()
    con.close()
    print(f"✅ Added student: {name}")


def show_toppers():
    con = get_connection()
    cur = con.cursor()

    print("\n--- Class Toppers (Total > 150) ---")

    # let SQL do the total calculation
    cur.execute("""
        SELECT 
            name,
            dept,
            py_marks + sql_marks AS total
        FROM students
        WHERE (py_marks + sql_marks) > 150
        ORDER BY total DESC
    """)

    rows = cur.fetchall()

    if not rows:
        print("No toppers found yet.")
    else:
        for name, dept, total in rows:
            print(f"Name: {name} | Dept: {dept} | Total: {total}")

    con.close()


def filter_dept(dept_name):
    con = get_connection()
    cur = con.cursor()

    print(f"\n--- Students in {dept_name} Department ---")

    cur.execute("SELECT name, dept, py_marks, sql_marks FROM students WHERE dept = ?", (dept_name,))
    rows = cur.fetchall()

    if not rows:
        print("No students in this department (yet).")
    else:
        for row in rows:
            name, dept, py_marks, sql_marks = row
            print(f"{name} | {dept} | Python: {py_marks} | SQL: {sql_marks}")

    con.close()


if __name__ == "__main__":
    # 1. setup table
    create_table()

    # 2. add some sample students (run once; comment out later if not needed)
    add_student("Sruthi Soma", "ECE", 85, 91)
    add_student("Rahul K", "CSE", 70, 65)
    add_student("Priya M", "ECE", 92, 88)

    # 3. try out the functions
    filter_dept("ECE")
    show_toppers()
