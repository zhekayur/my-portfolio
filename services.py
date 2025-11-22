import os
import gspread
import requests
from google.oauth2.service_account import Credentials
from flask import current_app
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

class GoogleSheetsService:
    def __init__(self):
        self.client = None
        self.sheet = None
        self._initialize()

    def _initialize(self):
        try:
            service_account_file = os.getenv('SERVICE_ACCOUNT_FILE', 'service_account.json')
            scopes = ['https://www.googleapis.com/auth/spreadsheets']
            
            creds = Credentials.from_service_account_file(service_account_file, scopes=scopes)
            self.client = gspread.authorize(creds)
            
            sheet_url = os.getenv('SHEET_URL')
            if not sheet_url:
                raise ValueError("SHEET_URL environment variable is not set")
                
            self.sheet = self.client.open_by_url(sheet_url).sheet1
        except Exception as e:
            print(f"Error initializing Google Sheets: {e}")
            # We don't raise here to avoid crashing the app on startup if creds are missing,
            # but we should handle it when trying to append.

    def _get_sheet(self):
        if not self.sheet:
            self._initialize()
        return self.sheet

    def append_contact_data(self, name, email, message, package="Custom"):
        """Appends a new row of contact data to the Google Sheet."""
        try:
            sheet = self._get_sheet()
            if not sheet:
                print("Google Sheets service is not available. Cannot append data.")
                return
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            # Append row: [Timestamp, Name, Email, Message, Package]
            sheet.append_row([timestamp, name, email, message, package])
            print("Data appended to Google Sheet successfully.")
        except Exception as e:
            print(f"Failed to append data to Google Sheet: {e}")

# --- Telegram Service ---
class TelegramService:
    @staticmethod
    def send_notification(name, email, message, package="Custom"):
        """Sends a notification message to Telegram."""
        token = os.getenv("TELEGRAM_BOT_TOKEN")
        chat_id = os.getenv("TELEGRAM_CHAT_ID")

        if not token or not chat_id:
            print("Telegram credentials not found. Skipping notification.")
            return

        text = (
            f"🚀 *New Contact Form Submission*\n\n"
            f"👤 *Name:* {name}\n"
            f"📧 *Email:* {email}\n"
            f"📦 *Package:* {package}\n"
            f"📝 *Message:*\n{message}"
        )
        
        url = f"https://api.telegram.org/bot{token}/sendMessage"
        payload = {
            "chat_id": chat_id,
            "text": text,
            "parse_mode": "Markdown"
        }

        try:
            response = requests.post(url, json=payload)
            if response.status_code == 200:
                print("Telegram notification sent successfully.")
            else:
                print(f"Failed to send Telegram notification: {response.text}")
        except Exception as e:
            print(f"Error sending Telegram notification: {e}")
            return False

# Initialize services
sheets_service = GoogleSheetsService()
