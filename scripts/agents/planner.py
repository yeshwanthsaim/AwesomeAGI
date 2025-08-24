"""Planner module: creates/adjusts a plan to achieve the goal.

Uses a simple rule-based plan by default. If LLM planning is enabled (config.llm.use_llm_planner),
it will use LangChain to generate/adjust a plan (lazy-imported to avoid extra deps unless used).
"""
from typing import List
from config import llm as llm_cfg

DEFAULT_PLAN = [
    "open_apple_maps",
    "run_search",
    "parse_results",
    "persist_results",
    "reflect_quality",
]

def rule_based_plan(query: str) -> List[str]:
    """Deterministic plan for predictable debugging."""
    return DEFAULT_PLAN.copy()

def llm_plan(query: str) -> List[str]:
    """Optional LLM-based plan using LangChain (OpenAI by default).
    Requires OPENAI_API_KEY. Fallbacks to rule-based if not configured.
    """
    try:
        if not llm_cfg.use_llm_planner:
            return rule_based_plan(query)

        # Lazy imports so the project runs without these unless enabled.
        from langchain.schema import BaseOutputParser
        from langchain.prompts import ChatPromptTemplate
        # newer LangChain often uses langchain_openai
        try:
            from langchain_openai import ChatOpenAI
        except Exception:
            from langchain.chat_models import ChatOpenAI  # fallback for older versions

        class LineListParser(BaseOutputParser):
            def parse(self, text: str) -> List[str]:
                lines = [l.strip("- ") for l in text.strip().splitlines() if l.strip()]
                return [l for l in lines if l]

        model = ChatOpenAI(model=llm_cfg.model_name, temperature=llm_cfg.temperature)
        prompt = ChatPromptTemplate.from_template(
            """You plan step-by-step actions to search Apple Maps for nearest software companies.
Return 5-8 bullet points (verbs like 'open_apple_maps', 'run_search', 'parse_results', 'persist_results', 'reflect_quality').
Query: {query}"""
        )
        chain = prompt | model | LineListParser()
        return chain.invoke({"query": query})
    except Exception:
        return rule_based_plan(query)
