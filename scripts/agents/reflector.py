"""Reflection module: evaluates results and proposes refinements.

This helps the agent 'learn' by adjusting queries or flags (e.g., refined=True)
based on observed outcomes.
"""
from typing import List, Dict

def assess_results(results: List[Dict], min_count: int = 3) -> Dict:
    """Assess quality of results and propose a refinement plan.
    
    Heuristics:
    - If results < min_count → suggest refining query (e.g., synonyms)
    - If many results have missing addresses → suggest slowing parse/adding waits
    """
    refinement = {"ok": True, "reason": "sufficient results", "suggested_query": None}
    if len(results) < min_count:
        refinement["ok"] = False
        refinement["reason"] = f"Only {len(results)} results; try refining query."
        refinement["suggested_query"] = "software development companies"
        return refinement

    # Check address completeness
    missing_addr = sum(1 for r in results if not r.get("address"))
    if missing_addr > len(results) // 2:
        refinement["ok"] = False
        refinement["reason"] = "Many results missing addresses; try longer waits or different selectors."
    return refinement
