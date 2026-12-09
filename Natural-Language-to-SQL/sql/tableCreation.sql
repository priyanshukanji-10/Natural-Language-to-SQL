
-- =====================================
-- 1. DEPARTMENTS TABLE
-- =====================================

CREATE TABLE IF NOT EXISTS departments (
    department_id SERIAL PRIMARY KEY,
    department_name VARCHAR(100) UNIQUE NOT NULL,
    location VARCHAR(100)
);


-- =====================================
-- 2. STUDENTS TABLE
-- =====================================

CREATE TABLE IF NOT EXISTS students (
    student_id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    gender VARCHAR(10),
    age INTEGER CHECK (age > 0),
    department_id INTEGER REFERENCES departments(department_id)
);


-- =====================================
-- 3. COURSES TABLE
-- =====================================

CREATE TABLE IF NOT EXISTS courses (
    course_id SERIAL PRIMARY KEY,
    course_name VARCHAR(100) NOT NULL,
    course_code VARCHAR(20) UNIQUE NOT NULL,
    credits INTEGER CHECK (credits > 0),
    department_id INTEGER REFERENCES departments(department_id)
);


-- =====================================
-- 4. ENROLLMENTS TABLE
-- =====================================

CREATE TABLE IF NOT EXISTS enrollments (
    enrollment_id SERIAL PRIMARY KEY,
    student_id INTEGER REFERENCES students(student_id),
    course_id INTEGER REFERENCES courses(course_id),
    semester VARCHAR(20),
    marks NUMERIC(5,2) CHECK (marks BETWEEN 0 AND 100),
    grade VARCHAR(2),

    UNIQUE(student_id, course_id, semester)
);


-- =====================================
-- INSERT DEPARTMENTS
-- =====================================

INSERT INTO departments
(department_id, department_name, location)
VALUES
(1, 'Information Technology', 'Block A'),
(2, 'Computer Science', 'Block B'),
(3, 'Electronics', 'Block C'),
(4, 'Mechanical', 'Block D')
ON CONFLICT DO NOTHING;


-- =====================================
-- INSERT STUDENTS
-- =====================================

INSERT INTO students
(student_id, name, email, gender, age, department_id)
VALUES
(1, 'Rahul Sharma', 'rahul@gmail.com', 'Male', 21, 1),
(2, 'Priya Das', 'priya@gmail.com', 'Female', 20, 1),
(3, 'Amit Roy', 'amit@gmail.com', 'Male', 22, 2),
(4, 'Sneha Ghosh', 'sneha@gmail.com', 'Female', 21, 2),
(5, 'Arjun Sen', 'arjun@gmail.com', 'Male', 23, 3),
(6, 'Riya Dutta', 'riya@gmail.com', 'Female', 20, 3),
(7, 'Sourav Paul', 'sourav@gmail.com', 'Male', 22, 4),
(8, 'Ananya Bose', 'ananya@gmail.com', 'Female', 21, 1),
(9, 'Karan Singh', 'karan@gmail.com', 'Male', 22, 2),
(10, 'Megha Roy', 'megha@gmail.com', 'Female', 20, 4)
ON CONFLICT DO NOTHING;


-- =====================================
-- INSERT COURSES
-- =====================================

INSERT INTO courses
(course_id, course_name, course_code, credits, department_id)
VALUES
(1, 'Database Management Systems', 'IT301', 4, 1),
(2, 'Artificial Intelligence', 'IT302', 4, 1),
(3, 'Data Structures', 'CS301', 4, 2),
(4, 'Computer Networks', 'CS302', 3, 2),
(5, 'Digital Electronics', 'EC301', 4, 3),
(6, 'Thermodynamics', 'ME301', 3, 4)
ON CONFLICT DO NOTHING;


-- =====================================
-- INSERT ENROLLMENTS AND MARKS
-- =====================================

INSERT INTO enrollments
(enrollment_id, student_id, course_id, semester, marks, grade)
VALUES
(1, 1, 1, 'Semester 5', 85, 'A'),
(2, 1, 2, 'Semester 5', 91, 'A+'),
(3, 2, 1, 'Semester 5', 78, 'B+'),
(4, 2, 2, 'Semester 5', 88, 'A'),
(5, 3, 3, 'Semester 5', 92, 'A+'),
(6, 3, 4, 'Semester 5', 81, 'A'),
(7, 4, 3, 'Semester 5', 95, 'A+'),
(8, 4, 4, 'Semester 5', 89, 'A'),
(9, 5, 5, 'Semester 5', 76, 'B+'),
(10, 6, 5, 'Semester 5', 84, 'A'),
(11, 7, 6, 'Semester 5', 69, 'B'),
(12, 8, 1, 'Semester 5', 94, 'A+'),
(13, 8, 2, 'Semester 5', 87, 'A'),
(14, 9, 3, 'Semester 5', 73, 'B'),
(15, 10, 6, 'Semester 5', 90, 'A+')
ON CONFLICT DO NOTHING;


-- =====================================
-- RESET IDENTITY SEQUENCES
-- =====================================

SELECT setval(
    pg_get_serial_sequence('departments', 'department_id'),
    (SELECT MAX(department_id) FROM departments)
);

SELECT setval(
    pg_get_serial_sequence('students', 'student_id'),
    (SELECT MAX(student_id) FROM students)
);

SELECT setval(
    pg_get_serial_sequence('courses', 'course_id'),
    (SELECT MAX(course_id) FROM courses)
);

SELECT setval(
    pg_get_serial_sequence('enrollments', 'enrollment_id'),
    (SELECT MAX(enrollment_id) FROM enrollments)
);
SELECT
    s.name,
    d.department_name,
    c.course_name,
    e.marks,
    e.grade
FROM students s
JOIN departments d
    ON s.department_id = d.department_id
JOIN enrollments e
    ON s.student_id = e.student_id
JOIN courses c
    ON e.course_id = c.course_id;
