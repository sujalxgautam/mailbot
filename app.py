
import streamlit as st
from agent import root_agent, send_email

warning_text = f"""
This Streamlit (app.py) doesn't provide the full features yet.

Please run the google adk instead.

Go to terminal and run:

```bash
source .env && adk web .
"""

st.set_page_config(page_title="MailBot", page_icon="📧")

st.title("📧 MailBot")
st.caption("AI-powered email assistant")
st.warning(warning_text)

# Compose Email
st.info("Compose Email")
with st.form("email_form"):
    to = st.text_input("To")
    subject = st.text_input("Subject")
    body = st.text_area("Message")

    submitted = st.form_submit_button("Send")

    if submitted:
        if to and subject and body:
            with st.spinner("Sending..."):
                try:
                    result = send_email(to, subject, body)
                    if result["status"] == "success":
                        st.success(f"✅ Sent! ID: {result.get('message_id')}")
                    else:
                        st.error(f"❌ Failed: {result.get('detail')}")
                except Exception as e:
                    st.error(f"Error: {e}")
        else:
            st.warning("All fields are required")

st.caption("Built by Sujal | Nepal 🇳🇵 | Groq Llama 3.3")
