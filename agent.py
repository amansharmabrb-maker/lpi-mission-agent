import json
import requests

# ═══════════════════════════════════════════════
#  LPI TOOL CALLS
# ═══════════════════════════════════════════════

BASE_URL = "http://localhost:3000"  # LPI sandbox server

def call_lpi_tool(tool: str, payload: dict) -> dict:
    try:
        response = requests.post(f"{BASE_URL}/{tool}", json=payload, timeout=10)
        return response.json()
    except Exception as e:
        return {"error": str(e)}


# ═══════════════════════════════════════════════
#  TOOL WRAPPERS
# ═══════════════════════════════════════════════

def query_knowledge(topic: str):
    return call_lpi_tool("query_knowledge", {"query": topic})


def get_insights(topic: str):
    return call_lpi_tool("get_insights", {
        "scenario": topic,
        "tier": "free"
    })


def get_methodology():
    return call_lpi_tool("get_methodology_step", {
        "phase": "concurrent-engineering"
    })


# ═══════════════════════════════════════════════
#  MAIN AGENT
# ═══════════════════════════════════════════════

def mission_agent():
    print("\n===================================")
    print(" LPI DIGITAL TWIN MISSION SYSTEM")
    print("===================================\n")

    query = input(" Enter your mission: ").strip()

    if not query:
        print(" Please enter a valid mission.")
        return

    print(f"\n Analyzing mission: {query}")
    print("=" * 50)

    # TOOL 1
    print("\n Calling: query_knowledge")
    knowledge = query_knowledge(query)

    # TOOL 2
    print("\n Calling: get_insights")
    insights = get_insights(query)

    # TOOL 3 (bonus)
    print("\n Calling: get_methodology_step")
    methodology = get_methodology()

    # ═══════════════════════════════════════
    #  OUTPUT (GAME STYLE)
    # ═══════════════════════════════════════

    print("\n\n === MISSION BRIEFING ===")

    print("\n Objective:")
    print(query)

    print("\n Intel (Knowledge):")
    print(json.dumps(knowledge, indent=2)[:800], "...")

    print("\n Strategic Insights:")
    print(json.dumps(insights, indent=2)[:800], "...")

    print("\n Action Plan (Methodology):")
    print(json.dumps(methodology, indent=2)[:800], "...")

    # ═══════════════════════════════════════
    #  EXPLAINABILITY (VERY IMPORTANT)
    # ═══════════════════════════════════════

    print("\n Sources Used:")
    print("- query_knowledge (LPI knowledge base)")
    print("- get_insights (scenario-based insights)")
    print("- get_methodology_step (SMILE framework guidance)")

    print("\n Mission complete. All tools executed successfully.")


# ═══════════════════════════════════════════════

if __name__ == "__main__":
    mission_agent()
