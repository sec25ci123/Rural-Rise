
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="RuralRise AI",
    page_icon="🌱",
    layout="wide"
)

# ---------------- SESSION STATE ----------------

if "page" not in st.session_state:
    st.session_state.page = 1

if "person" not in st.session_state:
    st.session_state.person = {}

# ---------------- JOB DATABASE ----------------

jobs = [
    {
        "job": "Agriculture Drone Assistant",
        "sector": "Agriculture",
        "location": "Kovilpatti",
        "skills": "drone agriculture technology field work",
        "education": ["10th", "12th", "ITI", "Diploma"],
        "salary": "₹12,000 - ₹18,000"
    },
    {
        "job": "Agri-Robot Operator",
        "sector": "Robotics",
        "location": "Sivakasi",
        "skills": "robotics machine operation maintenance",
        "education": ["12th", "ITI", "Diploma"],
        "salary": "₹15,000 - ₹22,000"
    },
    {
        "job": "Machine Maintenance Assistant",
        "sector": "Technical",
        "location": "Virudhunagar",
        "skills": "electrical mechanical repair tools",
        "education": ["ITI", "Diploma"],
        "salary": "₹13,000 - ₹20,000"
    },
    {
        "job": "Rural Network Technician",
        "sector": "Networking",
        "location": "Kovilpatti",
        "skills": "networking internet wifi router computer",
        "education": ["12th", "ITI", "Diploma"],
        "salary": "₹12,000 - ₹20,000"
    },
    {
        "job": "Wi-Fi Installation Assistant",
        "sector": "Networking",
        "location": "Sivakasi",
        "skills": "wifi router installation internet cables",
        "education": ["10th", "12th", "ITI"],
        "salary": "₹10,000 - ₹16,000"
    },
    {
        "job": "Digital Service Centre Operator",
        "sector": "Computer",
        "location": "Virudhunagar",
        "skills": "computer typing internet communication",
        "education": ["10th", "12th", "Diploma"],
        "salary": "₹10,000 - ₹15,000"
    },
    {
        "job": "Food Processing Assistant",
        "sector": "Agriculture",
        "location": "Kovilpatti",
        "skills": "food processing packaging agriculture",
        "education": ["10th", "12th", "ITI"],
        "salary": "₹10,000 - ₹16,000"
    },
    {
        "job": "Sorting and Packaging Operator",
        "sector": "Manufacturing",
        "location": "Sivakasi",
        "skills": "sorting packaging quality checking",
        "education": ["10th", "12th", "ITI"],
        "salary": "₹11,000 - ₹17,000"
    },
    {
        "job": "Dairy Farm Assistant",
        "sector": "Agriculture",
        "location": "Virudhunagar",
        "skills": "dairy farming animal care milk production",
        "education": ["10th", "12th"],
        "salary": "₹9,000 - ₹14,000"
    }
]

# ---------------- HEADER ----------------

st.title("🌱 RuralRise AI")
st.write("### Rural Employment and Opportunity Finder")
st.caption("Discover jobs. Develop skills. Build a better future.")

st.divider()

# ---------------- PAGE 1 ----------------

if st.session_state.page == 1:

    st.header("👤 Step 1: Enter Your Details")
    st.write("Tell us about yourself to discover suitable employment opportunities.")

    with st.form("personal_details"):

        name = st.text_input("Full Name")
        age = st.number_input("Age", 18, 70, 22)
        gender = st.selectbox(
            "Gender",
            ["Male", "Female", "Other", "Prefer not to say"]
        )

        village = st.text_input("Village / Town")
        district = st.text_input("District")

        education = st.selectbox(
            "Educational Qualification",
            ["No formal education", "10th", "12th",
             "ITI", "Diploma", "UG Degree", "PG Degree"]
        )

        experience = st.selectbox(
            "Work Experience",
            ["Fresher", "Less than 1 year",
             "1-3 years", "More than 3 years"]
        )

        skills = st.text_area(
            "Your Skills",
            placeholder="Example: Computer, farming, electrical work, typing"
        )

        interests = st.multiselect(
            "Interested Job Fields",
            [
                "Agriculture",
                "Robotics",
                "Networking",
                "Computer",
                "Manufacturing",
                "Business",
                "Technical Services"
            ]
        )

        work_type = st.selectbox(
            "Preferred Work Type",
            ["Any", "Full Time", "Part Time", "Self Employment"]
        )

        submitted = st.form_submit_button(
            "Continue to Next Page ➜",
            use_container_width=True
        )

        if submitted:
            if not name.strip() or not village.strip() or not skills.strip():
                st.error("Please enter your name, village and skills.")
            else:
                st.session_state.person = {
                    "name": name,
                    "age": age,
                    "gender": gender,
                    "village": village,
                    "district": district,
                    "education": education,
                    "experience": experience,
                    "skills": skills,
                    "interests": interests,
                    "work_type": work_type
                }
                st.session_state.page = 2
                st.rerun()

# ---------------- PAGE 2 ----------------

