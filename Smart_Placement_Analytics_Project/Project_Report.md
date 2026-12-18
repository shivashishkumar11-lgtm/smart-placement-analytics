# SMART PLACEMENT ANALYTICS & CAREER PREDICTION SYSTEM
## Python Project Report – MBA Continuous Assessment

**Student Name:** ____________________  
**Registration Number:** ____________________  
**Programme:** MBA  
**Course:** ____________________  
**University:** Lovely Professional University  
**Submission Date:** ____________________

---

## 1. Executive Summary
This project develops a Python-based dashboard to demonstrate how student academic indicators, skills, certifications, internship experience and career interests can be organised for placement-readiness analysis. The application includes a dashboard, student explorer, skill coverage analysis, career-role suggestions and a basic machine-learning demonstration.

## 2. Problem Statement
Students often maintain academic scores, skills and certificates in separate places. This makes it difficult to review their overall career preparation. A simple analytics application can bring these indicators together and help students identify areas for improvement.

## 3. Objectives
1. Analyse student academic and profile data.
2. Display key indicators through a dashboard.
3. Review skill coverage for selected career domains.
4. Suggest example entry-level job roles based on career interest.
5. Demonstrate a basic classification workflow using Scikit-learn.

## 4. Scope
The project is an academic prototype. It demonstrates data handling and visualisation using fictional student records. It is not connected to LPU placement records and does not make actual hiring decisions.

## 5. Tools and Technologies
- Python: main programming language.
- Pandas: reading, cleaning and analysing tabular data.
- NumPy: numerical and conditional operations.
- Matplotlib: charts and visualisations.
- Streamlit: interactive web dashboard.
- Scikit-learn: Random Forest classification demonstration.

## 6. Dataset Description
The project includes 20 fictional student profiles. Fields include student ID, fictional name, programme, CGPA, attendance percentage, skills, preferred domain, internship indicator, certification indicator and an illustrative package field. The data is simulated for demonstration and must not be presented as actual student or LPU placement data.

## 7. System Modules
### 7.1 Dashboard
Shows student count, average CGPA, sample package average and a rule-based readiness summary. The eligibility rule is CGPA of at least 7.0, attendance of at least 65%, and at least one relevant certification.

### 7.2 Student Explorer
Allows the user to select a fictional student and view academic indicators, skills, internship experience and certification status.

### 7.3 Skill Gap Analysis
Shows the skills associated with Marketing, Finance, HR and Analytics domains, and visualises how many sample students list each skill. It also identifies skills absent from the sample.

### 7.4 Career Recommendations
Maps a selected interest area to example entry-level roles. These suggestions are indicative and do not guarantee employment.

### 7.5 Placement Readiness Prediction
Trains a Random Forest classifier to reproduce a transparent, rule-generated readiness label. It accepts a profile and produces an illustrative readiness result. Since the training target is generated from a rule rather than verified placement outcomes, its test score is not real-world placement accuracy.

## 8. Methodology
1. Load the CSV dataset using Pandas.
2. Prepare the skill fields for analysis.
3. Calculate descriptive indicators.
4. Apply the stated eligibility rule.
5. Display domain and skill summaries.
6. Split the sample into training and test subsets.
7. Train a Random Forest classifier and demonstrate a sample prediction.
8. Present results through Streamlit.

## 9. How to Run the Application
1. Install Python 3 on your computer.
2. Extract the project ZIP file.
3. Open a terminal in the extracted folder.
4. Run `pip install -r requirements.txt`.
5. Run `streamlit run app.py`.
6. Open the local URL displayed in the terminal, usually `http://localhost:8501`.

## 10. Expected Outcomes
The user can explore fictional student profiles, compare skill coverage across career domains, review indicative entry-level job roles and see how a simple classification model works. The prototype demonstrates how data analytics can support career preparation.

## 11. Limitations and Ethical Considerations
The dataset is simulated and small. The model's target is generated using the project's own eligibility rule, so it cannot validate actual placement likelihood. CGPA, attendance, internships and certificates alone cannot determine a student's potential. Real use would require consent, accurate outcome data, fairness testing, privacy safeguards and independent validation. Package values are illustrative only.

## 12. Conclusion
The Smart Placement Analytics & Career Prediction System demonstrates a practical use of Python in management education. It combines data analysis, visualisation, career-domain mapping and a basic machine-learning workflow in one interactive application. It can be expanded with verified and consented data, more relevant skills assessments and validated placement outcomes.

## 13. References
- Python Documentation: https://docs.python.org/3/
- Pandas Documentation: https://pandas.pydata.org/docs/
- Streamlit Documentation: https://docs.streamlit.io/
- Scikit-learn Documentation: https://scikit-learn.org/stable/
- Matplotlib Documentation: https://matplotlib.org/stable/
