# Lab 06: Building a Tool-Using AI Agent

## Laboratory Session

**Lab 06: AI Agents.** Building AI agents that use local language models to call tools: a calculator, system tools, memory, a RAG search over documents and Google Calendar, plus a simple n8n workflow.

## Objective

To understand how an AI agent works: a language model that decides when to call a tool, receives the tool's result and then answers. The agents in this lab run on a local Llama 3.2 3B model through Ollama and are built up in stages, from a single calculator tool to a multi-tool agent with SQLite memory, a RAG search tool over the Lab 5 knowledge base and Google Calendar tools. The last part runs a simple agent in the n8n workflow platform.

## Tasks and Implementation

- **Code:** [`tools.py`](tools.py) (the tools), [`agent_core.py`](agent_core.py) (the agent loop), [`calendar_tools.py`](calendar_tools.py) (Google Calendar tools) and the runner scripts [`part_a_calculator.py`](part_a_calculator.py), [`part_a_multi_tools.py`](part_a_multi_tools.py), [`part_b_memory.py`](part_b_memory.py), [`part_c_rag_agent.py`](part_c_rag_agent.py) and [`part_d_calendar_agent.py`](part_d_calendar_agent.py)
- **Dependencies:** [`requirements.txt`](requirements.txt)
- **Evidence:** [`screenshots/`](screenshots/)
- **Model:** Llama 3.2 3B through Ollama, with tools registered using LangChain
- **Not included in the repository:** the Google login files (`credentials.json` and `token.json`), the memory database and the virtual environment

**How the agent works** ([`agent_core.py`](agent_core.py)): the tools are registered with the model. The agent loop sends the conversation to the model. If the model asks for a tool, the loop runs it, adds the result to the conversation and asks the model again. When the model answers without requesting a tool, that answer is shown to the user. The loop stops after 5 steps, and tool errors are returned to the model as text instead of stopping the program.

**Safety choices:** the calculator parses the expression with Python's `ast` module and does not use `eval`, and the file tools can only read and write inside one folder (`MSC AI` on the Desktop), even if the model asks for another path.

| Part | Task | What was done |
|------|------|---------------|
| A | Calculator agent | A `calculator` tool that computes the result and also opens the Windows Calculator and types the calculation with pyautogui |
| A | Exercise: multiple tools | Added tools for the date and time, writing in Notepad, file search, file creation and system information, and tested six queries |
| B | Memory | Stored the user's messages in a SQLite database and added a `search_memory` tool; compared the agent with and without it |
| C | RAG-powered agent | Added a `search_documents` tool that searches the ChromaDB knowledge base built in Lab 5, next to the calculator and memory tools |
| D | Google Calendar | Created a Google Cloud project, enabled the Calendar API, set up OAuth for a desktop app and added tools to check today's schedule and to create events |
| E | n8n | Ran n8n locally in Docker and built a chat workflow with an AI Agent node using the local Ollama model |

**How to run it:**
```
py -3.12 -m venv agent_env
.\agent_env\Scripts\Activate.ps1
pip install -r requirements.txt
python part_a_calculator.py "Calculate 25 × 4"
python part_a_multi_tools.py "What is the date today?"
python part_b_memory.py
python part_c_rag_agent.py "What is retrieval augmented generation?"
python part_d_calendar_agent.py "What is on my calendar today?"
```

## Results and Evidence

**Environment:** ![Environment setup](screenshots/01-environment-setup.png)

**Part A: calculator agent.** The request "Calculate 25 × 4" made the model call `calculator({'expression': '25 * 4'})`. The tool returned `25 * 4 = 100`, the Windows Calculator opened and typed the calculation, and the agent answered "The result of 25 × 4 is 100."

![Calculator agent](screenshots/02-calculator-agent.png)

**Part A exercise: six test queries** (the folder in the lab sheet, `D:\MSC AI`, was replaced by an `MSC AI` folder on the Desktop):

| # | Query | Tool called | Result |
|---|-------|-------------|--------|
| 1 | Calculate 25 × 4 | `calculator` | 100 |
| 2 | What is the date today? | `get_current_datetime` | "Monday, 30 November 2026, 01:30 PM" |
| 3 | Open Notepad and write Hello Students | `open_notepad` | Notepad opened and the text was typed; the final reply only repeated "Hello Students" |
| 4 | Find all PDF files in the MSC AI folder | `search_files` | The tool returned 4 files (Weeks 1, 3, 4 and 5), but the agent's reply listed 5, including a Week-2 file that does not exist in the folder |
| 5 | Create a file called test.txt in the MSC AI folder with Hello World | `create_text_file` | The file was created with the content "Hello World" |
| 6 | Show my computer specifications | `system_information` | Windows 10, AMD64, Intel processor with 2 physical and 4 logical cores, 7.9 GB of memory |

| Date and time | Notepad | File search |
|---|---|---|
| <img src="screenshots/03-datetime-tool.png" width="300"> | <img src="screenshots/04-notepad-tool.png" width="300"> | <img src="screenshots/05-file-search-tool.png" width="300"> |

