from langgraph.graph import StateGraph, END
from typing import TypedDict

from app.agent.tools.faq_tool import FAQTool
from app.agent.memory.store import get_memory, set_memory, clear_memory
from app.agent.llm.provider import get_llm


# -------- STATE --------
class AgentState(TypedDict):
    input: str
    output: str
    tool_used: str
    thread_id: str


# -------- INIT --------
faq_tool = FAQTool()
llm = get_llm()


# -------- NODE --------
def agent_node(state: AgentState):
    user_input = state["input"]
    thread_id = state["thread_id"]
    text = user_input.lower()

    memory = get_memory(thread_id)

    # 🔁 STEP 1 — handle YES / NO / FOLLOW-UP
    if memory.get("step") == "awaiting_confirmation":
        data = memory.get("data", {})

        if "yes" in text or text.strip() == "y":
            clear_memory(thread_id)

            prompt = f"""
            You are OpsBot.

            User confirmed they want FULL company information.

            Data:
            {data}

            Return:
            - Clean Slack formatted
            - Bullet points
            - Structured
            """
            return {
                "output": llm.generate(prompt),
                "tool_used": None
            }

        elif "no" in text or text.strip() == "n":
            clear_memory(thread_id)

            prompt = f"""
            You are OpsBot.

            User does NOT want full company info.

            User message:
            "{user_input}"

            Data:
            {data}

            Instructions:
            - Extract what user actually wants
            - Return only relevant info
            - Keep concise
            """
            return {
                "output": llm.generate(prompt),
                "tool_used": None
            }

        else:
            clear_memory(thread_id)

            prompt = f"""
            You are OpsBot.

            User follow-up request:
            "{user_input}"

            Data:
            {data}

            Instructions:
            - Understand intent
            - Return only relevant part
            """
            return {
                "output": llm.generate(prompt),
                "tool_used": None
            }

    # 🚀 STEP 2 — INTENT DETECTION (FIXED)
    intent_prompt = f"""
    You are an AI assistant.

    Determine if the user is asking about company-related information.

    Respond ONLY with:
    YES or NO

    User: {user_input}
    """

    decision = llm.generate(intent_prompt).strip().upper()

    # ❌ NOT company-related → normal LLM
    if "NO" in decision:
        return {
            "output": llm.generate(user_input),
            "tool_used": None
        }

    # ✅ company-related → use FAQ tool
    data = faq_tool.run(user_input)

    if not data:
        return {
            "output": llm.generate(user_input),
            "tool_used": None
        }

    # 🎯 specific query → direct answer
    if any(word in text for word in ["founder", "owner", "ceo"]):
        prompt = f"""
        You are OpsBot.

        User asked a specific question.

        Data:
        {data}

        Return ONLY the direct answer.
        """
        return {
            "output": llm.generate(prompt),
            "tool_used": "FAQTool"
        }

    # 📦 broad query → ask confirmation
    set_memory(thread_id, {
        "step": "awaiting_confirmation",
        "data": data
    })

    return {
        "output": "Do you want full company details? (yes/no)",
        "tool_used": "FAQTool"
    }


# -------- GRAPH --------
graph = StateGraph(AgentState)

graph.add_node("agent", agent_node)
graph.set_entry_point("agent")
graph.add_edge("agent", END)

app_graph = graph.compile()


# -------- PUBLIC FUNCTION --------
def run_agent(user_input: str, thread_id: str) -> dict:
    result = app_graph.invoke({
        "input": user_input,
        "thread_id": thread_id
    })

    return {
        "output": result.get("output", ""),
        "tool_used": result.get("tool_used")
    }