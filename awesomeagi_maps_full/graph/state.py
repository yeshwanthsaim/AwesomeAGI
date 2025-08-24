from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field

class AgentState(BaseModel):
    query: str = Field(...)
    city: Optional[str] = None
    lat: Optional[float] = None
    lon: Optional[float] = None
    max_results: int = 10
    headless: bool = True
    plan: List[str] = []
    results: List[Dict[str, Any]] = []
    refined: bool = False
    errors: List[str] = []
