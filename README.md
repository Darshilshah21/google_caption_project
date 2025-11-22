# Capstone Agent Concierge
A production-ready sample project for the Kaggle Capstone (Agent Builder) that:
- Uses the Agent Development Kit (ADK) to build a small multi-agent system (parallel agents).
- Demonstrates tools: OpenSky Network (free live flight positions) and (optionally) Aviationstack (free tier).
- Exposes a Flask-based backend with an HTML+JS chat UI where a user can ask for flight suggestions.
- Shows Sessions & Memory, simple observability (basic logging), and instructions to deploy to Vertex AI Agent Engine.

**Important links & references used while building this project**
- ADK PyPI & docs: `pip install google-adk`. citeturn0search0turn0search17
- ADK docs and Agent Engine: Vertex AI Agent Engine overview and ADK tutorials. citeturn0search1turn0search5
- ADK samples & starter pack: Google agent starter pack and ADK examples. citeturn0search2turn0search6
- Free flight data: OpenSky Network (free, research-focused flight positions API). citeturn0search13turn0search20
- Optional richer flight API: Aviationstack (has a free tier). citeturn0search3turn0search16

## What this project contains
- A minimal ADK-based agent team that runs two parallel agents:
  1. **FlightAgent** — fetches live aircraft states (OpenSky) and filters candidates.
  2. **InfoAgent** — fetches city/airport info (simple web search / static cache).
- A Flask backend (`app.py`) exposing `/chat` for the frontend to send natural language queries.
- A simple Web UI (`templates/index.html`, `static/main.js`) that works as a chatbot.
- Tools folder with `opensky_tool.py` (communicates with OpenSky REST API).
- `requirements.txt` and deployment notes.

## Quick start (local, dev)
1. Clone or unzip this project.
2. Create a Python virtual env:
   ```bash
   python -m venv .venv
   source .venv/bin/activate   # Linux / macOS
   .venv\Scripts\activate.bat # Windows (cmd)
   pip install -r requirements.txt
   ```
3. Set environment variables (no API keys required for OpenSky public endpoints; optional Aviationstack key):
   ```bash
   export FLIGHT_API="opensky"       # or "aviationstack"
   export AVIATIONSTACK_KEY=""       # optional, only if you want to use aviationstack
   export GOOGLE_ADK_PROJECT_ID=""   # optional, for Vertex deploy
   ```
4. Run the app:
   ```bash
   python app.py
   ```
5. Open `http://127.0.0.1:5000` and try messages such as:
   - "Find flights from Mumbai to London on 2025-12-10"
   - "Show me active flights over India now"
   - "Recommend cheapest daytime flights from DEL to BOM next week"

## Files & architecture
See folder structure in this repository. The ADK-based agents are in `agents/` and tools in `tools/`.
For detailed architecture, examples and recommended deployment (Vertex Agent Engine), see `docs/DEPLOYMENT.md`.

## Notes about keys and deployment
- **Do not** commit API keys. Use environment variables.
- To use Vertex Agent Engine / deploy, follow ADK docs and enable Vertex + Agent Engine on your Google Cloud project. citeturn0search1turn0search5

## Scoring & Requirements coverage
This project demonstrates:
- Multi-agent system (parallel agents).
- Tools (OpenSky, optional Aviationstack).
- Sessions & Memory (simple session store).
- Observability (logging).
- Agent evaluation hooks (simple unit test skeleton).
- Deployment instructions for Vertex (docs references).


## System Architecture (Diagram + Description)
 ┌─────────────────────────┐
 |        User Input       |
 | (Natural Language Query)|
 └───────────────┬─────────┘
                 │
                 ▼
        ┌──────────────────────┐
        |  Query Parsing Agent |
        | (LLM - Gemini)       |
        | Extracts: destination|
        | budget, dates, prefs |
        └───────────┬──────────┘
                    │ Structured JSON
                    ▼
     ┌─────────────────────────────────────┐
     |         Orchestrator Agent          |
     | Coordinates sub-agents & caching    |
     └─────────────┬─────────────┬────────┘
                   │             │
                   │             │
                   ▼             ▼
         ┌────────────────┐   ┌─────────────────┐
         | Flight Search  |   | Hotel/Resort     |
         | Agent          |   | Recommendation   |
         | (API Tools)    |   | Agent (API Tools)|
         └────────┬───────┘   └──────────┬──────┘
                  │                      │
                  ▼                      ▼
         ┌─────────────────┐     ┌────────────────────┐
         | Ranking & Scoring|    | Tourist Spot Finder |
         | Agent            |    | Agent (Maps & LLM)  |
         └────────┬────────┘     └──────────┬─────────┘
                  │                         │
                  └────────────┬────────────┘
                               ▼
                   ┌────────────────────────┐
                   |  Final Response Agent   |
                   | Generates formatted     |
                   | end-to-end itinerary    |
                   └────────────────────────┘

## Full Project Write-up

Title-AI-Powered Personal Travel Planning Concierge Agent

Subtitle-Automating end-to-end personalized trip planning using a multi-agent LLM-powered workflow.

1. Problem Statement

Travel planning today is overwhelming, time-consuming, and requires visiting several websites, comparing prices, reading reviews, filtering options, calculating budgets, and creating itineraries manually. Most travelers struggle with:
Time spent researching multiple sites for flights, hotels & places
Uncertainty around cost planning & budget optimization
Difficulty comparing numerous options with filters
No single personalized platform that merges preferences with real-time options
Lack of dynamic itinerary structuring based on interests & constraints
This results in cognitive overload, suboptimal decisions, and poor travel experience.

2. Proposed Solution
I built TravelGenie AI, a Gemini-powered multi-agent travel concierge system that converts simple natural language travel queries into a complete trip plan including:
✔ Top 5 flight options
✔ Top 5 accommodation options
✔ Tourist attractions & itinerary
✔ Budget breakdown & optimization
✔ Context memory for personalization
Users simply type a message like:
"I need a 3N/4D couple trip from Ahmedabad to Goa between 4–7 Dec 2025, budget ₹1 lakh.”
and the system automatically provides a ranked, curated, cost-based, personalized trip plan."# google_caption_project" 
