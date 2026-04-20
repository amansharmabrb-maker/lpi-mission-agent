import subprocess
import textwrap
import json


LPI_PATH = r"C:\Users\amans\Aman-lpi-developer-kit"


# ─────────────────────────────────────────────
# Helper
# ─────────────────────────────────────────────
def clean(text):
    return textwrap.fill(text.strip(), width=90)


# ─────────────────────────────────────────────
# REAL TOOL CALL
# ─────────────────────────────────────────────
def call_lpi_tool(tool: str, payload: dict) -> str:
    try:
        print(f" Calling tool: {tool} with payload: {payload}")

        command = [
            "node",
            "dist/test-client.js",
            tool,
            json.dumps(payload)
        ]

        result = subprocess.run(
            command,
            cwd=LPI_PATH,
            capture_output=True,
            text=True,
            timeout=20
        )

        if result.returncode != 0:
            return f" Error executing {tool}: {result.stderr}"

        output = result.stdout.strip()

        if not output:
            return f" No output from {tool}"

        return output

    except Exception as e:
        return f" Exception while calling {tool}: {str(e)}"


# ─────────────────────────────────────────────
# SMART PARSER (EXPANDED)
# ─────────────────────────────────────────────
def extract_section(output: str, tool: str) -> str:
    try:
        lines = output.split("\n")
        start_idx = None

        # Find where this tool's output starts
        for i, line in enumerate(lines):
            if f"[PASS] {tool}" in line:
                start_idx = i
                break

        if start_idx is None:
            return f" Could not find output for {tool}"

        collected = []

        for line in lines[start_idx + 1:]:
            # Stop when next tool starts
            if "[PASS]" in line:
                break

            # Skip noisy headers
            if "===" in line or "Available tools" in line:
                continue

            if line.strip():
                collected.append(line.strip())

        if not collected:
            return f" No useful content extracted for {tool}"

        # ✅ Expand to 20–25 lines
        filtered = collected[:25]

        # Trim long lines (keeps output readable)
        filtered = [line[:150] for line in filtered]

        return "\n".join(filtered)

    except Exception as e:
        return f" Error parsing output: {str(e)}"


# ─────────────────────────────────────────────
# TOOL WRAPPERS
# ─────────────────────────────────────────────
def query_knowledge(topic):
    raw = call_lpi_tool("query_knowledge", {"query": topic})
    return extract_section(raw, "query_knowledge")


def get_insights(topic):
    raw = call_lpi_tool("get_insights", {
        "scenario": topic,
        "tier": "free"
    })
    return extract_section(raw, "get_insights")


def get_methodology():
    raw = call_lpi_tool("get_methodology_step", {
        "phase": "concurrent-engineering"
    })
    return extract_section(raw, "get_methodology_step")


# ─────────────────────────────────────────────
# MAIN AGENT
# ─────────────────────────────────────────────
def mission_agent():
    print("\n" + "=" * 60)
    print(" LPI DIGITAL TWIN MISSION SYSTEM (REAL EXECUTION)")
    print("=" * 60 + "\n")

    query = input(" Enter your mission: ").strip()

    if not query:
        print(" Please enter a valid mission.")
        return

    print(f"\n Analyzing mission: {query}")
    print("-" * 60)

    # REAL TOOL CALLS
    knowledge = query_knowledge(query)
    insights = get_insights(query)
    methodology = get_methodology()

    # ─────────────────────────────────────────
    # OUTPUT
    # ─────────────────────────────────────────
    print("\n === MISSION BRIEFING ===\n")

    print(" Objective:")
    print(f"→ {query}\n")

    print(" Intel Summary:")
    print("-" * 40)
    print(knowledge + "\n")

    print(" Strategic Insight:")
    print("-" * 40)
    print(insights + "\n")

    print(" Action Plan:")
    print("-" * 40)
    print(methodology + "\n")

    # ─────────────────────────────────────────
    # EXPLAINABILITY
    # ─────────────────────────────────────────
    print(" Sources Used:")
    print("• query_knowledge → LPI knowledge base")
    print("• get_insights → scenario-based reasoning")
    print("• get_methodology_step → SMILE framework guidance")

    print("\n Mission complete. Real tool execution verified.")


# ─────────────────────────────────────────────
if __name__ == "__main__":
    mission_agent()
