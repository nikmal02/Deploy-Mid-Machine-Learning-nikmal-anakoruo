import streamlit as st
import pandas as pd
import pickle

# ================= CONFIG =================
st.set_page_config(
    page_title='Prediksi GPA Siswa',
    page_icon='🎓',
    layout='wide'
)

# ================= CSS =================
st.markdown("""
    <style>
    .title {
        font-size: 40px;
        font-weight: bold;
        color: #1f4e79;
        text-align: center;
    }
    .subtitle {
        text-align: center;
        margin-bottom: 30px;
    }
    .result-box {
        padding: 30px;
        border-radius: 16px;
        background: linear-gradient(135deg, #1e3c72, #2a5298);
        margin-top: 20px;
        text-align: center;
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

# ================= LOAD MODEL =================
with open('best_model.pkl', 'rb') as file:
    model = pickle.load(file)

# ================= HEADER =================
st.markdown('<div class="title">🎓 Prediksi GPA Siswa</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Masukkan data sesuai model training</div>', unsafe_allow_html=True)

# ================= INPUT =================
col1, col2 = st.columns(2)

with col1:
    study_time = st.number_input("Study Time Weekly", 0.0, 40.0, 10.0)
    absences = st.number_input("Absences", 0, 50, 5)
    tutoring = st.selectbox("Tutoring", ["No", "Yes"])
    parental_support = st.selectbox("Parental Support", ["Low", "Medium", "High"])

with col2:
    extracurricular = st.selectbox("Extracurricular", ["No", "Yes"])
    music = st.selectbox("Music", ["No", "Yes"])
    grade_class = st.selectbox("Grade Class", [0, 1, 2, 3])

# ================= KONVERSI =================
tutoring = 1 if tutoring == "Yes" else 0
extracurricular = 1 if extracurricular == "Yes" else 0
music = 1 if music == "Yes" else 0

parental_map = {
    "Low": 1,
    "Medium": 2,
    "High": 3
}
parental_support = parental_map[parental_support]

# ================= DATAFRAME =================
input_data = pd.DataFrame({
    'StudyTimeWeekly': [study_time],
    'Absences': [absences],
    'Tutoring': [tutoring],
    'ParentalSupport': [parental_support],
    'Extracurricular': [extracurricular],
    'Music': [music],
    'GradeClass': [grade_class]
})

# ================= PREDIKSI =================
if st.button("Predict GPA"):
    try:
        prediction = model.predict(input_data)[0]

        st.markdown(f"""
        <div class="result-box">
            <h2>Hasil Prediksi GPA</h2>
            <h1>{prediction:.2f}</h1>
        </div>
        """, unsafe_allow_html=True)

    except Exception as e:
        st.error(f"Error: {e}")