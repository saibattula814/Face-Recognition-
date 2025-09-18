# dashboard.py
import streamlit as st
import pandas as pd
import tempfile
from database import fetch_all, init_db
from enroll import save_image_for_person

st.set_page_config(page_title="Attendance Dashboard", layout="wide")
st.title("🧾 Attendance Dashboard (Local)")

init_db()

st.sidebar.header("Enroll Person")
name = st.sidebar.text_input("Enter name to enroll (use exact name)")
uploaded = st.sidebar.file_uploader("Upload face image", type=["jpg","png","jpeg"])
if st.sidebar.button("Enroll") and uploaded and name:
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".jpg")
    tmp.write(uploaded.read())
    tmp.close()
    try:
        save_image_for_person(name, tmp.name)
        st.sidebar.success(f"Enrolled {name}")
    except Exception as e:
        st.sidebar.error(str(e))

limit = st.number_input("Rows to show", min_value=10, max_value=5000, value=200, step=10)
rows = fetch_all(limit=limit)

if rows:
    df = pd.DataFrame(rows, columns=["id", "name", "timestamp", "latitude", "longitude", "meta"])
    st.dataframe(df)
    if st.button("Export CSV"):
        out = df.to_csv(index=False)
        st.download_button("Download CSV", data=out, file_name="attendance_export.csv")
else:
    st.info("No attendance records yet.")
