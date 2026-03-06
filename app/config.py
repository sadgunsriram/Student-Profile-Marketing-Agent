from dotenv import load_dotenv
import os

load_dotenv()

# -------------------------------
#  Database
# -------------------------------
DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/ai_calling_agent"

# -------------------------------
#  Twilio Credentials
# -------------------------------
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_PHONE_NUMBER = os.getenv("TWILIO_PHONE_NUMBER")
BASE_URL = os.getenv("BASE_URL")

# -------------------------------
#  External APIs
# -------------------------------
YES_API_URL = os.getenv("YES_API_URL")
NO_API_URL = os.getenv("NO_API_URL")

