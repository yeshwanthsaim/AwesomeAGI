from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from graph.state import AgentState
from agents.planner import llm_plan
from agents.reflector import assess_results
from tools.browser import make_driver
from tools.apple_maps import run_search
from memory.chroma_store import CompanyMemory

def node_plan(state: AgentState) -> AgentState:
    state.plan = llm_plan(state.query)
    return state

def node_search(state: AgentState) -> AgentState:
    driver = make_driver(headless=state.headless)
    try:
        state.results = run_search(driver, state.query, state.city, state.max_results)
    finally:
        driver.quit()
    return state

def node_persist(state: AgentState) -> AgentState:
    mem = CompanyMemory()
    mem.upsert_results(state.query, state.city, state.results or [])
    return state

def node_reflect(state: AgentState) -> AgentState:
    feedback = assess_results(state.results, min_count=3)
    state.refined = not feedback["ok"]
    return state

def router(state: AgentState):
    return "search" if state.refined else "end"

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
    return graph.compile(checkpointer=MemorySaver())
