"""Part A: a calculator agent. Usage: python part_a_calculator.py ["Calculate 25 x 4"]"""
import sys

from agent_core import chat
from tools import calculator

SYSTEM_PROMPT = "You are a helpful assistant. Use the calculator tool for every calculation, then tell the user the result."

if __name__ == "__main__":
    chat([calculator], SYSTEM_PROMPT, question=" ".join(sys.argv[1:]) or None)