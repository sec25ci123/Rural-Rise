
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
st.subheader("Rural Job Opportunity Finder")
st.write("Discover jobs. Connect people. Create rural employment.")

st.info("SDG 1 - No Poverty | ML + Robotics + Networking")

jobs = pd.DataFrame([
    ["Agricultural Worker", "Agriculture", "farming harvesting irrigation", 12000, "Kovilpatti"],
    ["Food Processing Worker", "Food Processing", "food packing processing quality", 11000, "Sivakasi"],
    ["Robot Operator", "Robotics", "robot machine operation maintenance", 18000, "Virudhunagar"],
    ["Machine Repair Assistant", "Robotics", "mechanical tools repair motors", 15000, "Sivakasi"],
    ["Network Technician", "Networking", "wifi internet router cable network", 15000, "Kovilpatti"],
    ["Digital Service Operator", "Digital Services", "computer typing online services", 13000, "Virudhunagar"],
    ["Delivery Associate", "Logistics", "delivery driving communication", 12000, "Sivakasi"],
    ["Tailoring Assistant", "Manufacturing", "tailoring stitching sewing garments", 10000, "Kovilpatti"],
    ["Agricultural Sorting Operator", "Agriculture", "sorting grading vegetables fruits", 12000, "Virudhunagar"]
], columns=[
    "Job", "Sector", "Skills", "Salary", "Location"
])

st.sidebar.header("Worker Profile")

name = st.sidebar.text_input("Your name")
village = st.sidebar.text_input("Your village", "Kovilpatti")
skills = st.sidebar.text_area(
    "Your skills",
    "farming, computer, communication"
)

sector = st.sidebar.selectbox(
    "Preferred sector",
    ["All", "Agriculture", "Robotics", "Networking",
     "Food Processing", "Digital Services",
     "Manufacturing", "Logistics"]
)

st.header("🔎 Find Suitable Jobs")

if st.button("Find My Jobs", type="primary"):

    if not skills.strip():
        st.warning("Please enter your skills.")
    else:
        corpus = jobs["Skills"].tolist() + [skills]

        vectorizer = TfidfVectorizer()
        matrix = vectorizer.fit_transform(corpus)

        scores = cosine_similarity(
            matrix[-1],
            matrix[:-1]
        ).flatten()

        results = jobs.copy()
        results["Match"] = (scores * 100).round().astype(int)

        if sector != "All":
            results = results[results["Sector"] == sector]

        results = results.sort_values(
            "Match", ascending=False
        )

        st.success("Your job recommendations are ready!")

        for _, job in results.head(6).iterrows():
            with st.container(border=True):
                st.subheader(job["Job"])
                st.write("Sector:", job["Sector"])
                st.write("Location:", job["Location"])
                st.write("Skills:", job["Skills"])
                st.metric("Skill Match", f'{job["Match"]}%')
                st.write(
                    f'Indicative monthly salary: ₹{job["Salary"]:,}'
                )

                st.caption(
                    "Demo listing. Verify vacancy and salary with employer."
                )

st.divider()

st.header("🤖 Robotics Employment")

st.write("""
- Agricultural robot operator
- Robot maintenance assistant
- Automated sorting operator
- Agricultural machinery technician
""")

st.header("🌐 Networking Employment")

st.write("""
- Rural network technician
- Wi-Fi installation assistant
- Internet service support agent
- Community digital centre operator
""")

st.divider()

st.header("🌾 Discover New Rural Jobs")

resource = st.selectbox(
    "Select your village resource",
    ["Coconut", "Rice", "Banana", "Dairy", "Agricultural Waste"]
)

opportunities = {
    "Coconut": [
        "Coconut coir manufacturing",
        "Coconut oil processing",
        "Coconut waste products"
    ],
    "Rice": [
        "Rice flour production",
        "Rice packaging",
        "Rice straw recycling"
    ],
    "Banana": [
        "Banana fibre manufacturing",
        "Banana chips production",
        "Banana packaging"
    ],
    "Dairy": [
        "Milk collection centre",
        "Dairy processing",
        "Milk delivery services"
    ],
    "Agricultural Waste": [
        "Organic compost production",
        "Biomass production",
        "Agricultural waste recycling"
    ]
}

if st.button("Discover New Opportunities"):
    st.success("Potential rural business opportunities")
    for opportunity in opportunities[resource]:
        st.write("✅", opportunity)

st.divider()

st.header("📊 Rural Employment Impact")

c1, c2, c3 = st.columns(3)

c1.metric("Job Categories", "9")
c2.metric("Technology Domains", "3")
c3.metric("SDG Goal", "01")

st.caption(
    "RuralRise AI | Empowering rural communities through technology."
)