| File creation | System information |
|---|---|
| <img src="screenshots/06-file-creation-tool.png" width="300"> | <img src="screenshots/07-system-info-tool.png" width="300"> |

**Part B: memory.** Each question is handled on its own, so the agent can only remember through the SQLite database.

- **Without the memory tool:** the agent could not know the name the user had given earlier, and its replies were messy, with raw tool-call text printed instead of an answer.
- **With the memory tool:** the statement "My name is ..." was saved. In a completely new session, the question "What is my name?" made the agent call `search_memory({'query': 'my name'})`, which returned "- My name is ...", and the agent greeted the user by that name.

| Without memory | With memory (new session) |
|---|---|
| <img src="screenshots/08-memory-without.png" width="400"> | <img src="screenshots/09-memory-with.png" width="400"> |

**Part C: RAG agent.**
- "What is retrieval augmented generation?" made the agent call `search_documents`, which returned passages from Week-5.pdf (pages 21, 7 and 25). The agent summarised the four steps (indexing, retrieval, augmentation and generation) correctly, but did not name the source file and page as its instructions asked, and it repeated itself.
- "What is 15 percent of 240?" made it call `calculator('15 * 240 / 100')`, which returned 36.
- "What is my name?" called `search_memory('name')`, which returned both the earlier question and the statement with the name. The agent ignored the result and said it had no information about the user's name.

![RAG agent](screenshots/10-rag-agent.png)

**Part D: Google Calendar.** The first run opened a Google login in the browser and saved a login token. "What is on my calendar today?" returned "No events are scheduled for today." The request "Create an event called Study session tomorrow at 3 PM for 1 hour" made the model call `create_calendar_event` with `date` 2026-12-01, `start_time` 15:00 and `duration_minutes` 60, and the event then appeared in Google Calendar.

| Schedule check | Event created | Event in Google Calendar |
|---|---|---|
| <img src="screenshots/11-calendar-schedule.png" width="300"> | <img src="screenshots/12-calendar-event-created.png" width="300"> | <img src="screenshots/13-calendar-event-in-google.png" width="300"> |

**Part E: n8n.** n8n ran locally in a Docker container at `localhost:5678`. The workflow "Simple university assistant" has an **On chat message** trigger connected to an **AI Agent** node, which uses an **Ollama Chat Model** node (`llama3.2:3b`, base URL `http://host.docker.internal:11434`) and a system message. A test question in the n8n chat window was answered by the local model.

| n8n running | Workflow | Chat test |
|---|---|---|
| <img src="screenshots/14-n8n-running.png" width="300"> | <img src="screenshots/15-n8n-workflow.png" width="300"> | <img src="screenshots/16-n8n-chat.png" width="300"> |

The Google Calendar tools inside n8n and the "Intelligent University Assistant" exercise were not completed, because that part of the lab was optional. The calendar tools were built in Python instead (Part D).

## Observations

- **Tool calling worked for clear single requests:** a 3 billion parameter model chose the correct tool on the first try for all six exercise queries, the RAG question and the calendar request, and it filled in the arguments correctly, including a computed date.
- **The final answer cannot be trusted just because a tool ran:** in the file search, the tool returned four files but the agent reported five. In Part C the memory tool returned the right line, but the agent still said it did not know the name. The tool result should be treated as the evidence, and the model's summary as something to check.
- **Small-model failures:** in some turns the model printed a tool call as plain text instead of making a real tool call, and in the no-memory run it described a tool that was not registered. Running the same request again or wording it more directly usually helps.
- **Memory design:** the memory stores every message the user sends, including questions, so a search for "name" returns the earlier question as well as the statement, which confused the agent. Saving only statements, or searching by meaning with embeddings instead of simple keyword matching, would work better.
- **Handling each turn on its own:** the agent gets only the system prompt and the current message, so anything it remembers must come from a tool. This keeps the context short for the small model and makes the effect of the memory tool visible.
- **RAG as a tool:** reusing the Lab 5 knowledge base as a tool was straightforward. The agent decides when to search, but it does not always cite sources unless pushed.
- **Safety:** an agent that controls the computer needs limits. The file tools only work inside one folder, and the calculator evaluates arithmetic only. The Google login uses an OAuth client in testing mode with a single test user, and the two login files were kept out of the repository.
- **Speed:** on a laptop with about 8 GB of RAM and no GPU, each answer took up to about a minute.
- **Challenges:** a long install command was split in two when pasted, so the second half had to be run again, and a dependency list was first saved in the wrong folder and then moved. The lab sheet's `D:\MSC AI` folder did not exist on this laptop, so a folder on the Desktop was used.

## Learning Outcomes

- Understood how an AI agent works: tools, the model's decision to call one, the result and the final answer.
- Built tools with LangChain for a local Ollama model and wrote the agent loop that runs them.
- Added memory with SQLite and saw how it changes the agent's behaviour across sessions.
- Combined the agent with the RAG pipeline from Lab 5.
- Used OAuth to give an application access to Google Calendar, and kept the credentials out of version control.
- Ran an agent workflow in n8n with a local model.
- Learned the limits of small models as agents, such as malformed tool calls and answers that contradict the tool result, and why tools need safety limits.