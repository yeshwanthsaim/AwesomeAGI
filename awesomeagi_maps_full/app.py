import argparse, json, csv
from logs import setup_logging
from graph.flow import build_graph
from graph.state import AgentState
from tools.google_maps import build_directions_url

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--query", default="software companies")
    parser.add_argument("--city", default=None)
    parser.add_argument("--max-results", type=int, default=10)
    parser.add_argument("--headless", action="store_true")
    parser.add_argument("--csv", default="results.csv")
    args = parser.parse_args()

    log = setup_logging()
    state = AgentState(query=args.query, city=args.city, max_results=args.max_results, headless=args.headless or True)
    workflow = build_graph()
    final = workflow.invoke(state.model_dump())
    results = final.get("results", [])
    for r in results:
        if r.get("name"):
            r["directions"] = build_directions_url(r["name"])
    if results:
        with open(args.csv, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=results[0].keys())
            w.writeheader(); w.writerows(results)
    print(json.dumps(results, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
