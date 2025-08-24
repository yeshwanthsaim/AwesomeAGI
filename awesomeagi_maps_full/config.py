from dataclasses import dataclass

@dataclass
class SeleniumConfig:
    headless: bool = True
    window_width: int = 1400
    window_height: int = 900
    page_load_timeout: int = 25
    implicit_wait: int = 2

@dataclass
class SearchConfig:
    default_query: str = "software companies"
    max_results: int = 10
    google_directions: bool = True

@dataclass
class MemoryConfig:
    chroma_dir: str = "chroma_db"
    collection_name: str = "poi_companies"

@dataclass
class LLMConfig:
    use_llm_planner: bool = False
    model_name: str = "gpt-4o-mini"
    temperature: float = 0.2

selenium = SeleniumConfig()
search = SearchConfig()
memory = MemoryConfig()
llm = LLMConfig()
