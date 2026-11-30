"""Google Calendar tools for the agent: check today's schedule and create an event."""
from datetime import datetime, timedelta
from pathlib import Path

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from langchain_core.tools import tool

SCOPES = ["https://www.googleapis.com/auth/calendar"]
BASE = Path(__file__).resolve().parent
CREDENTIALS_FILE = BASE / "credentials.json"   # downloaded from Google Cloud (never commit this file)
TOKEN_FILE = BASE / "token.json"               # created after the first login (never commit this file)
TIMEZONE = "Asia/Colombo"


def get_service():
    """Log in to Google (the first time a browser window opens) and return the Calendar API client."""
    creds = None
    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(str(CREDENTIALS_FILE), SCOPES)
            creds = flow.run_local_server(port=0)
        TOKEN_FILE.write_text(creds.to_json())
    return build("calendar", "v3", credentials=creds)


def parse_date(text):
    text = (text or "today").strip().lower()
    if text == "today":
        return datetime.now().date()
    if text == "tomorrow":
        return (datetime.now() + timedelta(days=1)).date()
    return datetime.strptime(text, "%Y-%m-%d").date()


def parse_time(text):
    text = text.strip().upper().replace(".", "")
    for fmt in ("%H:%M", "%I:%M %p", "%I %p", "%I:%M%p", "%I%p"):
        try:
            return datetime.strptime(text, fmt).time()
        except ValueError:
            continue
    raise ValueError(f"Could not understand the time '{text}'. Use a format like 15:00.")


@tool
def get_todays_schedule() -> str:
    """Get today's events from the user's Google Calendar."""
    service = get_service()
    start = datetime.now().astimezone().replace(hour=0, minute=0, second=0, microsecond=0)
    end = start + timedelta(days=1)
    events = service.events().list(
        calendarId="primary", timeMin=start.isoformat(), timeMax=end.isoformat(),
        singleEvents=True, orderBy="startTime",
    ).execute().get("items", [])
    if not events:
        return "There are no events on the calendar today."
    lines = []
    for event in events:
        when = event["start"].get("dateTime", event["start"].get("date", ""))
        lines.append(f"{when[11:16] if 'T' in when else 'All day'} - {event.get('summary', '(no title)')}")
    return "\n".join(lines)


@tool
def create_calendar_event(title: str, date: str, start_time: str, duration_minutes: int = 60) -> str:
    """Create an event in the user's Google Calendar. date is YYYY-MM-DD (or 'today' / 'tomorrow'), start_time is 24-hour HH:MM such as 15:00."""
    try:
        day = parse_date(date)
        start = datetime.combine(day, parse_time(start_time))
        end = start + timedelta(minutes=int(duration_minutes))
    except ValueError as error:
        return f"Could not create the event: {error}"
    body = {
        "summary": title,
        "start": {"dateTime": start.isoformat(), "timeZone": TIMEZONE},
        "end": {"dateTime": end.isoformat(), "timeZone": TIMEZONE},
    }
    created = get_service().events().insert(calendarId="primary", body=body).execute()
    return f"Created the event '{title}' on {day:%A, %d %B %Y} from {start:%H:%M} to {end:%H:%M}. Link: {created.get('htmlLink', '')}"