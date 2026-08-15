python -m pip install streamlit

import streamlit as st

st.title("僕の初めてのアプリ")

user_input = st.text_input("何か入力してね:")

if st.button("送信"):
    st.write(f"あなたが入力したのは: {user_input} です！")