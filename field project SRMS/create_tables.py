import mysql.connector

def create_tables():
    # Connect to MySQL
    con = mysql.connector.connect(
        host="localhost",
        user="root",      # XAMPP default user
        password="",      # XAMPP default password is blank
        database="rms"
    )
    cur = con.cursor()

    # ----- Create Tables with Foreign Keys -----
    cur.execute("""
        CREATE TABLE IF NOT EXISTS course(
            cid INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            duration VARCHAR(50),
            charges DECIMAL(10,2),
            description TEXT
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS student(
            roll INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100) NOT NULL,
            email VARCHAR(100),
            gender VARCHAR(10),
            dob DATE,
            contact VARCHAR(15),
            admission DATE,
            course_id INT,
            state VARCHAR(50),
            city VARCHAR(50),
            pin VARCHAR(10),
            address TEXT,
            FOREIGN KEY (course_id) REFERENCES course(cid) ON DELETE CASCADE
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS result(
            rid INT AUTO_INCREMENT PRIMARY KEY,
            roll INT,
            course_id INT,
            marks_obtained INT,
            full_marks INT,
            percentage DECIMAL(5,2),
            FOREIGN KEY (roll) REFERENCES student(roll) ON DELETE CASCADE,
            FOREIGN KEY (course_id) REFERENCES course(cid) ON DELETE CASCADE
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS employee(
            eid INT AUTO_INCREMENT PRIMARY KEY,
            f_name VARCHAR(50),
            l_name VARCHAR(50),
            contact VARCHAR(20),
            email VARCHAR(100),
            question VARCHAR(100),
            answer VARCHAR(100),
            password VARCHAR(100)
        )
    """)

    con.commit()
    print("Tables Created Successfully with Foreign Keys!")

    # Close connection
    cur.close()
    con.close()

# Run setup
create_tables()