elif st.session_state.page == 2:

    person = st.session_state.person

    st.header("📋 Step 2: Your Profile")
    st.write("Review your information before checking opportunities.")

    with st.container(border=True):
        st.subheader(person["name"])
        st.write(f"**Age:** {person['age']}")
        st.write(f"**Village:** {person['village']}")
        st.write(f"**District:** {person['district']}")
        st.write(f"**Education:** {person['education']}")
        st.write(f"**Experience:** {person['experience']}")
        st.write(f"**Skills:** {person['skills']}")
        st.write(f"**Interested Fields:** {', '.join(person['interests'])}")
        st.write(f"**Preferred Work:** {person['work_type']}")

    st.success("Your profile is ready!")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("← Edit Details", use_container_width=True):
            st.session_state.page = 1
            st.rerun()

    with col2:
        if st.button("Check Job Opportunities ➜", use_container_width=True):
            st.session_state.page = 3
            st.rerun()

# ---------------- PAGE 3 ----------------

elif st.session_state.page == 3:

    person = st.session_state.person

    st.header("💼 Step 3: Job Opportunities")
    st.write(f"Suitable opportunities for **{person['name']}**")

    skill_words = set(person["skills"].lower().replace(",", " ").split())
    matched_jobs = []

    for job in jobs:

        job_words = set(job["skills"].lower().split())

        common = skill_words.intersection(job_words)

        skill_match = len(common)

        education_match = (
            person["education"] in job["education"]
        )

        interest_match = (
            not person["interests"]
            or job["sector"] in person["interests"]
            or (
                job["sector"] == "Computer"
                and "Networking" in person["interests"]
            )
            or (
                job["sector"] == "Technical"
                and "Technical Services" in person["interests"]
            )
        )

        if interest_match and (skill_match > 0 or education_match):
            matched_jobs.append((job, skill_match, education_match))

    matched_jobs.sort(
        key=lambda x: (x[1], x[2]),
        reverse=True
    )

    if matched_jobs:

        st.success(f"{len(matched_jobs)} suitable demo opportunities found.")

        for job, skill_match, education_match in matched_jobs:

            with st.container(border=True):

                st.subheader("💼 " + job["job"])
                st.write(f"**Sector:** {job['sector']}")
                st.write(f"**Location:** {job['location']}")
                st.write(f"**Salary:** {job['salary']}")
                st.write(
                    f"**Matching skills:** {skill_match}"
                )

                if education_match:
                    st.write("🎓 Your education matches the listed requirement.")

    else:
        st.warning(
            "No suitable demo jobs found. Check the suggestions page "
            "to discover ways to improve your opportunities."
        )

    st.caption(
        "These are illustrative job records, not verified live vacancies. "
        "Confirm job availability, salary and eligibility with employers."
    )

    if st.button("View Suggestions ➜", use_container_width=True):
        st.session_state.page = 4
        st.rerun()

# ---------------- PAGE 4 ----------------

elif st.session_state.page == 4:

    person = st.session_state.person

    st.header("🌟 Step 4: Personal Suggestions")
    st.write(f"Suggestions for **{person['name']}**")

    skills = person["skills"].lower()
    education = person["education"]

    st.subheader("📚 Skills You Can Develop")

    suggestions = []

    if any(word in skills for word in ["computer", "typing", "internet"]):
        suggestions += [
            "Learn basic computer applications.",
            "Improve typing and digital communication.",
            "Learn online service centre operations."
        ]

    if any(word in skills for word in ["farm", "agriculture", "dairy"]):
        suggestions += [
            "Learn modern agricultural techniques.",
            "Explore food processing and packaging.",
            "Learn agricultural machinery operation."
        ]

    if any(word in skills for word in ["electrical", "repair", "machine"]):
        suggestions += [
            "Learn machine maintenance.",
            "Develop electrical troubleshooting skills.",
            "Explore industrial equipment servicing."
        ]

    if not suggestions:
        suggestions = [
            "Improve communication skills.",
            "Learn basic computer skills.",
            "Explore technical and vocational training."
        ]

    for item in suggestions:
        st.write("✅ " + item)

    st.divider()

    st.subheader("🏡 Local Business Opportunities")

    business_ideas = [
        "Agricultural equipment rental service",
        "Food processing and packaging centre",
        "Dairy and milk product business",
        "Digital service centre",
        "Wi-Fi and networking installation service",
        "Agricultural drone service centre",
        "Rural repair and maintenance service"
    ]

    for idea in business_ideas:
        st.write("💡 " + idea)

    st.divider()

    st.subheader("🎯 Recommended Next Steps")

    st.write("""
    1. Identify the job that matches your interests.
    2. Develop the required technical skills.
    3. Attend relevant skill training programmes.
    4. Contact employers and verify vacancies.
    5. Explore starting a small business in your village.
    """)

    st.success(
        "Your next opportunity can begin in your own village!"
    )

    if st.button("← Back to Job Opportunities"):
        st.session_state.page = 3
        st.rerun()

    if st.button("Start New Search"):
        st.session_state.person = {}
        st.session_state.page = 1
        st.rerun()
        
