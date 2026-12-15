import os

from crawlora_yelp import YelpClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with YelpClient(api_key=api_key) as client:
    search = client.search(term='coffee', location='Seattle, WA', limit=3)
    print('search', search)
    geocode = client.geocode(address='Seattle, WA')
    print('geocode', geocode)
