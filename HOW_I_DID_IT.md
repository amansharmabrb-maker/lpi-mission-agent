# How I Built the LPI Mission Control Agent

## What It Does

Takes a user scenario and generates a structured "mission briefing" by querying multiple LPI tools and combining their outputs into actionable insights.

---

## LPI Tools Used

### Tool 1: query_knowledge

- Purpose: Retrieve relevant background knowledge for the user query  
- Returns: Structured knowledge summaries from the LPI knowledge base  
- Why chosen: Provides foundational understanding of the domain  

---

### Tool 2: get_insights

- Purpose: Generate scenario-specific insights and recommendations  
- Returns: Context-aware insights for the given scenario  
- Why chosen: Adds practical, real-world guidance  

---

### Tool 3: get_methodology_step

- Purpose: Provide implementation steps based on SMILE methodology  
- Returns: Phase-wise structured guidance  
- Why chosen: Converts insights into actionable steps  

---

## Architecture

User Input  
→ query_knowledge  
→ get_insights  
→ get_methodology_step  
→ Combine Results  
→ Mission Briefing Output  

---

## Explainability

The agent explicitly shows:

- Which LPI tools were used  
- What each tool contributed (knowledge, insights, methodology)  
- Clear source citation in the final output  

This ensures transparency and traceability of results.

---

## Error Handling

- Each API call is handled with basic request checks  
- Prevents crashes due to missing or invalid responses  
- Ensures stable execution even if a tool fails  

---

## What I Would Do Differently

- Add LLM-based summarization for cleaner outputs  
- Build a simple UI for better interaction  
- Add user choice flow (e.g., explore insights vs steps)  
- Cache responses for faster repeated queries  

---

## Stack

- Python  
- requests library  
- LPI Sandbox (local tools)  
- CLI-based interface  

---
