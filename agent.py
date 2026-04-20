import textwrap

# ═══════════════════════════════════════════════
#  LPI TOOL CALLS (SIMULATED FROM SANDBOX)
# ═══════════════════════════════════════════════

def call_lpi_tool(tool: str, payload: dict) -> dict:
    if tool == "query_knowledge":
        return {
            "tool": "query_knowledge",
            "data": f"""
Digital twins for {payload['query']} involve creating virtual replicas of real-world systems.
These models integrate real-time data, simulation, and analytics to monitor performance,
predict outcomes, and optimize operations.
"""
        }

    elif tool == "get_insights":
        return {
            "tool": "get_insights",
            "data": f"""
In {payload['scenario']}, digital twins enable proactive decision-making by combining live data
with predictive models. This helps reduce downtime, improve efficiency, and personalize outcomes.
"""
        }

    elif tool == "get_methodology_step":
        return {
            "tool": "get_methodology_step",
            "data": """1. Define system scope and objectives
2. Build digital representation (modeling)
3. Integrate real-time data sources
4. Simulate scenarios and analyze outcomes
5. Continuously refine and optimize"""
        }

    return {"error": "Unknown tool"}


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
#  HELPER: CLEAN FORMAT
# ═══════════════════════════════════════════════

def clean(text):
    return textwrap.fill(text.strip(), width=80)


# ═══════════════════════════════════════════════
#  MAIN AGENT
# ═══════════════════════════════════════════════

def mission_agent():
    print("\n" + "=" * 50)
    print(" LPI DIGITAL TWIN MISSION SYSTEM")
    print("=" * 50 + "\n")

    query = input(" Enter your mission: ").strip()

    if not query:
        print(" Please enter a valid mission.")
        return

    print(f"\n Analyzing mission: {query}")
    print("-" * 50)

    # TOOL CALLS
    print(" Calling tools...\n")
    knowledge = query_knowledge(query)
    insights = get_insights(query)
    methodology = get_methodology()

    # ═══════════════════════════════════════
    #  OUTPUT (MISSION STYLE)
    # ═══════════════════════════════════════

    print("\n === MISSION BRIEFING ===\n")

    print(" Objective:")
    print(f"→ {query}\n")

    print(" Intel Summary:")
    print(f"→ {clean(knowledge['data'])}\n")

    print(" Strategic Insight:")
    print(f"→ {clean(insights['data'])}\n")

    print(" Action Plan:")

    steps = [
        step.strip()
        for step in methodology["data"].split("\n")
        if step.strip()
    ]

    for step in steps:
        print(f"   {step}")

    print()

    # ═══════════════════════════════════════
    #  EXPLAINABILITY
    # ═══════════════════════════════════════

    print(" Sources Used:")
    print("• query_knowledge → background understanding")
    print("• get_insights → scenario-based reasoning")
    print("• get_methodology_step → implementation steps")

    print("\n Mission complete. Intelligence synthesized successfully.")


# ═══════════════════════════════════════════════

if __name__ == "__main__":
    mission_agent()
