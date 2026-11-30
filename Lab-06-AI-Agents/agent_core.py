"""The agent: a language model that can decide to call tools, see their results and answer."""
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_ollama import ChatOllama

MODEL = "llama3.2:3b"
MAX_STEPS = 5


def build_llm(tools):
    """Create the Ollama model and register the tools with it."""
    llm = ChatOllama(model=MODEL, temperature=0, num_ctx=4096)
    return llm.bind_tools(tools)


def run_agent(llm_with_tools, tools, messages, max_steps=MAX_STEPS, verbose=True):
    """The agent loop: ask the model, run any tool it requests, give it the result, repeat until it answers."""
    tools_by_name = {t.name: t for t in tools}
    for _ in range(max_steps):
        response = llm_with_tools.invoke(messages)
        messages.append(response)
        if not response.tool_calls:
            return response.content
        for call in response.tool_calls:
            if verbose:
                print(f"  [tool call]   {call['name']}({call['args']})")
            tool = tools_by_name.get(call["name"])
            try:
                result = tool.invoke(call["args"]) if tool else f"Unknown tool: {call['name']}"
            except Exception as error:
                result = f"Tool error: {error}"
            if verbose:
                print(f"  [tool result] {result}")
            messages.append(ToolMessage(content=str(result), tool_call_id=call["id"]))
    return "I could not finish this request within the allowed number of steps."


def chat(tools, system_prompt, on_turn_end=None, question=None, llm=None):
    """Run the agent in the terminal. Each question is handled on its own, so any memory must come from a tool."""
    llm = llm or build_llm(tools)

    def ask(text):
        messages = [SystemMessage(system_prompt), HumanMessage(text)]
        answer = run_agent(llm, tools, messages)
        if on_turn_end:
            on_turn_end(text, answer)
        return answer

    if question:
        print("You:", question)
        print("Agent:", ask(question))
        return
    print("Type a request, or 'quit' to stop.")
    while True:
        text = input("\nYou: ").strip()
        if text.lower() in {"quit", "exit", ""}:
            break
        print("Agent:", ask(text))