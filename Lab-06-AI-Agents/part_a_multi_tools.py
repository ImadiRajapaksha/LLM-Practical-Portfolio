"""Part A exercise: an agent with several tools. Usage: python part_a_multi_tools.py ["What is the date today?"]"""
import sys

from agent_core import chat
from tools import calculator, create_text_file, get_current_datetime, open_notepad, search_files, system_information

TOOLS = [calculator, get_current_datetime, open_notepad, search_files, create_text_file, system_information]

SYSTEM_PROMPT = (
    "You are a helpful assistant that controls a Windows computer with tools. "
    "Always use the matching tool: calculator for maths, get_current_datetime for the date or time, "
    "open_notepad to write text in Notepad, search_files to find files, create_text_file to create a file, "
    "and system_information for computer specifications. "
    "Files can only be searched and created inside the folder named 'MSC AI' on the Desktop, "
    "so if the user mentions another folder such as D:\\MSC AI, use the MSC AI folder. "
    "After using a tool, tell the user clearly what happened."
)

if __name__ == "__main__":
    chat(TOOLS, SYSTEM_PROMPT, question=" ".join(sys.argv[1:]) or None)