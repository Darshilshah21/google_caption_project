"""Updated AgentTeam to route package queries to TravelAgent"""
import threading, time, logging
from tools.opensky_tool import OpenSkyTool
from tools.info_tool import InfoTool
from agents.travel_agent import TravelAgent

LOG = logging.getLogger("agent_team")

class AgentTeam:
    def __init__(self, session_store, config):
        self.session_store = session_store
        self.config = config
        self.opensky = OpenSkyTool()
        self.info = InfoTool()
        self.travel_agent = TravelAgent()

    def handle_user_message(self, session_id, message):
        # detect travel package intent
        if any(k in message.lower() for k in ['package','night','nights','budget','flight','hotel','stay']):
            parsed = self.travel_agent.parse_user_message(message)
            LOG.info("Parsed package request: %s", parsed)
            results = self.travel_agent.handle_package_request(session_id, parsed)
            return self._format_package_response(parsed, results)
        # existing handlers
        if 'flight' in message.lower() or 'flights' in message.lower():
            return self._handle_flight_request(session_id, message)
        elif 'active flights' in message.lower() or 'over' in message.lower():
            return self._handle_active_airspace(session_id, message)
        else:
            return "Sorry, I didn't understand. Try: 'Find flights from DEL to BOM on 2025-12-01' or 'I need a package from Ahmedabad to Goa 4 Dec to 7 Dec budget 1 lakh' "

    def _format_package_response(self, parsed, results):
        lines = []
        dest = parsed.get('dest') or 'destination'
        lines.append(f"Package for {parsed.get('origin','?')} -> {dest} on {parsed.get('depart_date')} for {parsed.get('nights')} nights. Budget: {parsed.get('budget')}")
        flights = results.get('flights',[])
        lines.append("\nTop flight options:")
        if flights:
            for f in flights[:5]:
                lines.append(f"- {f.get('airline')} | ₹{f.get('price_inr')} | {f.get('duration')} | from {f.get('from')} to {f.get('to')}")
        else:
            lines.append("No flight options found.")
        hotels = results.get('hotels',[])
        lines.append("\nTop hotel/resort options:")
        if hotels:
            for h in hotels[:5]:
                lines.append(f"- {h.get('name')} | ₹{h.get('price_inr')} per night | rating {h.get('rating')}")
        else:
            lines.append("No hotels found.")
        attractions = results.get('attractions',[])
        lines.append("\nTop tourist places to visit:")
        if attractions:
            for a in attractions[:7]:
                lines.append(f"- {a.get('name')} ({a.get('kinds')})")
        else:
            lines.append("No attractions found.")
        return "\n".join(lines)

    