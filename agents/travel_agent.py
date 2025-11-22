"""TravelAgent: parses package requests and runs three parallel tasks:
- flight search (Kiwi Tequila recommended; Amadeus alternative)
- hotel search (free HotelAPI or Amadeus hotels)
- attractions (OpenTripMap)
If API keys are missing, the agent falls back to synthetic example data so the demo is usable locally.
"""
import os, threading, logging
from tools.flight_tool import FlightTool
from tools.hotel_tool import HotelTool
from tools.attraction_tool import AttractionTool

LOG = logging.getLogger("travel_agent")

class TravelAgent:
    def __init__(self):
        self.flight_tool = FlightTool()
        self.hotel_tool = HotelTool()
        self.attraction_tool = AttractionTool()

    def handle_package_request(self, session_id, parsed):
        # parsed: dict with origin, dest, depart_date, return_date, nights, budget
        results = {}
        def run_flights():
            LOG.info("Flight search started")
            results['flights'] = self.flight_tool.search_flights(
                parsed.get('origin'), parsed.get('dest'),
                parsed.get('depart_date'), parsed.get('return_date'),
                budget=parsed.get('budget')
            )
        def run_hotels():
            LOG.info("Hotel search started")
            results['hotels'] = self.hotel_tool.search_hotels(
                parsed.get('dest'), parsed.get('nights'), parsed.get('budget')
            )
        def run_attractions():
            LOG.info("Attraction search started")
            results['attractions'] = self.attraction_tool.get_attractions(parsed.get('dest'))
        threads = [
            threading.Thread(target=run_flights),
            threading.Thread(target=run_hotels),
            threading.Thread(target=run_attractions)
        ]
        for t in threads: t.start()
        for t in threads: t.join(timeout=15)
        return results

    def parse_user_message(self, message):
        # Very simple rule-based parser to extract common fields from user message.
        # For production, replace with an LLM or proper NLP parser.
        import re
        parsed = {'origin':None,'dest':None,'depart_date':None,'return_date':None,'nights':None,'budget':None}
        # find dates like 2025-12-04 or '4 dec' formats (very naive)
        date_match = re.findall(r"(\d{4}-\d{2}-\d{2})", message)
        if date_match:
            parsed['depart_date'] = date_match[0]
            if len(date_match)>1:
                parsed['return_date'] = date_match[1]
        else:
            # look for '4 dec' style -> convert to ISO rough guess (assume 2025 if year missing)
            d2 = re.findall(r"(\d{1,2}\s+(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)\b)", message, flags=re.I)
            if d2:
                months = {'jan':'01','feb':'02','mar':'03','apr':'04','may':'05','jun':'06','jul':'07','aug':'08','sep':'09','oct':'10','nov':'11','dec':'12'}
                def toiso(s):
                    parts = s.split()
                    day = parts[0]
                    m = parts[1].lower()[:3]
                    return f"2025-{months.get(m,'01')}-{int(day):02d}"
                parsed['depart_date'] = toiso(d2[0])
                if len(d2)>1:
                    parsed['return_date'] = toiso(d2[1])
        # nights like '3 night' or '3 nights'
        n = re.search(r"(\d+)\s+night", message)
        if n:
            parsed['nights'] = int(n.group(1))
        # budget rupees like '1 lakh' or '100000' or '1,00,000'
        b = re.search(r"(\d{1,3}(?:[\,\d]{0,6})|\d+)\s*(?:rupees|rs|rs\.|inr)", message, flags=re.I)
        if b:
            raw = b.group(1).replace(',','')
            try:
                parsed['budget'] = int(raw)
            except:
                parsed['budget'] = None
        else:
            # '1 lakh' -> 100000
            lakh = re.search(r"(\d+)\s*lakh", message, flags=re.I)
            if lakh:
                parsed['budget'] = int(lakh.group(1))*100000
        # origin/dest like 'from Ahmedabad to Goa'
        m = re.search(r"from\s+([A-Za-z\s]+?)\s+to\s+([A-Za-z\s]+?)\b", message, flags=re.I)
        if m:
            parsed['origin'] = m.group(1).strip()
            parsed['dest'] = m.group(2).strip()
        elif ' to ' in message.lower():
            parts = message.lower().split(' to ')
            parsed['dest'] = parts[-1].split()[0].strip().title()
        # compute return_date from nights if needed
        if parsed.get('nights') and parsed.get('depart_date') and not parsed.get('return_date'):
            from datetime import datetime, timedelta
            try:
                d = datetime.fromisoformat(parsed['depart_date'])
                return_d = d + timedelta(days=parsed['nights'])
                parsed['return_date'] = return_d.date().isoformat()
            except:
                pass
        return parsed
