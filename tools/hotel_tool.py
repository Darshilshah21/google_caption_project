# """HotelTool: searches hotels using a free hotel API or falls back to mock data.
# - Optionally configure HOTELAPI_URL env var or use HotelAPI free endpoint.
# """
import os, requests, logging
LOG = logging.getLogger("hotel_tool")

class HotelTool:
    def __init__(self):
        self.hotelapi_url = os.environ.get('HOTELAPI_URL', 'https://api.makcorps.com/free')

    def search_hotels(self, city, nights, budget):
        try:
            params = {'city': city, 'nights': nights or 1}
            r = requests.get(self.hotelapi_url, params=params, timeout=8)
            if r.status_code==200:
                data = r.json()
                hotels = []
                for h in data.get('hotels', data.get('results', []))[:5]:
                    hotels.append({
                        'name': h.get('name') or h.get('hotel_name','Sample Resort'),
                        'price_inr': h.get('price', 5000),
                        'rating': h.get('rating', 4.0),
                        'link': h.get('url','')
                    })
                if hotels:
                    return hotels
        except Exception as e:
            LOG.info("HotelAPI call failed: %s", e)
        # fallback mock
        return [
            {'name':'Sea View Resort', 'price_inr':15000, 'rating':4.6, 'link':''},
            {'name':'Beachside Hotel', 'price_inr':9000, 'rating':4.2, 'link':''},
            {'name':'Budget Inn', 'price_inr':4000, 'rating':3.8, 'link':''},
            {'name':'Heritage Villa', 'price_inr':12000, 'rating':4.5, 'link':''},
            {'name':'Luxury Sands', 'price_inr':30000, 'rating':4.9, 'link':''},
        ]
