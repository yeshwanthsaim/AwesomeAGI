"""CLI entrypoint for the AwesomeAGI Apple Maps Searcher."""
import argparse, json, csv
from logs import setup_logging
from graph.flow import build_graph
from graph.state import AgentState
from tools.google_maps import build_directions_url

def main():
    parser = argparse.ArgumentParser(description="AwesomeAGI Apple Maps Searcher")
    parser.add_argument("--query", default="software companies", help="Search query (default: software companies)")
    parser.add_argument("--city", default=None, help="City or locality (e.g., 'San Francisco')")
    parser.add_argument("--lat", type=float, default=None, help="Latitude override (optional)")
    parser.add_argument("--lon", type=float, default=None, help="Longitude override (optional)")
    parser.add_argument("--max-results", type=int, default=10, help="Max results to collect")
    parser.add_argument("--headless", action="store_true", help="Run Chrome in headless mode")
    parser.add_argument("--csv", default="results.csv", help="Where to dump results CSV")
    args = parser.parse_args()

    log = setup_logging()
    state = AgentState(
        query=args.query,
        city=args.city,
        lat=args.lat, lon=args.lon,
        max_results=args.max_results,
        headless=args.headless or True,
    )
    workflow = build_graph()
    final = workflow.invoke(state.dict())

    results = final.get("results", [])
    log.info(f"Collected {len(results)} results.")

    # Add Google Maps direction links for convenience
    for r in results:
        if r.get("address"):
            r["directions"] = build_directions_url(r["address"])

    # Dump CSV
    if results:
        fieldnames = sorted({k for r in results for k in r.keys()})
        with open(args.csv, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=fieldnames)
            w.writeheader()
            w.writerows(results)
        log.info(f"Saved CSV -> {args.csv}")

    print(json.dumps(results, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
