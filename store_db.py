import sqlite3
import os

def store_portfolio_data():
    db_path = os.path.join('instance', 'meapi.db')
    if not os.path.exists(db_path):
        print("❌ Database not found at instance/meapi.db")
        return

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    print("🗄️ Storing data into existing database...")

    try:
        cursor.execute("DELETE FROM achievement")
        cursor.execute("DELETE FROM education")
        cursor.execute("DELETE FROM experience")
        cursor.execute("DELETE FROM project")
        cursor.execute("DELETE FROM skill")
        cursor.execute("DELETE FROM profile")
        conn.commit()

        cursor.execute("""
        INSERT INTO profile (name, email, phone, location, linkedin, summary, profile_image) VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            'Sarthak Rekhi',
            'sarthakrekhi@hotmail.com',
            '+91 96500 18607',
            'Faridabad',
            'https://www.linkedin.com/in/sarthakrekhi',
            'Results-driven Python Developer skilled in backend development, database optimization, and web application design...',
            'images/profile-photo.jpg'
        ))

        skills_data = [
            ('Python', 5), ('Flask', 5), ('Django', 4), ('JavaScript', 4),
            ('HTML', 5), ('CSS', 4), ('OOP (Python)', 5), ('OOP (Java)', 4),
            ('MySQL', 5), ('SQL Optimization', 5), ('Pandas', 5),
            ('Database Design', 4), ('Git', 4), ('Debugging', 5),
            ('Backend Development', 5), ('API Development', 4),
            ('Web Application Design', 5), ('Machine Learning', 3),
            ('Web Scraping', 4), ('BeautifulSoup', 4), ('Data Analysis', 4),
            ('Microsoft Office 365', 4), ('Google Docs', 4), ('MS Excel', 4),
            ('Problem-Solving', 5), ('Workflow Automation', 5), ('System Architecture', 4)
        ]
        cursor.executemany("INSERT INTO skill (name, level) VALUES (?, ?)", skills_data)

        projects_data = [
            ('Employee Access Tracker', 'Comprehensive secure employee access system featuring advanced Data Interpretation and Analysis capabilities...', 'Python, Flask, SQL, HTML, CSS, JavaScript, MS Excel, Pandas', 'Python'),
            ('Locate-Wise', 'Intelligent office location optimization system using Django and Machine Learning with advanced web scraping...', 'Python, Django, Machine Learning, BeautifulSoup (Web Scraping), MS Excel, SQL', 'Django')
        ]
        cursor.executemany("INSERT INTO project (title, description, tools_used, skill) VALUES (?, ?, ?, ?)", projects_data)

        experience_data = [
            ('Python Developer Intern', 'Coforge Ltd.', 'Jul 2024 – Aug 2024', '• Automated migration...\n• Developed Flask backend...\n• Optimized SQL queries...\n• Built shift-allocation algorithm...'),
            ('Software Developer Intern', 'Speak 2 University', 'May 2024 – Jun 2024', '• Resolved front-end issues, improved UI/UX using HTML, CSS, JavaScript...')
        ]
        cursor.executemany("INSERT INTO experience (title, company, duration, description) VALUES (?, ?, ?, ?)", experience_data)

        education_data = [
            ('B.Tech in Information Technology', 'Manipal University Jaipur', '2022 – 2026', 'CGPA: 8.24'),
            ('Class 12 (CBSE)', 'Manav Rachna International School, Noida', '2022', 'Score: 77.6%')
        ]
        cursor.executemany("INSERT INTO education (degree, institution, year, score) VALUES (?, ?, ?, ?)", education_data)

        achievements_data = [
            ('DSA using Java', 'Completed Data Structures and Algorithms course using Java', 'NPTEL'),
            ('Technology Job Simulation', 'Completed technology job simulation program', 'Deloitte Australia (via Forage)'),
            ('Information Theory', 'Completed advanced course on Information Theory principles', 'Coursera'),
            ("Dean's List Recognition", "Achieved Dean's List in 5th semester with GPA: 9.05", 'Manipal University Jaipur')
        ]
        cursor.executemany("INSERT INTO achievement (title, description, issuer) VALUES (?, ?, ?)", achievements_data)

        conn.commit()
        print("🎉 Data stored successfully!")

    except sqlite3.Error as e:
        print(f"❌ Database error: {e}")
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    store_portfolio_data()
