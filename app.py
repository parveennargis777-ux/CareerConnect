import streamlit as st
import sqlite3
from datetime import datetime

# =====================================
# 1. PAGE SETTINGS
# =====================================

st.set_page_config(
    page_title="Career Connect AI",
    page_icon="CareerConnect Growth Emblem.webp",
    layout="wide"
)

# =====================================
# 2. DATABASE FUNCTIONS
# =====================================

def get_connection():
    return sqlite3.connect("career_connect.db")

def create_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                course TEXT,
                year TEXT,
                skills TEXT,
                interests TEXT
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                email TEXT,
                job_title TEXT,
                company TEXT,
                status TEXT,
                applied_date TEXT,
                UNIQUE(email, job_title, company)
            )
        """)

def get_student():
    email = st.session_state.get("email", "")

    if not email:
        return None

    with get_connection() as conn:
        return conn.execute(
            "SELECT * FROM students WHERE email = ?",
            (email,)
        ).fetchone()

create_database()

# =====================================
# 3. SAMPLE JOB DATA
# =====================================

jobs = [
    {
        "title": "Accounts Assistant Intern",
        "company": "ABC Finance",
        "skills": "Excel, Accounting, Tally",
        "location": "Delhi",
        "type": "Internship"
    },
    {
        "title": "GST Assistant",
        "company": "Tax Solutions",
        "skills": "GST, Accounting, Tally",
        "location": "Delhi",
        "type": "Full Time"
    },
    {
        "title": "Banking Operations Intern",
        "company": "Smart Banking",
        "skills": "Finance, Excel, Communication",
        "location": "Noida",
        "type": "Internship"
    },
    {
        "title": "Financial Data Analyst Intern",
        "company": "Data Finance",
        "skills": "Excel, Data Analysis, Power BI",
        "location": "Gurugram",
        "type": "Internship"
    },
    {
        "title": "Accounts Executive",
        "company": "Business Services",
        "skills": "Tally, GST, Accounting",
        "location": "Delhi",
        "type": "Full Time"
    }
]

# =====================================
# 4. SESSION SETTINGS
# =====================================

if "email" not in st.session_state:
    st.session_state.email = ""

# =====================================
# 5. HEADER
# =====================================
st.image("CareerConnect Growth Emblem.webp", width=180)
st.title("🎓 Career Connect AI")
st.subheader("Your Career, Your Future!")

st.write(
    "A smart platform connecting students "
    "with jobs, internships and career guidance."
)

st.divider()

# =====================================
# 6. SIDEBAR NAVIGATION
# =====================================

st.sidebar.title("🎓 Career Connect")

menu = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Student Registration",
        "Student Dashboard",
        "AI Career Guidance",
        "Jobs & Internships",
        "Resume Builder",
        "Application Tracking",
        "Admin Dashboard"
    ]
)

# =====================================
# 7. HOME PAGE
# =====================================

if menu == "Home":

    st.header("Welcome to Career Connect!")

    c1, c2, c3 = st.columns(3)

    c1.metric("Career Services", "6+")
    c2.metric("Sample Opportunities", len(jobs))
    c3.metric("Available Features", "8")

    st.info(
        "Register your student profile to explore "
        "career recommendations and opportunities."
    )

    st.subheader("Our Services")

    st.write("✅ Student Registration")
    st.write("✅ AI Career Recommendations")
    st.write("✅ Job and Internship Search")
    st.write("✅ Resume Builder")
    st.write("✅ Application Tracking")
    st.write("✅ Admin Dashboard")

# =====================================
# 8. STUDENT REGISTRATION
# =====================================

elif menu == "Student Registration":

    st.header("📝 Student Registration")

    with st.form("registration_form"):

        name = st.text_input("Full Name")
        email = st.text_input("Email Address")

        course = st.selectbox(
            "Course",
            [
                "B.Voc Accounting and Finance",
                "B.Com",
                "BBA",
                "BCA",
                "Other"
            ]
        )

        year = st.selectbox(
            "Academic Year",
            ["First Year", "Second Year", "Third Year"]
        )

        skills = st.text_input(
            "Your Skills",
            placeholder="Excel, Tally, GST, Accounting"
        )

        interests = st.text_input(
            "Career Interests",
            placeholder="Banking, Finance, Accounting"
        )

        submitted = st.form_submit_button(
            "Register Student"
        )

        if submitted:

            if not name.strip() or not email.strip():
                st.error("Please enter your name and email.")

            elif "@" not in email or "." not in email:
                st.error("Please enter a valid email address.")

            else:
                try:
                    with get_connection() as conn:

                        conn.execute("""
                            INSERT INTO students
                            (name, email, course, year, skills, interests)
                            VALUES (?, ?, ?, ?, ?, ?)
                        """, (
                            name.strip(),
                            email.strip().lower(),
                            course,
                            year,
                            skills,
                            interests
                        ))

                    st.session_state.email = email.strip().lower()

                    st.success("Registration successful!")
                    st.balloons()

                except sqlite3.IntegrityError:
                    st.error(
                        "This email is already registered. "
                        "Please use another email."
                    )

# =====================================
# 9. STUDENT DASHBOARD
# =====================================

elif menu == "Student Dashboard":

    st.header("📊 Student Dashboard")

    student = get_student()

    if student:

        st.success("Welcome, " + student[1] + "!")

        st.write("**Name:**", student[1])
        st.write("**Email:**", student[2])
        st.write("**Course:**", student[3])
        st.write("**Academic Year:**", student[4])
        st.write("**Skills:**", student[5])
        st.write("**Interests:**", student[6])

    else:
        st.warning("Please register your profile first.")

# =====================================
# 10. AI CAREER GUIDANCE
# =====================================

elif menu == "AI Career Guidance":

    st.header("🤖 AI Career Recommendation System")

    student = get_student()

    if student:

        skill_text = (student[5] or "").lower()
        interest_text = (student[6] or "").lower()

        st.write("**Your Skills:**", student[5])
        st.write("**Your Interests:**", student[6])

        careers = {
            "Accounts Assistant": [
                "accounting", "tally", "excel"
            ],
            "GST Executive": [
                "gst", "tax", "accounting"
            ],
            "Banking Executive": [
                "banking", "finance", "communication"
            ],
            "Financial Data Analyst": [
                "excel", "data analysis", "power bi"
            ],
            "Finance Intern": [
                "finance", "accounting", "excel"
            ]
        }

        results = []

        for career, required_skills in careers.items():

            score = sum(
                1 for skill in required_skills
                if skill in skill_text or skill in interest_text
            )

            results.append((career, score))

        results.sort(
            key=lambda item: item[1],
            reverse=True
        )

        st.subheader("Your Recommended Careers")

        for career, score in results:

            percentage = round(score / 3 * 100)

            st.write("### " + career)

            st.progress(percentage / 100)

            st.write(
                "Skill match score:",
                str(percentage) + "%"
            )

        st.info(
            "These are rule-based demonstration scores, "
            "not scientifically validated hiring probabilities."
        )

        st.subheader("Suggested Skills to Learn")

        st.write("• Advanced Excel")
        st.write("• Tally Prime")
        st.write("• GST Return Filing")
        st.write("• Power BI")
        st.write("• Communication Skills")

    else:
        st.warning("Please register your profile first.")

# =====================================
# 11. JOBS AND INTERNSHIPS
# =====================================

elif menu == "Jobs & Internships":

    st.header("💼 Jobs & Internship Opportunities")

    for index, job in enumerate(jobs):

        with st.container(border=True):

            st.subheader(job["title"])

            st.write("**Company:**", job["company"])
            st.write("**Skills:**", job["skills"])
            st.write("**Location:**", job["location"])
            st.write("**Type:**", job["type"])

            if st.button(
                "Apply Now",
                key=f"apply_{index}"
            ):

                student = get_student()

                if student:

                    try:
                        with get_connection() as conn:

                            conn.execute("""
                                INSERT INTO applications
                                (email, job_title, company,
                                 status, applied_date)
                                VALUES (?, ?, ?, ?, ?)
                            """, (
                                student[2],
                                job["title"],
                                job["company"],
                                "Applied",
                                datetime.now().strftime("%Y-%m-%d")
                            ))

                        st.success("Application recorded!")

                    except sqlite3.IntegrityError:
                        st.warning(
                            "You already applied for this job."
                        )

                else:
                    st.warning(
                        "Please register your profile before applying."
                    )

# =====================================
# 12. RESUME BUILDER
# =====================================

elif menu == "Resume Builder":

    st.header("📄 Student Resume Builder")

    student = get_student()

    if student:

        phone = st.text_input("Phone Number")

        education = st.text_area(
            "Education Details"
        )

        experience = st.text_area(
            "Experience / Projects",
            placeholder="College projects, internships, etc."
        )

        skills = st.text_area(
            "Skills",
            value=student[5] or ""
        )

        if st.button("Generate Resume"):

            resume = f"""
