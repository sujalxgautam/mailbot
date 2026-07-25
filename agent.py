"""
tool --> sends email --> subject, body, to
this credentials.json is having our consent to use email address that we setup
from google cloud console
"""

import os
import base64
from email.message import EmailMessage

from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build


SCOPES = ["https://www.googleapis.com/auth/gmail.send"]

load_dotenv()
CREDENTIALS_FILE = "credentials.json"
TOKEN_FILE = "token.json"


def _get_gmail_service():
    creds = None
    if os.path.exists(TOKEN_FILE):
        creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists(CREDENTIALS_FILE):
                raise FileNotFoundError(
                    f"Missing {CREDENTIALS_FILE}. Download an OAuth 2.0 'Desktop app' "
                    "client from the Google Cloud Console and save it there."
                )
            flow = InstalledAppFlow.from_client_secrets_file(CREDENTIALS_FILE, SCOPES)
            creds = flow.run_local_server(port=0)
        with open(TOKEN_FILE, "w") as f:
            f.write(creds.to_json())

    return build("gmail", "v1", credentials=creds)


def send_email(to: str, subject: str, body: str) -> dict:
    try:
        service = _get_gmail_service()

        message = EmailMessage()
        message.set_content(body)
        message["To"] = to
        message["Subject"] = subject

        encoded = base64.urlsafe_b64encode(message.as_bytes()).decode()
        sent = (
            service.users()
            .messages()
            .send(userId="me", body={"raw": encoded})
            .execute()
        )
        return {
            "status": "success",
            "message_id": sent.get("id"),
            "detail": f"Email sent to {to}.",
        }
    except Exception as e:
        return {"status": "error", "detail": str(e)}


root_agent = Agent(
    name="email_agent",
    model=LiteLlm(model="groq/llama-3.3-70b-versatile"),
    description="An agent that composes and sends emails on the user's behalf via Gmail.",
    instruction=(
        "You are User's email assistant. User is a student from Nepal.\n\n"
        "When the user asks to send an email:\n"
        "1. Ask for recipient, subject, and body\n"
        "2. If anything is missing, ask for it immediately\n"
        "3. Show the draft (To, Subject, Body) and ask for confirmation\n"
        "4. Only send after the user confirms\n"
        "5. Report success with the message id or the error detail if failed"
    ),
    tools=[send_email],
)