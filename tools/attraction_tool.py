# """AttractionTool: uses OpenTripMap to fetch POIs for a city.
# Requires OPENTRIPMAP_KEY env var for real queries; falls back to mock list when missing.
# Docs: https://opentripmap.io/
# """
import os, requests, logging
LOG = logging.getLogger("attraction_tool")
OTM_API = 'https://api.opentripmap.com/0.1/en/places/geoname'
OTM_API_KEY = os.environ.get('OPENTRIPMAP_KEY')

class AttractionTool:
    def __init__(self):
        self.key = OTM_API_KEY

    def get_attractions(self, city):
        if not city:
            return []
        if self.key:
            try:
                # get coordinates for city
                r = requests.get(OTM_API, params={'name':city,'apikey':self.key}, timeout=6)
                r.raise_for_status()
                geo = r.json()
                lon = geo.get('lon'); lat = geo.get('lat')
                if lat and lon:
                    poi_url = 'https://api.opentripmap.com/0.1/en/places/radius'
                    params = {'radius':50000,'lon':lon,'lat':lat,'limit':10,'apikey':self.key}
                    q = requests.get(poi_url, params=params, timeout=8)
                    q.raise_for_status()
                    js = q.json()
                    res = []
                    for f in js.get('features', [])[:10]:
                        props = f.get('properties',{})
                        res.append({'name': props.get('name'),'kinds': props.get('kinds')})
                    return res
            except Exception as e:
                LOG.info("OpenTripMap call failed: %s", e)
        # fallback mock attractions for Goa
        return [
            {'name':'Baga Beach','kinds':'beaches'},
            {'name':'Dudhsagar Waterfalls','kinds':'waterfalls,nature'},
            {'name':'Basilica of Bom Jesus','kinds':'architecture,church'},
            {'name':'Fort Aguada','kinds':'historic,fort'},
            {'name':'Anjuna Flea Market','kinds':'markets,shopping'},
        ]

