"""Part D: an agent that can check today's schedule and create events in Google Calendar."""
import sys
from datetime import datetime

from agent_core import chat
from calendar_tools import create_calendar_event, get_todays_schedule
from tools import get_current_datetime

SYSTEM_PROMPT = (
    f"You are a scheduling assistant. Today is {datetime.now():%A, %Y-%m-%d}. "
    "Use get_todays_schedule to answer questions about today's events. "
    "Use create_calendar_event to add an event: give the date as YYYY-MM-DD and the start time as 24-hour HH:MM. "
    "After using a tool, tell the user clearly what happened."
)

if __name__ == "__main__":
    chat([get_todays_schedule, create_calendar_event, get_current_datetime], SYSTEM_PROMPT, question=" ".join(sys.argv[1:]) or None)