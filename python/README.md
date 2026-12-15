# crawlora-yelp — Yelp API client for Python

Python client for Crawlora's hosted Yelp API. It exposes 8 API endpoints covering local business search, business details, reviews, menus, photos, and geocoding. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-python-homepage); the package does not run a browser or scrape
Yelp locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Yelp or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-python-pricing)

## Install

```sh
python -m pip install crawlora-yelp
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_yelp import YelpClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with YelpClient(api_key=api_key) as client:
    result_1 = client.search(term='coffee', location='Seattle, WA', limit=3)
    print(result_1)
    result_2 = client.geocode(address='Seattle, WA')
    print(result_2)
```

The package also exports `Client` as an alias for `YelpClient`. Operation
methods are available directly in snake_case and through the `yelp`
group. The async package client is `AsyncYelpClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-yelp/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-yelp/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_yelp import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(term='coffee', location='Seattle, WA', limit=3)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-yelp/blob/main/examples/python.py) for a complete usage example.

## Supported Yelp API endpoints

This package exposes every route below through direct snake_case methods and the `yelp` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-yelp/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/yelp/business/{id}` | `yelp-business` | Get Yelp business detail |
| `GET` | `/yelp/business/{id}/menu` | `yelp-business-menu` | Get Yelp business menu |
| `GET` | `/yelp/business/{id}/photos` | `yelp-business-photos` | Get Yelp business photos |
| `GET` | `/yelp/business/{id}/reviews` | `yelp-business-reviews` | Get Yelp business reviews |
| `GET` | `/yelp/business/{id}/reviews/highlights` | `yelp-business-review-highlights` | Get Yelp business review highlights |
| `GET` | `/yelp/business/{id}/reviews/search` | `yelp-business-reviews-search` | Search Yelp business reviews by keyword |
| `GET` | `/yelp/geocode` | `yelp-geocode` | Geocode a free-form address |
| `GET` | `/yelp/search` | `yelp-search` | Search Yelp businesses |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
