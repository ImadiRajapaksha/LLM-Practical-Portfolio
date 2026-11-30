"""Part C: an agent with a calculator, memory and a RAG search tool over the Lab 5 knowledge base."""
import sys

from agent_core import chat
from tools import calculator, save_message, search_documents, search_memory

SYSTEM_PROMPT = (
    "You are a university assistant with three tools. "
    "Use calculator for maths. Use search_memory when the user asks about something they told you earlier. "
    "Use search_documents for questions about the module content (NLP, neural networks, LLMs, prompting, RAG) and answer ONLY from the passages it returns, "
    "mentioning the source file and page. If the passages do not contain the answer, say so."
)


def remember(question, answer):
    save_message("user", question)


if __name__ == "__main__":
    chat([calculator, search_memory, search_documents], SYSTEM_PROMPT, on_turn_end=remember, question=" ".join(sys.argv[1:]) or None)