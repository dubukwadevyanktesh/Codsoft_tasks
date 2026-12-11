STUDENT DATA CLEANING & ANALYTICS DASHBOARD

IMPORTANT: students.csv is a synthetic demo dataset created for demonstration and practice. It is not real student data and was not supplied by a company.
students_original_7.csv preserves the earlier seven-row sample.

RUN IN WINDOWS / VS CODE:
1. Extract this ZIP and open the DataCleaningTask_Professional folder in VS Code.
2. Open Terminal > New Terminal.
3. Install dependencies: py -3.13 -m pip install -r requirements.txt
4. Run dashboard: py -3.13 -m streamlit run app.py
5. Open the Local URL printed in the terminal (usually http://localhost:8501).

FILES:
app.py = Streamlit dashboard
students.csv = 250 generated sample records plus 8 exact duplicate rows
students_original_7.csv = preserved original sample
data_cleaning.py = original script retained for reference
requirements.txt = required packages
cleaned_students.csv = generated automatically by the dashboard
