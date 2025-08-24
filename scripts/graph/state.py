from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field

class AgentState(BaseModel):
    """Shared state passed between LangGraph nodes."""
    query: str = Field(..., description="Search query, e.g., 'software companies'")
    city: Optional[str] = Field(None, description="City or locality name")
    lat: Optional[float] = Field(None, description="Latitude override for search")
    lon: Optional[float] = Field(None, description="Longitude override for search")
    max_results: int = 10
    headless: bool = True

    plan: List[str] = Field(default_factory=list, description="Planned steps")
    results: List[Dict[str, Any]] = Field(default_factory=list, description="Parsed POIs")
    refined: bool = False
    errors: List[str] = Field(default_factory=list)
