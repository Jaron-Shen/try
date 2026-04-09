import streamlit as st

st.title("My Data App")

name = st.text_input("输入名字")

if st.button("提交"):
    st.write("Hello", name)