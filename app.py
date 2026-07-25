import streamlit as st
from agent import root_agent, send_email

st.set_page_config(page_title="MailBot", page_icon="📧")

st.title("📧 MailBot - User's Email Assistant")
st.write("GenAI Bootcamp Project")

# Show agent info
st.subheader("🤖 Agent Configuration")
col1, col2 = st.columns(2)

with col1:
    st.metric("Agent Name", root_agent.name)
    st.metric("Model", "Groq Llama 3.3")

with col2:
    st.metric("Tools", len(root_agent.tools))
    st.metric("Status", "✅ Ready")

# Show tools
st.subheader("🛠️ Available Tools")
for tool in root_agent.tools:
    st.code(tool.__name__ + "()", language="python")

# Simple email form
st.subheader("📨 Send Email")
with st.form("email_form"):
    to = st.text_input("To:")
    subject = st.text_input("Subject:")
    body = st.text_area("Message:")

    submitted = st.form_submit_button("Send Email")

    if submitted:
        if to and subject and body:
            with st.spinner("Sending..."):
                try:
                    result = send_email(to, subject, body)
                    if result["status"] == "success":
                        st.success(f"✅ Email sent! Message ID: {result.get('message_id')}")
                    else:
                        st.error(f"❌ Error: {result.get('detail')}")
                except Exception as e:
                    st.error(f"Error: {e}")
        else:
            st.warning("Please fill in all fields!")

# Info
st.caption("Built by Sujal | Nepal 🇳🇵 | Groq Llama 3.3")