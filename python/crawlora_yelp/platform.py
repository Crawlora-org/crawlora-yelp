"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class YelpClient(CrawloraClient):
    """Synchronous Yelp API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-yelp-python/0.1.0')
        super().__init__(*args, **kwargs)

    def business(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yelp-business', params, response_type=response_type, timeout=timeout, headers=headers)

    def business_menu(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yelp-business-menu', params, response_type=response_type, timeout=timeout, headers=headers)

    def business_photos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yelp-business-photos', params, response_type=response_type, timeout=timeout, headers=headers)

    def business_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yelp-business-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    def business_review_highlights(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yelp-business-review-highlights', params, response_type=response_type, timeout=timeout, headers=headers)

    def business_reviews_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yelp-business-reviews-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def geocode(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yelp-geocode', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yelp-search', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncYelpClient(AsyncCrawloraClient):
    """Asynchronous Yelp API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-yelp-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def business(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yelp-business', params, response_type=response_type, timeout=timeout, headers=headers)

    async def business_menu(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yelp-business-menu', params, response_type=response_type, timeout=timeout, headers=headers)

    async def business_photos(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yelp-business-photos', params, response_type=response_type, timeout=timeout, headers=headers)

    async def business_reviews(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yelp-business-reviews', params, response_type=response_type, timeout=timeout, headers=headers)

    async def business_review_highlights(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yelp-business-review-highlights', params, response_type=response_type, timeout=timeout, headers=headers)

    async def business_reviews_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yelp-business-reviews-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def geocode(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yelp-geocode', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yelp-search', params, response_type=response_type, timeout=timeout, headers=headers)
