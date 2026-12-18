import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

st.set_page_config(page_title="Smart Placement Analytics", page_icon="🎓", layout="wide")
st.title("🎓 Smart Placement Analytics & Career Prediction System")
st.caption("MBA Python Project | Illustrative student data for academic demonstration")

DATA = Path(__file__).with_name("student_placement_data.csv")
df = pd.read_csv(DATA)
df["skills_list"] = df["skills"].fillna("").apply(lambda x: [s.strip() for s in x.split(";") if s.strip()])

st.sidebar.header("Navigation")
page = st.sidebar.radio("Choose module", ["Dashboard", "Student Explorer", "Skill Gap Analysis", "Career Recommendations", "Placement Prediction", "About Project"])

if page == "Dashboard":
    st.subheader("Placement Overview")
    c1,c2,c3,c4 = st.columns(4)
    c1.metric("Total students", len(df))
    c2.metric("Placed students", int(df["internship"].sum())) # internship is experience, not placement
    c3.metric("Average CGPA", f"{df.cgpa.mean():.2f}")
    c4.metric("Average sample package", f"₹{df.package_lpa.mean():.2f} LPA")
    st.info("For this sample project, the placement outcome is generated from the illustrative dataset using the eligibility rule described in the report. Internship is treated as an experience indicator, not as proof of placement.")
    df["placement_status"] = np.where((df.cgpa >= 7.0) & (df.attendance_pct >= 65) & (df.certification == 1), "Eligible (rule-based)", "Needs improvement")
    eligible = (df.placement_status == "Eligible (rule-based)").sum()
    a,b = st.columns(2)
    a.metric("Rule-based eligible", int(eligible), f"{eligible/len(df)*100:.0f}% of sample")
    b.metric("Needs improvement", int(len(df)-eligible))
    fig, ax = plt.subplots()
    df.groupby("preferred_domain")["cgpa"].mean().sort_values().plot(kind="bar", ax=ax)
    ax.set_ylabel("Average CGPA")
    ax.set_title("Average CGPA by preferred domain")
    st.pyplot(fig)
    st.dataframe(df[["student_id","student_name","cgpa","attendance_pct","preferred_domain","placement_status"]], use_container_width=True)

elif page == "Student Explorer":
    st.subheader("Student Explorer")
    selected = st.selectbox("Select student", df.student_name)
    row = df[df.student_name == selected].iloc[0]
    c1,c2,c3 = st.columns(3)
    c1.metric("CGPA", f"{row.cgpa:.2f}")
    c2.metric("Attendance", f"{row.attendance_pct:.0f}%")
    c3.metric("Preferred domain", row.preferred_domain)
    st.write("**Skills:**", ", ".join(row.skills_list))
    st.write("**Internship experience:**", "Yes" if row.internship else "No")
    st.write("**Certification:**", "Yes" if row.certification else "No")
    st.caption("The dataset is synthetic and names are fictional.")

elif page == "Skill Gap Analysis":
    st.subheader("Skill Gap Analysis")
    domain_skills = {
        "Marketing": ["Digital Marketing","SEO","Social Media","Excel","Communication"],
        "Finance": ["Excel","Financial Modelling","Power BI","Communication"],
        "HR": ["Recruitment","Excel","Communication","HR Analytics"],
        "Analytics": ["Python","SQL","Power BI","Excel","Statistics"]
    }
    domain = st.selectbox("Choose target domain", list(domain_skills))
    required = domain_skills[domain]
    have = set(s for skills in df.skills_list for s in skills)
    missing = [s for s in required if s not in have]
    st.write("**Suggested skills for this domain:**", ", ".join(required))
    counts = {skill: sum(skill in ss for ss in df.skills_list) for skill in required}
    fig, ax = plt.subplots()
    ax.bar(counts.keys(), counts.values())
    ax.set_ylabel("Number of students with skill")
    ax.tick_params(axis="x", rotation=30)
    st.pyplot(fig)
    st.write("**Skills not represented in the current sample:**", ", ".join(missing) if missing else "All listed skills appear in the sample.")
    st.caption("This is a cohort-level skills coverage check, not an individual competency test.")

