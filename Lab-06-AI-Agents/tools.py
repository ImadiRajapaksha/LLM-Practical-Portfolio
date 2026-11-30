"""Tools that the AI agent can call."""
import ast
import operator
import platform
import re
import sqlite3
import subprocess
import time
from datetime import datetime
from pathlib import Path

from langchain_core.tools import tool

# The agent may only read and write files inside this folder
SAFE_ROOT = Path.home() / "Desktop" / "MSC AI"
SAFE_ROOT.mkdir(parents=True, exist_ok=True)

LAB5_DIR = Path(__file__).resolve().parent.parent / "Lab-05-RAG-Pipeline"
DB_PATH = Path(__file__).with_name("memory.db")


# ---------------------------------------------------------------- calculator
_OPERATORS = {
    ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul,
    ast.Div: operator.truediv, ast.FloorDiv: operator.floordiv, ast.Mod: operator.mod, ast.Pow: operator.pow,
}


def safe_eval(expression):
    """Evaluate a basic arithmetic expression without using eval()."""
    text = expression.replace("×", "*").replace("÷", "/").replace("^", "**").replace(",", "")

    def walk(node):
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            value = walk(node.operand)
            return value if isinstance(node.op, ast.UAdd) else -value
        if isinstance(node, ast.BinOp) and type(node.op) in _OPERATORS:
            left, right = walk(node.left), walk(node.right)
            if isinstance(node.op, ast.Pow) and abs(right) > 100:
                raise ValueError("Exponent too large")
            return _OPERATORS[type(node.op)](left, right)
        raise ValueError("Only numbers and + - * / // % ** are allowed")

    result = walk(ast.parse(text.strip(), mode="eval").body)
    return int(result) if isinstance(result, float) and result.is_integer() else round(result, 10)


def type_in_calculator(expression):
    """Open the Windows Calculator and type the calculation so the user can watch it."""
    import pyautogui  # imported here so the other tools work even if pyautogui is missing

    subprocess.Popen(["calc.exe"])
    time.sleep(2.5)
    try:
        import pygetwindow as gw

        windows = gw.getWindowsWithTitle("Calculator")
        if windows:
            windows[0].activate()
    except Exception:
        pass
    time.sleep(0.5)
    keys = expression.replace(" ", "").replace("×", "*").replace("÷", "/").replace(",", "")
    pyautogui.write(keys + "=", interval=0.2)


@tool
def calculator(expression: str) -> str:
    """Calculate a maths expression such as '25 * 4'. Opens the Windows Calculator and types the calculation."""
    try:
        result = safe_eval(expression)
    except Exception as error:
        return f"Could not calculate '{expression}': {error}"
    try:
        type_in_calculator(expression)
    except Exception as error:
        return f"{expression} = {result} (the Calculator window could not be controlled: {error})"
    return f"{expression} = {result}"


# ------------------------------------------------------------ system tools
@tool
def get_current_datetime() -> str:
    """Get the current date and time."""
    return datetime.now().strftime("%A, %d %B %Y, %I:%M %p")


@tool
def open_notepad(text: str) -> str:
    """Open Windows Notepad and write the given text into it."""
    import pyautogui

    subprocess.Popen(["notepad.exe"])
    time.sleep(2)
    pyautogui.write(text, interval=0.05)
    return f"Opened Notepad and typed: {text}"


def resolve_in_root(path_text=""):
    """Return a path inside SAFE_ROOT. Paths outside it are redirected into it."""
    text = (path_text or "").strip().strip('"').strip("'")
    if not text:
        return SAFE_ROOT
    path = Path(text)
    if not path.is_absolute():
        path = SAFE_ROOT / path
    resolved = path.resolve()
    if SAFE_ROOT.resolve() in [resolved, *resolved.parents]:
        return resolved
    return SAFE_ROOT / path.name


