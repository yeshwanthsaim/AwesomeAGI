"""LangGraph flow wiring for the AGI loop."""
from typing import Literal
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver

from graph.state import AgentState
from agents.planner import rule_based_plan, llm_plan
from agents.reflector import assess_results
from tools.browser import make_driver
from tools.apple_maps import run_search
from memory.chroma_store import CompanyMemory

def node_plan(state: AgentState) -> AgentState:
    """Produce a plan; use LLM if configured, else rule-based."""
    plan = llm_plan(state.query)
    state.plan = plan
    return state

def node_search(state: AgentState) -> AgentState:
    """Run Apple Maps search via Selenium and attach results to state."""
    driver = make_driver(headless=state.headless)
    try:
        results = run_search(driver, state.query, state.city, max_results=state.max_results)
        state.results = results
    finally:
        driver.quit()
    return state

def node_persist(state: AgentState) -> AgentState:
    """Persist results to Chroma memory."""
    mem = CompanyMemory()
    mem.upsert_results(state.query, state.city, state.results or [])
    return state

def node_reflect(state: AgentState) -> AgentState:
    """Assess and possibly trigger refinement."""
    feedback = assess_results(state.results, min_count=3)
    if not feedback["ok"] and feedback.get("suggested_query"):
        state.errors.append(feedback["reason"])  # track issue
        state.query = feedback["suggested_query"]
        state.refined = True
    else:
        state.refined = False
    return state

def router(state: AgentState) -> Literal["search", "end"]:
    """If refinement flagged, search again; otherwise end."""
    if state.refined:
        return "search"
    return "end"

def build_graph():
    graph = StateGraph(AgentState)
    graph.add_node("plan", node_plan)
    graph.add_node("search", node_search)
    graph.add_node("persist", node_persist)
    graph.add_node("reflect", node_reflect)

    graph.set_entry_point("plan")
    graph.add_edge("plan", "search")
    graph.add_edge("search", "persist")
    graph.add_edge("persist", "reflect")
    graph.add_conditional_edges("reflect", router, {"search": "search", "end": END})

    memory = MemorySaver()
    return graph.compile(checkpointer=memory)
