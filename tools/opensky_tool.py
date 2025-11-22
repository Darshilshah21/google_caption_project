"""Simple wrapper for OpenSky REST API (states/all).
No API key required for public endpoints; rate limits apply.
Docs: https://openskynetwork.github.io/opensky-api/ 
"""
import requests, logging, os
LOG = logging.getLogger("opensky_tool")
OPENSKY_URL = "https://opensky-network.org/api/states/all"

class OpenSkyTool:
    def __init__(self):
        self.session = requests.Session()

    def get_states(self, bbox=None):
        """Fetch current states. bbox optional as (min_lat, max_lat, min_lon, max_lon)"""
        params = {}
        if bbox:
            params['bbox'] = ','.join(map(str,bbox))
        try:
            r = self.session.get(OPENSKY_URL, params=params, timeout=10)
            r.raise_for_status()
            data = r.json()
            states = data.get('states') or []
            # Each state is a list as per OpenSky schema; convert to dict minimal fields
            out = []
            for s in states:
                out.append({
                    'icao24': s[0],
                    'callsign': (s[1] or '').strip(),
                    'origin_country': s[2],
                    'longitude': s[5],
                    'latitude': s[6],
                    'baro_altitude': s[7]
                })
            return out
        except Exception as e:
            LOG.exception("OpenSky fetch failed: %s", e)
            return []

    def search_by_airports(self, origin, dest):
        # OpenSky doesn't expose route/schedule; we approximate by filtering states with callsign containing dest/origin IATA
        st = self.get_states()
        if not origin and not dest:
            return st[:10]
        origin = origin or ''
        dest = dest or ''
        filtered = []
        for s in st:
            cs = (s.get('callsign') or '').upper()
            if origin.upper() in cs or dest.upper() in cs:
                filtered.append(s)
        return filtered
