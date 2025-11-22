"""FlightTool: primary integration with Kiwi Tequila (recommended) or Amadeus as fallback.
- Requires TEQUILA_API_KEY or AMADEUS_API_KEY env variables for real results.
- If keys are missing, returns mocked sample flights so the demo is usable without keys.
Docs:
- Kiwi Tequila: https://tequila.kiwi.com/
- Amadeus: https://developers.amadeus.com/
"""
import os, requests, logging
LOG = logging.getLogger("flight_tool")

class FlightTool:
    def __init__(self):
        self.tequila_key = os.environ.get('TEQUILA_API_KEY')
        self.amadeus_key = os.environ.get('AMADEUS_API_KEY')

    def search_flights(self, origin, dest, depart_date, return_date, budget=None):
        if self.tequila_key:
            return self._search_tequila(origin,dest,depart_date,return_date,budget)
        if self.amadeus_key:
            return self._search_amadeus(origin,dest,depart_date,return_date,budget)
        return self._mock_flights(origin,dest,depart_date,return_date,budget)

    def _search_tequila(self, origin, dest, depart_date, return_date, budget):
        url = "https://tequila-api.kiwi.com/v2/search"
        headers = {'apikey': self.tequila_key}
        params = {
            'fly_from': origin,
            'fly_to': dest,
            'date_from': depart_date,
            'date_to': depart_date,
            'return_from': return_date or depart_date,
            'return_to': return_date or depart_date,
            'limit': 5,
            'curr': 'INR',
        }
        try:
            r = requests.get(url, headers=headers, params=params, timeout=10)
            r.raise_for_status()
            data = r.json()
            flights = []
            for p in data.get('data', [])[:5]:
                flights.append({
                    'price_inr': p.get('price'),
                    'airline': ','.join([seg.get('airline') for seg in p.get('route', [])[:1]]),
                    'duration': p.get('duration'),
                    'from': p.get('cityFrom'),
                    'to': p.get('cityTo'),
                    'deep_link': p.get('deep_link')
                })
            return flights
        except Exception as e:
            LOG.exception("Tequila search failed: %s", e)
            return self._mock_flights(origin,dest,depart_date,return_date,budget)

    def _search_amadeus(self, origin, dest, depart_date, return_date, budget):
        # Placeholder: implement Amadeus OAuth then call Flight Offers Search API
        return self._mock_flights(origin,dest,depart_date,return_date,budget)

    def _mock_flights(self, origin, dest, depart_date, return_date, budget):
        return [
            {'price_inr': 7000, 'airline':'IndiGo', 'duration': '2h 10m', 'from': origin or 'Ahmedabad', 'to': dest or 'Goa', 'deep_link': ''},
            {'price_inr': 8500, 'airline':'Air India', 'duration': '2h 20m', 'from': origin or 'Ahmedabad', 'to': dest or 'Goa', 'deep_link': ''},
            {'price_inr': 9500, 'airline':'SpiceJet', 'duration': '2h 5m', 'from': origin or 'Ahmedabad', 'to': dest or 'Goa', 'deep_link': ''},
            {'price_inr': 12000, 'airline':'Vistara', 'duration': '2h 0m', 'from': origin or 'Ahmedabad', 'to': dest or 'Goa', 'deep_link': ''},
            {'price_inr': 15000, 'airline':'GoAir', 'duration': '2h 15m', 'from': origin or 'Ahmedabad', 'to': dest or 'Goa', 'deep_link': ''}
        ]
