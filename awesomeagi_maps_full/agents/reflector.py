from typing import List, Dict

def assess_results(results: List[Dict], min_count: int = 3) -> Dict:
    refinement = {"ok": True, "reason": "sufficient results", "suggested_query": None}
    if len(results) < min_count:
        refinement["ok"] = False
        refinement["reason"] = f"Only {len(results)} results; refine query."
        refinement["suggested_query"] = "software development companies"
    return refinement
