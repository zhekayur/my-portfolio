import gspread
from google.oauth2.service_account import Credentials

# Path to your existing Airflow JSON key file
SERVICE_ACCOUNT_FILE = 'service_account.json'  # or airflow-demo-key.json if named differently

# Scopes required for Google Sheets
SCOPES = ['https://www.googleapis.com/auth/spreadsheets']

# Authenticate
creds = Credentials.from_service_account_file(SERVICE_ACCOUNT_FILE, scopes=SCOPES)
client = gspread.authorize(creds)

# Open your sheet by URL
SHEET_URL = "https://docs.google.com/spreadsheets/d/1iKbT78zfZtEyoZcefX2EI_aea5laL9BbwSO_33RIzis/edit#gid=0"
sheet = client.open_by_url(SHEET_URL)
worksheet = sheet.sheet1

# Append a test row
worksheet.append_row(["Test Name", "test@example.com", "This is a connection test."])

print("✅ Successfully appended a test row to Google Sheets!")
