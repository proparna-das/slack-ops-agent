from langgraph.graph import StateGraph, END
from typing import TypedDict

from app.agent.llm.provider import generate_response
from app.agent.tools.faq_tool import FAQTool


# -------- STATE --------
class AgentState(TypedDict):
    input: str
    output: str


# -------- INIT --------
faq_tool = FAQTool()


# -------- NODE --------
def agent_node(state: AgentState):
    user_input = state["input"]

    # Step 1 — decision
    decision_prompt = f"""
    Decide:
    - If question is about company, repo, founder, tech stack → USE_TOOL
    - Else → USE_LLM

    Question: {user_input}
    """

    decision = generate_response(decision_prompt).strip()

    # Step 2 — route
    if "USE_TOOL" in decision:
        result = faq_tool.run(user_input)
        return {
            "output": result,
            "tool_used": "FAQTool"
        }
    else:
        result = generate_response(user_input)

    return {"output": result}


# -------- GRAPH --------
graph = StateGraph(AgentState)

graph.add_node("agent", agent_node)

graph.set_entry_point("agent")
graph.add_edge("agent", END)

app_graph = graph.compile()


# -------- PUBLIC FUNCTION --------
def run_agent(user_input: str) -> dict:
    result = app_graph.invoke({"input": user_input})

    return {
        "output": result.get("output", ""),
        "tool_used": result.get("tool_used")
    }