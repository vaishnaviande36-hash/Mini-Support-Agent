import streamlit as st
from router import route_query

print("APP.PY LOADED")   # <-- Put this here

st.set_page_config(
    page_title="Mini Support Agent",
    page_icon="🛒"
)

st.title("🛒 Mini Support Agent")

question = st.text_input("Ask your question")

if st.button("Ask"):

    print("ASK BUTTON CLICKED")   # <-- Put this here
    print("Question:", question)  # <-- Put this here

    if question.strip() == "":
        st.warning("Please enter a question.")
    else:
        with st.spinner("Thinking..."):
            try:
                answer = route_query(question)
                st.code(answer)
            except Exception as e:
                st.error(f"Error: {e}")