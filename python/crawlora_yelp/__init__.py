"""Typed Yelp client for the Crawlora hosted API."""

from .platform import YelpClient, AsyncYelpClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = YelpClient
AsyncClient = AsyncYelpClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Yelp'
PLATFORM = 'yelp'
CONTRACT_REVISION = 'sha256:246c8c5345ac118d756bc9370af4a74a6e4523e49a8b00095fea25f264e0826e'

__all__ = [
    "YelpClient", "AsyncYelpClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
