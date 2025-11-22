"""Small info tool that can use a cached dataset or a web search.
For demo, it's static; you can extend to call wikipedia or Google Search API.
"""
class InfoTool:
    def get_global_summary(self):
        return "OpenSky provides live ADS-B-derived aircraft positions; use Aviationstack for schedules."
