import streamlit as st

st.title("🌍 Capital Cities Quiz")


player_name = st.text_input("Enter your name:")

score = 0


q1 = st.radio("1) What is the capital city of China?",
              ("Beijing", "Yiwu", "Shanghai"))
if q1 == "Beijing":
    score += 1


q2 = st.radio("2) What is the capital city of the United Kingdom?",
              ("London", "Brussels", "Mumbai"))
if q2 == "London":
    score += 1


q3 = st.radio("3) What is the capital city of Spain?",
              ("Madrid", "Bogota", "Lilongwe"))
if q3 == "Madrid":
    score += 1


q4 = st.radio("4) What is the capital city of Japan?",
              ("Tokyo", "Manila", "Stockholm"))
if q4 == "Tokyo":
    score += 1


if st.button("Submit"):
    st.success(f"🎉 {player_name}, your score is {score}/4!")
