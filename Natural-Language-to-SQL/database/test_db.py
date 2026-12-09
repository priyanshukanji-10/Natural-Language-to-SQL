# database/test_db.py

from database.db_manager import get_connection


def display_results(title, cursor):
    print("\n" + "=" * 70)
    print(title)
    print("=" * 70)

    columns = [desc[0] for desc in cursor.description]

    print(" | ".join(columns))
    print("-" * 70)

    rows = cursor.fetchall()

    if not rows:
        print("No records found.")
        return

    for row in rows:
        print(" | ".join(str(value) for value in row))

    print(f"\nTotal records: {len(rows)}")


def test_database():

    connection = None

    try:
        connection = get_connection()
        cursor = connection.cursor()

        print("\nPostgreSQL connected successfully!")

        # TEST 1: Check available tables
        cursor.execute("""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_schema = 'public'
            AND table_type = 'BASE TABLE'
            ORDER BY table_name;
        """)

        display_results("TEST 1: DATABASE TABLES", cursor)

        # TEST 2: Students older than 21
        cursor.execute("""
            SELECT student_id, name, age
            FROM students
            WHERE age > 21
            ORDER BY student_id;
        """)

        display_results("TEST 2: STUDENTS OLDER THAN 21", cursor)

        # TEST 3: Students with department names
        cursor.execute("""
            SELECT
                s.name,
                s.age,
                d.department_name
            FROM students s
            JOIN departments d
                ON s.department_id = d.department_id
            ORDER BY s.student_id;
        """)

        display_results("TEST 3: STUDENTS WITH DEPARTMENTS", cursor)

        # TEST 4: Students enrolled in courses
        cursor.execute("""
            SELECT
                s.name,
                c.course_name,
                e.semester,
                e.marks,
                e.grade
            FROM students s
            JOIN enrollments e
                ON s.student_id = e.student_id
            JOIN courses c
                ON e.course_id = c.course_id
            ORDER BY e.enrollment_id;
        """)

        display_results("TEST 4: STUDENT COURSE ENROLLMENTS", cursor)

        # TEST 5: Students who scored more than 85
        cursor.execute("""
            SELECT
                s.name,
                c.course_name,
                e.marks,
                e.grade
            FROM students s
            JOIN enrollments e
                ON s.student_id = e.student_id
            JOIN courses c
                ON e.course_id = c.course_id
            WHERE e.marks > 85
            ORDER BY e.marks DESC;
        """)

        display_results("TEST 5: STUDENTS SCORING ABOVE 85", cursor)

        # TEST 6: Average marks for each course
        cursor.execute("""
            SELECT
                c.course_name,
                ROUND(AVG(e.marks), 2) AS average_marks
            FROM courses c
            JOIN enrollments e
                ON c.course_id = e.course_id
            GROUP BY c.course_id, c.course_name
            ORDER BY c.course_id;
        """)

        display_results("TEST 6: COURSE-WISE AVERAGE MARKS", cursor)

        cursor.close()

        print("\nAll database tests completed successfully!")

    except Exception as error:
        print("\nDatabase test failed!")
        print("Error:", error)

    finally:
        if connection:
            connection.close()
            print("\nPostgreSQL connection closed.")


if __name__ == "__main__":
    test_database()
