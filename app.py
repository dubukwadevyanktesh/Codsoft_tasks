import streamlit as st
import pandas as pd
from pathlib import Path
import io

st.set_page_config(page_title="Student Analytics & Data Cleaning", page_icon="📊", layout="wide")
ROOT=Path(__file__).parent
DATA_FILE=ROOT/"students.csv"
OUTPUT_FILE=ROOT/"cleaned_students.csv"

st.markdown("""
<style>
.stApp{background:#f4f7fb}.block-container{padding-top:1.4rem}
h1{color:#172554;font-weight:800}
div[data-testid="stMetric"]{background:white;padding:16px;border:1px solid #e2e8f0;border-radius:14px}
</style>""",unsafe_allow_html=True)

def clean_data(raw):
    data=raw.copy()
    for col in ["Name","City","Course","Gender"]:
        data[col]=data[col].astype("string").str.strip().str.title()
    for col in ["Age","Marks","Attendance"]:
        data[col]=pd.to_numeric(data[col],errors="coerce")
    for col in ["Age","Marks","Attendance"]:
        if data[col].isna().any():
            fill_value=data[col].median() if col=="Age" else data[col].mean()
            data[col]=data[col].fillna(fill_value)
    data=data.drop_duplicates()
    data["Age"]=data["Age"].round().astype(int)
    for col in ["Marks","Attendance"]: data[col]=data[col].round(1)
    return data

st.sidebar.title("📊 Student Analytics")
st.sidebar.caption("Synthetic demo dataset • 250 students + 8 duplicate rows")
page=st.sidebar.radio("Navigation",["Dashboard","Original Dataset","Cleaned Dataset","Cleaning Report"])
st.sidebar.divider()
st.sidebar.info("Python • Pandas • Streamlit\n\nSynthetic demonstration data")

if not DATA_FILE.exists():
    st.error("students.csv was not found. Keep it beside app.py."); st.stop()
raw_df=pd.read_csv(DATA_FILE)
clean_df=clean_data(raw_df)
clean_df.to_csv(OUTPUT_FILE,index=False)
missing_before=int(raw_df.isna().sum().sum())
duplicates=int(raw_df.duplicated().sum())
missing_after=int(clean_df.isna().sum().sum())

st.title("Student Data Cleaning & Analytics")
st.caption("Explore student records, identify data-quality issues and review cleaned data.")
st.warning("Synthetic demo dataset: these are generated sample records, not real student data or company-provided data.")

if page=="Dashboard":
    a,b,c,d,e=st.columns(5)
    a.metric("Rows Loaded",f"{len(raw_df):,}")
    b.metric("Unique Records",f"{len(clean_df):,}")
    c.metric("Duplicates Found",f"{duplicates:,}")
    d.metric("Missing Cells",f"{missing_before:,}")
    e.metric("Average Marks",f"{clean_df['Marks'].mean():.1f}")
    st.subheader("Student records preview")
    st.dataframe(clean_df.head(15),use_container_width=True,hide_index=True)
    left,right=st.columns(2)
    with left:
        st.subheader("Students by course"); st.bar_chart(clean_df["Course"].value_counts())
    with right:
        st.subheader("Average marks by city"); st.bar_chart(clean_df.groupby("City")["Marks"].mean().sort_values(ascending=False))
    st.subheader("Marks distribution"); st.line_chart(clean_df["Marks"].sort_values().reset_index(drop=True))
elif page=="Original Dataset":
    st.subheader("Original Dataset")
    st.caption("Contains intentionally introduced data-quality issues for demonstrating cleaning.")
    st.dataframe(raw_df,use_container_width=True,hide_index=True)
    st.subheader("Missing values by column")
    st.dataframe(raw_df.isna().sum().rename("Missing Values").to_frame(),use_container_width=True)
    st.subheader("Duplicate rows")
    st.dataframe(raw_df[raw_df.duplicated(keep=False)],use_container_width=True,hide_index=True)
elif page=="Cleaned Dataset":
    st.subheader("Cleaned Dataset")
    search=st.text_input("Search by student name, ID or city")
    options=["All"]+sorted(clean_df["Course"].dropna().unique().tolist())
    course=st.selectbox("Filter by course",options)
    view=clean_df.copy()
    if search:
        mask=view.astype(str).apply(lambda col: col.str.contains(search,case=False,na=False)).any(axis=1)
        view=view[mask]
    if course!="All": view=view[view["Course"]==course]
    st.caption(f"Showing {len(view)} record(s)")
    st.dataframe(view,use_container_width=True,hide_index=True)
    st.download_button("⬇ Download cleaned CSV",clean_df.to_csv(index=False).encode("utf-8"),"cleaned_students.csv","text/csv")
    excel=io.BytesIO()
    with pd.ExcelWriter(excel,engine="openpyxl") as writer: clean_df.to_excel(writer,index=False,sheet_name="Cleaned Students")
    st.download_button("⬇ Download cleaned Excel",excel.getvalue(),"cleaned_students.xlsx","application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
elif page=="Cleaning Report":
    st.subheader("Data Quality Report")
    report=pd.DataFrame({"Column":raw_df.columns,
        "Missing Before":[int(raw_df[col].isna().sum()) for col in raw_df.columns],
        "Missing After":[int(clean_df[col].isna().sum()) for col in raw_df.columns]})
    st.dataframe(report,use_container_width=True,hide_index=True)
    x,y,z=st.columns(3)
    x.metric("Duplicate rows removed",duplicates); y.metric("Missing cells before",missing_before); z.metric("Missing cells after",missing_after)
    st.markdown("**Cleaning steps performed**")
    for item in ["Standardized text fields by trimming spaces and applying title case.",
                 "Converted Age, Marks and Attendance to numeric values; invalid text became missing.",
                 "Filled missing Age with the median; Marks and Attendance with their mean.",
                 "Removed exact duplicate rows.",
                 "Rounded Age to whole years and Marks/Attendance to one decimal place.",
                 "Saved cleaned output as cleaned_students.csv."]:
        st.write("• "+item)
