from app import app, db, Profile, Skill, Project, Experience, Education, Achievement

def run_seed():
    with app.app_context():
        Achievement.query.delete()
        Education.query.delete()
        Experience.query.delete()
        Project.query.delete()
        Skill.query.delete()
        Profile.query.delete()
        db.session.commit()

        profile = Profile(
            name="Sarthak Rekhi",
            email="sarthakrekhi@hotmail.com",
            phone="+91 96500 18607",
            location="Faridabad",
            linkedin="https://www.linkedin.com/in/sarthakrekhi",
            profile_image="images/profile-photo.jpg",
            summary=(
                "Results-driven Python Developer skilled in backend development, database optimization, "
                "and web application design. Adept at automating workflows, building scalable systems, "
                "and delivering intuitive interfaces using Python, Flask, MySQL, and front-end technologies. "
                "Currently pursuing B.Tech in Information Technology at Manipal University Jaipur with CGPA: 8.24."
            ),
        )
        db.session.add(profile)

        experiences = [
            Experience(
                title="Python Developer Intern",
                company="Coforge Ltd.",
                duration="Jul 2024 – Aug 2024",
                description=(
                    "• Automated migration of 1,000+ records from CSV to MySQL with Python and Pandas, ensuring accuracy and integrity.\n"
                    "• Developed Flask-based backend and responsive HTML/CSS portal for employee data management and scheduling.\n"
                    "• Optimized SQL queries and database schema, improving performance.\n"
                    "• Built shift-allocation algorithm and real-time attendance tracking, reducing manual workload."
                )
            ),
            Experience(
                title="Software Developer Intern",
                company="Speak 2 University",
                duration="May 2024 – Jun 2024",
                description=(
                    "• Resolved front-end issues, improved UI/UX, and enhanced portal functionality using HTML, CSS, JavaScript.\n"
                    "• Collaborated with team to refine features, improving user satisfaction."
                )
            ),
        ]
        db.session.add_all(experiences)

        education_records = [
            Education(degree="B.Tech in Information Technology", institution="Manipal University Jaipur", year="2022 – 2026", score="CGPA: 8.24"),
            Education(degree="Class 12 (CBSE)", institution="Manav Rachna International School, Noida", year="2022", score="Score: 77.6%"),
        ]
        db.session.add_all(education_records)

        achievements = [
            Achievement(title="DSA using Java", description="Completed comprehensive Data Structures and Algorithms course using Java programming language", issuer="NPTEL"),
            Achievement(title="Technology Job Simulation", description="Successfully completed technology job simulation program focusing on real-world tech scenarios", issuer="Deloitte Australia (via Forage)"),
            Achievement(title="Information Theory", description="Completed advanced course covering fundamental principles and applications of Information Theory", issuer="Coursera"),
            Achievement(title="Dean's List Recognition", description="Achieved Dean's List recognition in 5th semester with exceptional academic performance", issuer="Manipal University Jaipur (GPA: 9.05)"),
        ]
        db.session.add_all(achievements)

        skills = [
            ("Python", 5), ("Flask", 5), ("Django", 4), ("JavaScript", 4),
            ("HTML", 5), ("CSS", 4), ("OOP (Python)", 5), ("OOP (Java)", 4),
            ("MySQL", 5), ("SQL Optimization", 5), ("Pandas", 5),
            ("Database Design", 4), ("Git", 4), ("Debugging", 5),
            ("Backend Development", 5), ("API Development", 4),
            ("Web Application Design", 5), ("Machine Learning", 3),
            ("Web Scraping", 4), ("BeautifulSoup", 4), ("Data Analysis", 4),
            ("Microsoft Office 365", 4), ("Google Docs", 4), ("MS Excel", 4),
            ("Problem-Solving", 5), ("Workflow Automation", 5), ("System Architecture", 4),
        ]
        for name, level in skills:
            db.session.add(Skill(name=name, level=level))

        projects = [
            Project(
                title="Employee Access Tracker",
                description=(
                    "Comprehensive secure employee access system featuring advanced Data Interpretation and Analysis capabilities. "
                    "This project was developed during my internship at Coforge Ltd., where I successfully automated the migration "
                    "of over 1,000 employee records from CSV format to MySQL database using Python and Pandas, ensuring complete "
                    "data accuracy and integrity. The system features a robust Flask-based backend architecture coupled with a "
                    "responsive HTML/CSS frontend portal designed for efficient employee data management and scheduling operations. "
                    "Key innovations include a custom-built shift-allocation algorithm and real-time attendance tracking system "
                    "that significantly reduces manual administrative workload while improving operational efficiency."
                ),
                tools_used="Python, Flask, SQL, HTML, CSS, JavaScript, MS Excel, Pandas",
                skill="Python",
            ),
            Project(
                title="Locate-Wise",
                description=(
                    "Intelligent office location optimization system designed to identify optimal locations for opening or "
                    "relocating business offices through data-driven analysis. This sophisticated system utilizes a completely "
                    "self-built database created from scratch through advanced web scraping techniques using BeautifulSoup. "
                    "The project leverages Django framework as the backbone, integrated with Machine Learning algorithms for "
                    "comprehensive location analysis and strategic decision-making support. The system processes multiple "
                    "data points including demographics, infrastructure, competition analysis, and market trends to provide "
                    "actionable insights for strategic business location decisions, making it invaluable for companies looking "
                    "to expand or optimize their physical presence."
                ),
                tools_used="Python, Django, Machine Learning, BeautifulSoup (Web Scraping), MS Excel, SQL",
                skill="Django",
            ),
        ]
        db.session.add_all(projects)

        db.session.commit()
        print("🎉 SEED COMPLETED SUCCESSFULLY!")

if __name__ == "__main__":
    run_seed()
