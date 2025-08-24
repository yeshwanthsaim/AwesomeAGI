"""Global configuration for the AwesomeAGI Apple Maps Searcher.

Centralizes tunables so debugging/enhancement is easy.
"""
from dataclasses import dataclass

@dataclass
class SeleniumConfig:
    headless: bool = True
    window_width: int = 1400
    window_height: int = 900
    page_load_timeout: int = 25  # seconds
    implicit_wait: int = 2       # seconds

@dataclass
class SearchConfig:
    default_query: str = "software companies"
    max_results: int = 10
    google_directions: bool = True  # build Google Maps direction links by default

@dataclass
class MemoryConfig:
    chroma_dir: str = "chroma_db"
    collection_name: str = "poi_companies"

@dataclass
class LLMConfig:
    use_llm_planner: bool = False   # set True if OPENAI_API_KEY or local model available
    model_name: str = "gpt-4o-mini" # replace with preferred model if using OpenAI
    temperature: float = 0.2

selenium = SeleniumConfig()
search = SearchConfig()
memory = MemoryConfig()
llm = LLMConfig()
