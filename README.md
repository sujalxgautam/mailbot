# 📧 MailBot - Sujal(User)'s Email Assistant

A GenAI-powered email assistant built with Google ADK, Groq Llama 3.3, and Gmail API. This project was created as the final capstone for the GenAI Bootcamp.

## 🎯 Features

- AI-Powered Email Assistant - Uses Groq Llama 3.3 to understand natural language requests
- Gmail Integration - Send emails directly from your Gmail account
- OAuth 2.0 Authentication - Secure Google authentication
- Streamlit UI - Clean and intuitive user interface
- Email Validation - Checks email format before sending
- Tech Facts - Shares interesting technology facts

## 🛠️ Tech Stack

- Python 3.10+ - Core programming language
- Google ADK - Agent Development Kit
- Groq Llama 3.3 - LLM for natural language understanding
- Gmail API - Email sending
- Streamlit - User interface
- OAuth 2.0 - Authentication

## 📂 Project Structure

mailbot\
├── app.py              # Streamlit UI\
├── agent.py            # Agent definition and tools\
├── credentials.json    # Google OAuth credentials (excluded from Git)\
├── .env               # Environment variables (excluded from Git)\
├── .gitignore         # Git ignore rules\
├── requirements.txt   # Python dependencies\
└── README.md          # Project documentation\

## 🚀 Setup Instructions

1. Clone the Repository

git clone https://github.com/YOUR_USERNAME/mailbot.git
cd mailbot

2. Create Virtual Environment

python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

3. Install Dependencies

pip install -r requirements.txt

4. Set Up Google Cloud Credentials

- Go to Google Cloud Console (https://console.cloud.google.com/)
- Create a new project or select existing
- Enable Gmail API
- Create OAuth 2.0 credentials (Desktop app type)
- Download credentials.json and place in project root

5. Configure .env

Create a .env file with:
MY_EMAIL=your_email@gmail.com
GROQ_API_KEY=gsk_your_groq_api_key_here

6. Add Yourself as a Test User

- Go to Google Cloud Console -> APIs & Services -> OAuth consent screen
- Add your email to Test users
- Click Save

7. Run the Application

streamlit run app.py

Open your browser at http://localhost:8501

## 🎮 How to Use

Option 1: Use the Email Form
- Enter recipient email
- Add subject and message
- Click "Send Email"
- Authorize Google (first time only)
- Email sent!

Option 2: Use Natural Language
- Type a request like "Send an email to test@gmail.com"
- The AI agent will guide you
- Confirm the draft
- Email sent!

## 🔧 Troubleshooting

Error: "Google hasn't verified this app"
Solution: Add your email to Test users in Google Cloud Console

Error: "ModuleNotFoundError"
Solution: Run pip install -r requirements.txt

Error: "credentials.json not found"
Solution: Download from Google Cloud Console and place in project root

## 👤 Author

Sujal Gautam
- Passionate about cybersecurity and AI
- From Nepal 🇳🇵

## 📚 Course

Created as the final capstone project for the 12-Day Data Science & ML with GenAI Bootcamp.

## 🤝 Acknowledgments

- Google ADK for the agent framework
- Groq for providing LLM access
- Streamlit for the UI framework
- Mentor for guidance throughout the bootcamp

## 📝 License

MIT License - feel free to use and modify!

---
