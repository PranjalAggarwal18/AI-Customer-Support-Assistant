from ticket_logger import save_ticket
import streamlit as st
from rag_chatbot import analyze_ticket


st.set_page_config(
    page_title="AI Customer Support Assistant",
    page_icon="🤖"
)


st.title("🤖 AI Customer Support Assistant")

st.write(
    "Enter a customer issue and get AI-powered classification and response."
)


ticket = st.text_area(
    "Customer Issue"
)


if st.button("Analyze Ticket"):

    if ticket.strip():

        result = analyze_ticket(ticket)
        save_ticket(ticket, result)


        st.subheader("Ticket Analysis")

        col1, col2 = st.columns(2)

        with col1:
            st.write("**Category**")
            st.info(result["category"])

        with col2:
            st.write("**Priority**")
            st.warning(result["priority"])


        st.write("**Department**")
        st.success(result["department"])


        st.subheader("AI Response")

        st.write(result["response"])

    else:
        st.error("Please enter a customer issue.")