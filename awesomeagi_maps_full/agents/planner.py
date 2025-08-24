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
    return DEFAULT_PLAN.copy()

def llm_plan(query: str) -> List[str]:
    try:
        if not llm_cfg.use_llm_planner:
            return rule_based_plan(query)
        from langchain.prompts import ChatPromptTemplate
        try:
            from langchain_openai import ChatOpenAI
        except Exception:
            from langchain.chat_models import ChatOpenAI
        class LineListParser:
            def parse(self, text: str) -> List[str]:
                return [l.strip("- ") for l in text.strip().splitlines() if l.strip()]
        model = ChatOpenAI(model=llm_cfg.model_name, temperature=llm_cfg.temperature)
        prompt = ChatPromptTemplate.from_template("Return 5 steps for query: {query}")
        return LineListParser().parse(model.invoke(prompt.format(query=query)).content)
    except Exception:
        return rule_based_plan(query)
