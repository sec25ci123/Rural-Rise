
import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(
    page_title="RuralRise AI",
    page_icon="🌱",
    layout="wide"
)

st.title("🌱 RuralRise AI")
st.subheader("AI-Powered Rural Job Opportunity Finder")
st.write("Connecting rural people with employment opportunities through Machine Learning, Robotics and Networking.")

# Illustrative demo job dataset
jobs = [
    {
        "Job": "Agriculture Drone Assistant",
        "Sector": "Robotics",
        "Location": "Kovilpatti",
        "Skills": "agriculture drone operation technology spraying field work",
        "Education": "10th 12th diploma",
        "Salary": "₹12,000–₹18,000/month"
    },
    {
        "Job": "Agri-Robot Operator",
        "Sector": "Robotics",
        "Location": "Sivakasi",
        "Skills": "robotics machine operation agriculture maintenance technical",
        "Education": "12th diploma ITI",
        "Salary": "₹15,000–₹22,000/month"
    },
    {
        "Job": "Machine Maintenance Assistant",
        "Sector": "Robotics",
        "Location": "Virudhunagar",
        "Skills": "machine repair electrical mechanical maintenance tools",
        "Education": "ITI diploma",
        "Salary": "₹13,000–₹20,000/month"
    },
    {
        "Job": "Rural Network Technician",
        "Sector": "Networking",
        "Location": "Kovilpatti",
        "Skills": "networking internet wifi router computer troubleshooting",
        "Education": "12th diploma",
        "Salary": "₹12,000–₹20,000/month"
    },
    {
        "Job": "Wi-Fi Installation Assistant",
        "Sector": "Networking",
        "Location": "Sivakasi",
        "Skills": "wifi router installation internet networking cables",
        "Education": "10th 12th ITI",
        "Salary": "₹10,000–₹16,000/month"
    },
    {
        "Job": "Digital Service Centre Operator",
        "Sector": "Networking",
        "Location": "Virudhunagar",
        "Skills": "computer typing internet communication digital services",
        "Education": "10th 12th",
        "Salary": "₹10,000–₹15,000/month"
    },
    {
        "Job": "Food Processing Assistant",
        "Sector": "Agriculture",
        "Location": "Kovilpatti",
        "Skills": "food processing packaging agriculture quality control",
        "Education": "10th 12th",
        "Salary": "₹10,000–₹16,000/month"
    },
    {
        "Job": "Sorting and Packaging Operator",
        "Sector": "Manufacturing",
        "Location": "Sivakasi",
        "Skills": "sorting packaging quality checking machine operation",
        "Education": "10th 12th",
        "Salary": "₹11,000–₹17,000/month"
    },
    {
        "Job": "Dairy Farm Assistant",
        "Sector": "Agriculture",
        "Location": "Virudhunagar",
        "Skills": "dairy farming animal care milk production agriculture",
        "Education": "10th 12th",
        "Salary": "₹9,000–₹14,000/month"
    }
]

df = pd.DataFrame(jobs)

st.divider()
st.header("👤 Enter Person Details")
st.write("Provide the person's details to discover suitable employment opportunities.")

with st.form("person_details"):
    name = st.text_input("Full Name")
    
    col1, col2 = st.columns(2)

    with col1:
        age = st.number_input("Age", min_value=18, max_value=70, value=22)
        village = st.text_input("Village / Town")
        education = st.selectbox(
            "Education",
            ["10th", "12th", "ITI", "Diploma", "UG Degree", "PG Degree"]
        )

    with col2:
        experience = st.selectbox(
            "Work Experience",
            ["Fresher", "Less than 1 year", "1–3 years", "More than 3 years"]
        )
        preferred_sector = st.selectbox(
            "Preferred Job Sector",
            ["Any Sector", "Robotics", "Networking", "Agriculture", "Manufacturing"]
        )
        expected_salary = st.selectbox(
            "Expected Monthly Salary",
            ["Any Salary", "₹10,000+", "₹15,000+", "₹20,000+"]
        )

    skills = st.text_area(
        "Skills",
        placeholder="Example: computer, agriculture, machine operation, typing, electrical work"
    )

    submitted = st.form_submit_button("🔍 Find Suitable Jobs")

if submitted:
    if not name.strip() or not village.strip() or not skills.strip():
        st.warning("Please enter the name, village and skills.")
    else:
        st.success(f"Profile created for {name}!")

        st.subheader("📋 Person Profile")
        st.write(f"**Name:** {name}")
        st.write(f"**Age:** {age}")
        st.write(f"**Village:** {village}")
        st.write(f"**Education:** {education}")
        st.write(f"**Experience:** {experience}")
        st.write(f"**Skills:** {skills}")

        # Machine Learning skill matching
        person_profile = (
            skills + " " + education + " " + experience
        ).lower()

        job_profiles = (
            df["Skills"] + " " + df["Education"] + " " + df["Sector"]
        ).str.lower().tolist()

        vectorizer = TfidfVectorizer()
        vectors = vectorizer.fit_transform(
            [person_profile] + job_profiles
        )

        scores = cosine_similarity(
            vectors[0:1], vectors[1:]
        ).flatten()

        results = df.copy()
        results["Match Score"] = scores * 100

        # Filter preferred sector
        if preferred_sector != "Any Sector":
            results = results[
                results["Sector"] == preferred_sector
            ]

        # Filter expected salary
        salary_minimum = {
            "Any Salary": 0,
            "₹10,000+": 10000,
            "₹15,000+": 15000,
            "₹20,000+": 20000
        }[expected_salary]

        salary_values = {
            "₹12,000–₹18,000/month": 12000,
            "₹15,000–₹22,000/month": 15000,
            "₹13,000–₹20,000/month": 13000,
            "₹12,000–₹20,000/month": 12000,
            "₹10,000–₹16,000/month": 10000,
            "₹10,000–₹15,000/month": 10000,
            "₹11,000–₹17,000/month": 11000,
            "₹9,000–₹14,000/month": 9000
        }

        results = results[
            results["Salary"].map(salary_values) >= salary_minimum
        ]

        results = results.sort_values(
            by="Match Score", ascending=False
        ).head(5)

        st.divider()
        st.header("🎯 Recommended Jobs")

        if results.empty:
            st.info("No matching demo jobs found. Try selecting Any Sector or Any Salary.")
        else:
            for _, job in results.iterrows():
                with st.container(border=True):
                    st.subheader(job["Job"])
                    st.write(f"**Sector:** {job['Sector']}")
                    st.write(f"**Location:** {job['Location']}")
                    st.write(f"**Salary:** {job['Salary']}")
                    st.write(f"**ML Skill Match:** {job['Match Score']:.1f}%")
                    st.progress(float(job["Match Score"]) / 100)

        st.caption(
            "These are illustrative demo listings, not verified live vacancies. "
            "Contact employers to confirm availability, eligibility and salary."
        )

st.divider()
st.header("🚀 Employment Opportunities")

st.markdown("""
**Robotics**
- Agriculture Drone Assistant
- Agri-Robot Operator
- Machine Maintenance Assistant

**Networking**
- Rural Network Technician
- Wi-Fi Installation Assistant
- Digital Service Centre Operator

**Agriculture and Manufacturing**
- Food Processing Assistant
- Sorting and Packaging Operator
- Dairy Farm Assistant
""")

st.info(
    "RuralRise AI aims to connect rural workers with jobs and help identify "
    "new employment opportunities in their communities."
)
