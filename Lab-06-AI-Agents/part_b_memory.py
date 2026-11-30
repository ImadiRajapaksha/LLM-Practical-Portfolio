"""Part B: an agent with memory stored in SQLite.
Usage: python part_b_memory.py            (agent with memory)
       python part_b_memory.py --no-memory (the same agent without the memory tool)
       python part_b_memory.py --reset     (delete everything in the memory database)"""
import sys

from agent_core import chat
from tools import calculator, clear_memory, save_message, search_memory

SYSTEM_PROMPT = (
    "You are a friendly assistant. Use the calculator tool for calculations. "
    "If the user asks about something they told you earlier, such as their name, call search_memory first and answer from its result. "
    "If the user is just telling you something, reply briefly and politely."
)


def remember(question, answer):
    """Save the user's message after the agent has answered."""
    save_message("user", question)


if __name__ == "__main__":
    if "--reset" in sys.argv:
        clear_memory()
        print("Memory cleared.")
    elif "--no-memory" in sys.argv:
        chat([calculator], SYSTEM_PROMPT)
    else:
        chat([calculator, search_memory], SYSTEM_PROMPT, on_turn_end=remember)