@tool
def search_files(pattern: str, directory: str = "") -> str:
    """Search for files by name or extension, for example '*.pdf' or 'report'. The search is limited to the MSC AI folder."""
    pattern = pattern.strip()
    if pattern.startswith("."):
        pattern = "*" + pattern
    elif "*" not in pattern:
        pattern = f"*{pattern}*"
    base = resolve_in_root(directory)
    if not base.is_dir():
        base = SAFE_ROOT
    matches = [str(p) for p in base.rglob(pattern) if p.is_file()][:20]
    return "\n".join(matches) if matches else f"No files matching '{pattern}' were found in {base}."


@tool
def create_text_file(filename: str, content: str) -> str:
    """Create a text file with the given content. The file is saved inside the MSC AI folder."""
    path = resolve_in_root(filename)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return f"Created {path} with the content: {content}"


@tool
def system_information() -> str:
    """Get information about this computer: operating system, processor and memory."""
    lines = [
        f"Operating system: {platform.system()} {platform.release()} ({platform.version()})",
        f"Machine: {platform.machine()}",
        f"Processor: {platform.processor()}",
    ]
    try:
        import psutil

        lines.append(f"CPU cores: {psutil.cpu_count(logical=False)} physical, {psutil.cpu_count()} logical")
        lines.append(f"Memory: {psutil.virtual_memory().total / 1024 ** 3:.1f} GB")
    except ImportError:
        pass
    return "\n".join(lines)


# ----------------------------------------------------------- memory (SQLite)
STOPWORDS = {
    "what", "who", "when", "where", "which", "how", "the", "and", "for", "are", "was", "were", "you", "your",
    "can", "did", "does", "have", "has", "that", "this", "with", "about", "tell", "remember", "said", "told",
    "know", "mine", "his", "her", "its", "our", "their", "any", "all", "not",
}


def _connect():
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        "CREATE TABLE IF NOT EXISTS messages "
        "(id INTEGER PRIMARY KEY AUTOINCREMENT, role TEXT, content TEXT, created_at TEXT)"
    )
    return conn


def save_message(role, content):
    with _connect() as conn:
        conn.execute(
            "INSERT INTO messages (role, content, created_at) VALUES (?, ?, ?)",
            (role, content, datetime.now().isoformat(timespec="seconds")),
        )


def clear_memory():
    with _connect() as conn:
        conn.execute("DELETE FROM messages")


@tool
def search_memory(query: str) -> str:
    """Search what the user told the agent earlier, such as their name or preferences. Use it when the user asks about something they said before."""
    words = [w for w in re.findall(r"[a-zA-Z0-9]+", query.lower()) if len(w) > 2 and w not in STOPWORDS]
    with _connect() as conn:
        if words:
            where = " OR ".join(["LOWER(content) LIKE ?"] * len(words))
            rows = conn.execute(
                f"SELECT content FROM messages WHERE role = 'user' AND ({where}) ORDER BY id DESC LIMIT 5",
                [f"%{w}%" for w in words],
            ).fetchall()
        else:
            rows = conn.execute("SELECT content FROM messages WHERE role = 'user' ORDER BY id DESC LIMIT 5").fetchall()
    return "\n".join(f"- {r[0]}" for r in rows) if rows else "No matching memory was found."


# --------------------------------------------------------------- RAG search
_store = None


def get_rag_store():
    from langchain_chroma import Chroma
    from langchain_ollama import OllamaEmbeddings

    return Chroma(
        collection_name="university_docs",
        embedding_function=OllamaEmbeddings(model="qwen3-embedding:0.6b"),
        persist_directory=str(LAB5_DIR / "chroma_db"),
    )


@tool
def search_documents(question: str) -> str:
    """Search the university knowledge base (the module lecture notes) and return the most relevant passages with their source file and page."""
    global _store
    if not (LAB5_DIR / "chroma_db").exists():
        return "The knowledge base was not found. Run ingest.py in Lab-05-RAG-Pipeline first."
    if _store is None:
        _store = get_rag_store()
    results = _store.similarity_search_with_score(question, k=3)
    if not results:
        return "No relevant passages were found."
    return "\n\n".join(
        f"[{doc.metadata.get('source')}, page {doc.metadata.get('page')}] {doc.page_content}" for doc, _ in results
    )