elif page == "Career Recommendations":
    st.subheader("Career Recommendations")
    domain = st.selectbox("Select your interest", ["Marketing","Finance","HR","Analytics"])
    role_map = {
        "Marketing": ["Digital Marketing Executive","SEO Analyst","Content Marketing Associate","Marketing Analyst"],
        "Finance": ["Financial Analyst","Credit Analyst","FP&A Associate","Finance Operations Analyst"],
        "HR": ["HR Operations Associate","Recruitment Coordinator","HR Analyst","Talent Acquisition Associate"],
        "Analytics": ["Business Analyst","MIS Analyst","Data Analyst Trainee","Reporting Analyst"]
    }
    st.success("Suggested entry-level roles based on the selected interest:")
    for role in role_map[domain]:
        st.write("•", role)
    st.warning("Recommendations are indicative examples, not guaranteed job matches or placement outcomes.")

elif page == "Placement Prediction":
    st.subheader("Placement Readiness Prediction")
    st.write("Train a simple machine-learning model on the sample dataset. The target is a transparent rule-based readiness label, not verified historical placement.")
    work = df.copy()
    work["ready"] = ((work.cgpa >= 7.0) & (work.attendance_pct >= 65) & (work.certification == 1)).astype(int)
    X = work[["cgpa","attendance_pct","internship","certification"]]
    y = work["ready"]
    if y.nunique() < 2:
        st.error("The sample needs both outcome classes to train.")
    else:
        X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.3,random_state=42,stratify=y)
        model = RandomForestClassifier(n_estimators=100, random_state=42, class_weight="balanced")
        model.fit(X_train,y_train)
        pred = model.predict(X_test)
        st.metric("Test accuracy against rule-based labels", f"{accuracy_score(y_test,pred)*100:.1f}%")
        st.caption("This score measures how well the model reproduces the project's own eligibility rule. It is not real-world placement accuracy.")
        st.markdown("#### Enter a student profile")
        c1,c2 = st.columns(2)
        cgpa = c1.slider("CGPA", 0.0, 10.0, 7.5, 0.1)
        attendance = c2.slider("Attendance (%)", 0, 100, 75)
        internship = c1.selectbox("Internship experience", ["No","Yes"])
        certification = c2.selectbox("Relevant certification", ["No","Yes"])
        profile = pd.DataFrame([[cgpa,attendance,int(internship=="Yes"),int(certification=="Yes")]], columns=X.columns)
        result = model.predict(profile)[0]
        probability = model.predict_proba(profile)[0][1]
        if result:
            st.success(f"Model output: Placement-ready profile (illustrative). Readiness probability: {probability*100:.1f}%")
        else:
            st.warning(f"Model output: Needs improvement (illustrative). Readiness probability: {probability*100:.1f}%")
        st.write("Improve readiness by strengthening relevant skills, maintaining attendance, gaining internship experience and completing credible certifications.")

elif page == "About Project":
    st.subheader("Project Details")
    st.markdown("""
    **Problem:** Students and placement teams need a structured way to review academic performance, skills and career interests.

    **Objectives:**
    - Summarise student profiles and academic indicators.
    - Identify skill coverage and possible skill gaps.
    - Suggest illustrative entry-level roles by domain.
    - Demonstrate a basic machine-learning workflow.

    **Tools:** Python, Streamlit, Pandas, NumPy, Matplotlib and Scikit-learn.

    **Limitations:** All included records are fictional/simulated. The model learns a rule-generated label and must not be interpreted as a validated hiring or placement prediction model. Real deployment requires consent, reliable placement outcomes, bias checks and validation on independent data.
    """)
    st.download_button("Download sample student dataset", df.drop(columns=["skills_list"], errors="ignore").to_csv(index=False), "student_placement_data.csv", "text/csv")