CAREER CONNECT - STUDENT RESUME

Name: {student[1]}
Email: {student[2]}
Phone: {phone}

EDUCATION
{student[3]}
{student[4]}
{education}

SKILLS
{skills}

CAREER INTERESTS
{student[6]}

PROJECTS / EXPERIENCE
{experience}
"""

            st.text_area(
                "Your Generated Resume",
                value=resume,
                height=350
            )

            st.download_button(
                "Download Resume",
                data=resume,
                file_name="My_Resume.txt",
                mime="text/plain"
            )

    else:
        st.warning("Please register your profile first.")

# =====================================
# 13. APPLICATION TRACKING
# =====================================

elif menu == "Application Tracking":

    st.header("📌 Application Tracking")

    student = get_student()

    if student:

        with get_connection() as conn:

            records = conn.execute("""
                SELECT job_title, company, status, applied_date
                FROM applications
                WHERE email = ?
            """, (student[2],)).fetchall()

        if records:

            for record in records:

                with st.container(border=True):

                    st.write("**Job:**", record[0])
                    st.write("**Company:**", record[1])
                    st.write("**Status:**", record[2])
                    st.write("**Applied Date:**", record[3])

        else:
            st.info("No applications found yet.")

    else:
        st.warning("Please register your profile first.")

# =====================================
# 14. ADMIN DASHBOARD
# =====================================

elif menu == "Admin Dashboard":

    st.header("📊 Admin Dashboard")

    with get_connection() as conn:

        student_count = conn.execute(
            "SELECT COUNT(*) FROM students"
        ).fetchone()[0]

        application_count = conn.execute(
            "SELECT COUNT(*) FROM applications"
        ).fetchone()[0]

        job_stats = conn.execute("""
            SELECT job_title, COUNT(*)
            FROM applications
            GROUP BY job_title
        """).fetchall()

    c1, c2 = st.columns(2)

    c1.metric(
        "Registered Students",
        student_count
    )

    c2.metric(
        "Total Applications",
        application_count
    )

    st.subheader("Applications by Job")

    if job_stats:

        chart_data = {
            job: count for job, count in job_stats
        }

        st.bar_chart(chart_data)

    else:
        st.info("No application data available yet.")

    st.caption(
        "Demonstration admin dashboard. "
        "Production use requires administrator authentication."
    )

# =====================================
# 15. FOOTER
# =====================================

st.divider()

st.caption(
    "Career Connect AI | B.Voc College Project Demonstration"
)
