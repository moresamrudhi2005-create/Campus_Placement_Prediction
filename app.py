import streamlit as st
import pandas as pd
import pickle

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Student Placement Prediction",
    page_icon="🎓",
    layout="wide"
)
st.markdown("""
<style>

/* Main App Background */
.stApp{
    background-color: #F8FAFC;
}

/* Sidebar */
section[data-testid="stSidebar"]{
    background-color: #EEF5FF;
}

/* Form Labels */
.stMarkdown h4{
    font-size:18px;
    font-weight:700;
    color:#1F2937;
    margin-bottom:4px;
}

/* Text Inputs */
div[data-testid="stTextInput"] input{
    background-color:#FFFFFF;
    border:1px solid #D6E4F0;
    border-radius:10px;
    padding:10px;
    font-size:16px;
}

/* Select Boxes */
div[data-testid="stSelectbox"] > div{
    background-color:#FFFFFF;
    border-radius:10px;
}

/* Buttons */
.stButton > button{
    background-color:#4F46E5;
    color:white;
    border-radius:10px;
    font-size:16px;
    font-weight:bold;
    border:none;
    padding:10px;
}

.stButton > button:hover{
    background-color:#4338CA;
}

/* Metric Cards */
div[data-testid="stMetric"]{
    background:#FFFFFF;
    padding:15px;
    border-radius:12px;
    border:1px solid #E5E7EB;
}

</style>
""", unsafe_allow_html=True)
# -----------------------------
# Load Machine Learning Model
# -----------------------------
with open("model.pkl", "rb") as file:
    model = pickle.load(file)


    
# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("🎓 Placement Prediction")

st.sidebar.info("""
This web application predicts whether a student is likely to get placed based on academic performance and profile.

### Machine Learning Algorithm
- Random Forest Classifier
""")

# -----------------------------
# Main Title
# -----------------------------
st.title("🎓 Student Placement Prediction System")

st.markdown("""
Predict whether a student is **Likely to be Placed** or **Not Placed** using Machine Learning.
""")

st.write("")
st.subheader("📋 Enter Student Details")

# -----------------------------
# Input Columns
# -----------------------------
col1, col2 = st.columns(2)

# Stream Mapping
stream_dict = {
    "Computer Science": 0,
    "Information Technology": 1,
    "Electronics": 2,
    "Mechanical": 3,
    "Civil": 4,
    "Electrical": 5
}

with col1:

    st.markdown("#### **Age**")
    age = st.text_input(
    label="Age",
    value="21",
    label_visibility="collapsed",
    placeholder="Enter your age"
)
    age_valid = True
    try:
        age = int(age)
        if age < 18 or age > 30:
            st.error("⚠️ Age must be between 18 and 30.")
            age_valid = False
    except ValueError:
        st.error("⚠️ Please enter a valid age.")
        age_valid = False

    gender = st.selectbox(
        "Gender",
        [0, 1],
        format_func=lambda x: "Male" if x == 1 else "Female"
    )

    stream_name = st.selectbox(
        "Stream",
        list(stream_dict.keys())
    )

    stream = stream_dict[stream_name]

    st.markdown("#### **Internships**")

    internship_option = st.selectbox(
        label="Internships",
        options=["0", "1", "2", "3", "4", "5", "More than 5"],
        label_visibility="collapsed"
    )

    internship_valid = True

    if internship_option == "More than 5":
        internships = st.text_input(
            label="Enter Internship Count",
            placeholder="Enter internships (6 or more)",
            label_visibility="collapsed"
        )

        try:
            internships = int(internships)
            if internships < 6:
                st.error("⚠️ Please enter 6 or more internships.")
                internship_valid = False
        except ValueError:
            st.error("⚠️ Please enter a valid number.")
            internship_valid = False

    else:
        internships = int(internship_option)
with col2:

    st.markdown("#### **SSC Marks (%)**")
    ssc_marks = st.text_input(
    label="SSC Marks",
    value="78",
    label_visibility="collapsed",
    placeholder="Enter SSC Marks"
)
    ssc_valid = True
    try:
        ssc_marks = float(ssc_marks)
        if ssc_marks < 35 or ssc_marks > 100:
            st.error("⚠️ SSC Marks must be between 35 and 100.")
            ssc_valid = False
    except ValueError:
        st.error("⚠️ Please enter valid SSC Marks.")
        ssc_valid = False

    st.markdown("#### **HSC/Diploma Marks (%)**")
    hsc_marks = st.text_input(
    label="HSC Marks",
    value="70",
    label_visibility="collapsed",
    placeholder="Enter HSC/Diploma Marks"
)
    hsc_valid = True
    try:
        hsc_marks = float(hsc_marks)
        if hsc_marks < 35 or hsc_marks > 100:
            st.error("⚠️ HSC/Diploma Marks must be between 35 and 100.")
            hsc_valid = False
    except ValueError:
        st.error("⚠️ Please enter valid HSC/Diploma Marks.")
        hsc_valid = False

    st.markdown("#### **CGPA**")
    cgpa = st.text_input(
    label="CGPA",
    value="7.0",
    label_visibility="collapsed",
    placeholder="Enter CGPA"
)
    cgpa_valid = True
    try:
        cgpa = float(cgpa)
        if cgpa < 0 or cgpa > 10:
            st.error("⚠️ CGPA must be between 0 and 10.")
            cgpa_valid = False
    except ValueError:
        st.error("⚠️ Please enter a valid CGPA.")
        cgpa_valid = False

    st.markdown("#### **Hostel**")
    hostel = st.selectbox(
    label="Hostel",
    options=[0, 1],
    format_func=lambda x: "Yes" if x == 1 else "No",
    label_visibility="collapsed"
)

    st.markdown("#### **History of Backlogs**")
    backlogs = st.selectbox(
    label="History of Backlogs",
    options=[0, 1],
    format_func=lambda x: "Yes" if x == 1 else "No",
    label_visibility="collapsed"
)

st.write("")

# -----------------------------
# Prediction Button
# -----------------------------
if st.button("🚀 Predict Placement", use_container_width=True):

    if not (age_valid and internship_valid and ssc_valid and hsc_valid and cgpa_valid):
        st.warning("⚠️ Please correct the highlighted fields before prediction.")
        st.stop()

    new_data = pd.DataFrame({
        "Age": [int(age)],
        "Gender": [int(gender)],
        "Stream": [int(stream)],
        "Internships": [int(internships)],
        "SSC_Marks": [float(ssc_marks)],
        "HSCOrDiploma_Marks": [float(hsc_marks)],
        "CGPA": [float(cgpa)],
        "Hostel": [int(hostel)],
        "HistoryOfBacklogs": [int(backlogs)]
    })

    with st.spinner("Predicting Placement..."):

        prediction = model.predict(new_data)
        probability = model.predict_proba(new_data)

    st.subheader("📊 Prediction Result")

    if prediction[0] == 1:

        st.success("🎉 Congratulations! The student is likely to be placed.")
        #st.balloons()

        st.metric(
            label="Placement Probability",
            value=f"{probability[0][1] * 100:.2f}%"
        )

        st.progress(float(probability[0][1]))

    else:

        st.error("❌ The student is less likely to be placed.")

        st.metric(
            label="Not Placement Probability",
            value=f"{probability[0][0] * 100:.2f}%"
        )

        st.progress(float(probability[0][0]))

    with st.expander("📄 View Input Data"):
        st.dataframe(new_data, use_container_width=True)

# -----------------------------
# Footer
# -----------------------------
st.divider()

st.caption(
    "Developed by **Samruddhi More** ❤️ | Student Placement Prediction using Machine Learning"
)