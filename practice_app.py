import sqlite3
import streamlit as st
from practice import execute, grade, EXERCISES

st.set_page_config(page_title="SQL Tutor — Practice")
st.title("SQL Tutor — Etkileşimli SQL Laboratuvarı")
st.caption("Salt okunur, geçici SQLite örnek veritabanı. API anahtarı gerektirmez.")
st.code("employees(id, name, department, salary)", language="sql")
exercise = st.selectbox("Alıştırma", list(EXERCISES))
query = st.text_area("SELECT sorgunuz", "SELECT * FROM employees", max_chars=4000)
if st.button("Çalıştır ve değerlendir"):
    try:
        columns, rows = execute(query)
        st.table([dict(zip([f"{i+1}. {c}" for i,c in enumerate(columns)], row)) for row in rows])
        if grade(query, exercise):
            st.success("Doğru! Sonuç kümesi beklenen yanıtla eşleşiyor.")
        else:
            st.warning("Sonuç beklenen yanıtla eşleşmiyor.")
    except (sqlite3.Error, ValueError) as exc:
        st.error(str(exc))
st.caption("Değerlendirme satır sırasını dikkate almaz; yalnızca örnek veri üzerinde sonuç eşitliğini kontrol eder.")
