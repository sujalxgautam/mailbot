# MailBot - AI Email Assistant

An AI-powered email assistant that writes and sends emails for you using Groq's Llama 3.3 model and Gmail integration.

## What is MailBot?

MailBot is your personal AI email assistant. Just tell it what you want to say, and it will compose a professional email and send it through your Gmail account. Built with Google's Agent Development Kit (ADK).

## Features

- 🤖 **AI-Powered Composition**: Let AI write professional emails for you
- 📧 **Gmail Integration**: Send emails directly from your account
- 🔐 **Secure Authentication**: Uses Google OAuth 2.0
- 💬 **Natural Language**: Just describe what you want to say

## Prerequisites

Before you start, you'll need:

- Python 3.9 or higher
- A Google Cloud Project with Gmail API enabled
- A Groq API key (for Llama 3.3 model)
- Gmail account

## Quick Installation

# 1. Clone the repository
git clone https://github.com/yourusername/mailbot.git
cd mailbot

# 2. Create virtual environment
python -m venv .venv
### On linux
source .venv/bin/activate  
### On Windows: 
.venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up Google OAuth
 Download credentials.json from Google Cloud Console and place in project folder

# 5. Way to run
Recommended Way (Full AI Features):
#### source .evn && adk web .
Another way to do it: Not recommended. The code is still incomplete doesn't provide full features
#### streamlit run app.py

## Project Structure:
mailbot/\
├── agent.py             # Core ADK agent with Gmail integration\
├── app.py              # Streamlit interface (limited functionality)\
├── requirements.txt    # Python dependencies\
├── .env               # Environment variables (DO NOT COMMIT)\
├── .gitignore         # Git ignore rules\
├── credentials.json   # Google OAuth credentials (DO NOT COMMIT)\
└── token.json         # OAuth token cache (DO NOT COMMIT)\

## License
MIT License

## Author
Sujal | Nepal 🇳🇵