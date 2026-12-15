from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelYelpMobileSearchResponseDoc = TypedDict('ModelYelpMobileSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYelpMobileSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYelpMobileSearchResponse = TypedDict('ModelYelpMobileSearchResponse', {
    'extras': NotRequired[dict[str, Any]],
    'limit': NotRequired[int],
    'location': NotRequired[str],
    'offset': NotRequired[int],
    'results': NotRequired[list[ModelYelpBusinessItem]],
    'term': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelYelpBusinessItem = TypedDict('ModelYelpBusinessItem', {
    'address': NotRequired[str],
    'address_details': NotRequired[ModelYelpAddressDetails],
    'alias': NotRequired[str],
    'categories': NotRequired[list[str]],
    'claimed': NotRequired[bool],
    'closed': NotRequired[bool],
    'coordinates': NotRequired[ModelYelpCoordinates],
    'encoded_id': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'image': NotRequired[str],
    'name': NotRequired[str],
    'neighborhoods': NotRequired[list[str]],
    'phone': NotRequired[str],
    'phone_number': NotRequired[str],
    'photos': NotRequired[list[str]],
    'price': NotRequired[str],
    'rating': NotRequired[float],
    'review_count': NotRequired[int],
    'url': NotRequired[str],
    'website': NotRequired[str],
}, total=False)

ModelYelpCoordinates = TypedDict('ModelYelpCoordinates', {
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
}, total=False)

ModelYelpAddressDetails = TypedDict('ModelYelpAddressDetails', {
    'address_line_1': NotRequired[str],
    'address_line_2': NotRequired[str],
    'address_line_3': NotRequired[str],
    'city': NotRequired[str],
    'country': NotRequired[str],
    'formatted_address': NotRequired[list[str]],
    'postal_code': NotRequired[str],
    'state': NotRequired[str],
}, total=False)

ModelYelpMobileGeocodeResponseDoc = TypedDict('ModelYelpMobileGeocodeResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYelpMobileGeocodeResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYelpMobileGeocodeResponse = TypedDict('ModelYelpMobileGeocodeResponse', {
    'address': NotRequired[str],
    'address_line_1': NotRequired[str],
    'city': NotRequired[str],
    'coordinates': NotRequired[ModelYelpCoordinates],
    'country': NotRequired[str],
    'county': NotRequired[str],
    'display_name': NotRequired[str],
    'postal_code': NotRequired[str],
    'state': NotRequired[str],
    'yelp_available': NotRequired[bool],
}, total=False)

ModelYelpMobileBusinessReviewsSearchResponseDoc = TypedDict('ModelYelpMobileBusinessReviewsSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYelpMobileBusinessReviewsSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYelpMobileBusinessReviewsSearchResponse = TypedDict('ModelYelpMobileBusinessReviewsSearchResponse', {
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'reviews': NotRequired[list[ModelYelpMobileReviewSearchItem]],
    'term': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelYelpMobileReviewSearchItem = TypedDict('ModelYelpMobileReviewSearchItem', {
    'author': NotRequired[str],
    'author_location': NotRequired[str],
    'author_review_count': NotRequired[int],
    'excerpt_html': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'language': NotRequired[str],
    'rating': NotRequired[float],
    'share_url': NotRequired[str],
    'time_modified': NotRequired[int],
}, total=False)

ModelYelpMobileBusinessReviewHighlightsResponseDoc = TypedDict('ModelYelpMobileBusinessReviewHighlightsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYelpMobileBusinessReviewHighlightsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYelpMobileBusinessReviewHighlightsResponse = TypedDict('ModelYelpMobileBusinessReviewHighlightsResponse', {
    'extras': NotRequired[dict[str, Any]],
    'highlights': NotRequired[list[ModelYelpMobileReviewHighlight]],
    'id': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelYelpMobileReviewHighlight = TypedDict('ModelYelpMobileReviewHighlight', {
    'extras': NotRequired[dict[str, Any]],
    'identifier': NotRequired[str],
    'photo_url': NotRequired[str],
    'review_count': NotRequired[int],
    'review_id': NotRequired[str],
    'sentence_html': NotRequired[str],
}, total=False)

ModelYelpMobileBusinessReviewsResponseDoc = TypedDict('ModelYelpMobileBusinessReviewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYelpMobileBusinessReviewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYelpMobileBusinessReviewsResponse = TypedDict('ModelYelpMobileBusinessReviewsResponse', {
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'reviews': NotRequired[list[ModelYelpMobileReviewItem]],
}, total=False)

ModelYelpMobileReviewItem = TypedDict('ModelYelpMobileReviewItem', {
    'author': NotRequired[str],
    'author_location': NotRequired[str],
    'author_review_count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'language': NotRequired[str],
    'rating': NotRequired[float],
    'share_url': NotRequired[str],
    'text': NotRequired[str],
    'time_modified': NotRequired[int],
}, total=False)

ModelYelpMobileBusinessPhotosResponseDoc = TypedDict('ModelYelpMobileBusinessPhotosResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYelpMobileBusinessPhotosResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYelpMobileBusinessPhotosResponse = TypedDict('ModelYelpMobileBusinessPhotosResponse', {
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'photos': NotRequired[list[ModelYelpMobilePhotoItem]],
    'total': NotRequired[int],
}, total=False)

ModelYelpMobilePhotoItem = TypedDict('ModelYelpMobilePhotoItem', {
    'caption': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'height': NotRequired[int],
    'id': NotRequired[str],
    'share_url': NotRequired[str],
    'time_created': NotRequired[int],
    'url': NotRequired[str],
    'width': NotRequired[int],
}, total=False)

ModelYelpMobileBusinessMenuResponseDoc = TypedDict('ModelYelpMobileBusinessMenuResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYelpMobileBusinessMenuResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYelpMobileBusinessMenuResponse = TypedDict('ModelYelpMobileBusinessMenuResponse', {
    'extras': NotRequired[dict[str, Any]],
    'id': NotRequired[str],
    'items': NotRequired[list[ModelYelpMobileMenuItem]],
}, total=False)

ModelYelpMobileMenuItem = TypedDict('ModelYelpMobileMenuItem', {
    'alias': NotRequired[str],
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'photo': NotRequired[str],
    'photo_count': NotRequired[int],
    'price': NotRequired[str],
    'review_count': NotRequired[int],
}, total=False)

ModelYelpMobileBusinessResponseDoc = TypedDict('ModelYelpMobileBusinessResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYelpMobileBusinessResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYelpMobileBusinessResponse = TypedDict('ModelYelpMobileBusinessResponse', {
    'address': NotRequired[str],
    'address_details': NotRequired[ModelYelpAddressDetails],
    'alias': NotRequired[str],
    'attributes': NotRequired[list[ModelYelpBusinessAttribute]],
    'categories': NotRequired[list[str]],
    'claimed': NotRequired[bool],
    'closed': NotRequired[bool],
    'coordinates': NotRequired[ModelYelpCoordinates],
    'description': NotRequired[str],
    'encoded_id': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'health_score': NotRequired[str],
    'hours': NotRequired[list[str]],
    'id': NotRequired[str],
    'image': NotRequired[str],
    'name': NotRequired[str],
    'neighborhoods': NotRequired[list[str]],
    'phone': NotRequired[str],
    'phone_number': NotRequired[str],
    'photo_count': NotRequired[int],
    'photos': NotRequired[list[str]],
    'price': NotRequired[str],
    'rating': NotRequired[float],
    'review_count': NotRequired[int],
    'url': NotRequired[str],
    'website': NotRequired[str],
    'year_established': NotRequired[int],
}, total=False)

ModelYelpBusinessAttribute = TypedDict('ModelYelpBusinessAttribute', {
    'alias': NotRequired[str],
    'title': NotRequired[str],
    'value': NotRequired[str],
    'values': NotRequired[list[str]],
}, total=False)

YelpBusinessResponse = ModelYelpMobileBusinessResponseDoc
YelpBusinessParams = TypedDict('YelpBusinessParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

YelpBusinessMenuResponse = ModelYelpMobileBusinessMenuResponseDoc
YelpBusinessMenuParams = TypedDict('YelpBusinessMenuParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

YelpBusinessPhotosResponse = ModelYelpMobileBusinessPhotosResponseDoc
YelpBusinessPhotosParams = TypedDict('YelpBusinessPhotosParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

YelpBusinessReviewsResponse = ModelYelpMobileBusinessReviewsResponseDoc
YelpBusinessReviewsParams = TypedDict('YelpBusinessReviewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

YelpBusinessReviewHighlightsResponse = ModelYelpMobileBusinessReviewHighlightsResponseDoc
YelpBusinessReviewHighlightsParams = TypedDict('YelpBusinessReviewHighlightsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
}, total=False)

YelpBusinessReviewsSearchResponse = ModelYelpMobileBusinessReviewsSearchResponseDoc
YelpBusinessReviewsSearchParams = TypedDict('YelpBusinessReviewsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[str],
    'term': Required[str],
}, total=False)

YelpGeocodeResponse = ModelYelpMobileGeocodeResponseDoc
YelpGeocodeParams = TypedDict('YelpGeocodeParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'address': Required[str],
}, total=False)

YelpSearchResponse = ModelYelpMobileSearchResponseDoc
YelpSearchParams = TypedDict('YelpSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'term': Required[str],
    'location': Required[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

class YelpGroup:
    @overload
    def business(self, **params: Unpack[YelpBusinessStreamParams]) -> BinaryIO: ...
    @overload
    def business(self, **params: Unpack[YelpBusinessTextResponseParams]) -> str: ...
    @overload
    def business(self, **params: Unpack[YelpBusinessDefaultParams]) -> YelpBusinessResponse: ...
    @overload
    def business_menu(self, **params: Unpack[YelpBusinessMenuStreamParams]) -> BinaryIO: ...
    @overload
    def business_menu(self, **params: Unpack[YelpBusinessMenuTextResponseParams]) -> str: ...
    @overload
    def business_menu(self, **params: Unpack[YelpBusinessMenuDefaultParams]) -> YelpBusinessMenuResponse: ...
    @overload
    def business_photos(self, **params: Unpack[YelpBusinessPhotosStreamParams]) -> BinaryIO: ...
    @overload
    def business_photos(self, **params: Unpack[YelpBusinessPhotosTextResponseParams]) -> str: ...
    @overload
    def business_photos(self, **params: Unpack[YelpBusinessPhotosDefaultParams]) -> YelpBusinessPhotosResponse: ...
    @overload
    def business_reviews(self, **params: Unpack[YelpBusinessReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def business_reviews(self, **params: Unpack[YelpBusinessReviewsTextResponseParams]) -> str: ...
    @overload
    def business_reviews(self, **params: Unpack[YelpBusinessReviewsDefaultParams]) -> YelpBusinessReviewsResponse: ...
    @overload
    def business_review_highlights(self, **params: Unpack[YelpBusinessReviewHighlightsStreamParams]) -> BinaryIO: ...
    @overload
    def business_review_highlights(self, **params: Unpack[YelpBusinessReviewHighlightsTextResponseParams]) -> str: ...
    @overload
    def business_review_highlights(self, **params: Unpack[YelpBusinessReviewHighlightsDefaultParams]) -> YelpBusinessReviewHighlightsResponse: ...
    @overload
    def business_reviews_search(self, **params: Unpack[YelpBusinessReviewsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def business_reviews_search(self, **params: Unpack[YelpBusinessReviewsSearchTextResponseParams]) -> str: ...
    @overload
    def business_reviews_search(self, **params: Unpack[YelpBusinessReviewsSearchDefaultParams]) -> YelpBusinessReviewsSearchResponse: ...
    @overload
    def geocode(self, **params: Unpack[YelpGeocodeStreamParams]) -> BinaryIO: ...
    @overload
    def geocode(self, **params: Unpack[YelpGeocodeTextResponseParams]) -> str: ...
    @overload
    def geocode(self, **params: Unpack[YelpGeocodeDefaultParams]) -> YelpGeocodeResponse: ...
    @overload
    def search(self, **params: Unpack[YelpSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[YelpSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[YelpSearchDefaultParams]) -> YelpSearchResponse: ...

OperationId = Literal[
    'yelp-business',
    'yelp-business-menu',
    'yelp-business-photos',
    'yelp-business-reviews',
    'yelp-business-review-highlights',
    'yelp-business-reviews-search',
    'yelp-geocode',
    'yelp-search',
]

class CrawloraClient:
    yelp: YelpGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yelp-business'],
        params: YelpBusinessParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YelpBusinessResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yelp-business-menu'],
        params: YelpBusinessMenuParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YelpBusinessMenuResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yelp-business-photos'],
        params: YelpBusinessPhotosParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YelpBusinessPhotosResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yelp-business-reviews'],
        params: YelpBusinessReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YelpBusinessReviewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yelp-business-review-highlights'],
        params: YelpBusinessReviewHighlightsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YelpBusinessReviewHighlightsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yelp-business-reviews-search'],
        params: YelpBusinessReviewsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YelpBusinessReviewsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yelp-geocode'],
        params: YelpGeocodeParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YelpGeocodeResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yelp-search'],
        params: YelpSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YelpSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['yelp-business'],
        params: YelpBusinessParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YelpBusinessResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yelp-business-menu'],
        params: YelpBusinessMenuParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YelpBusinessMenuResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yelp-business-photos'],
        params: YelpBusinessPhotosParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YelpBusinessPhotosResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yelp-business-reviews'],
        params: YelpBusinessReviewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YelpBusinessReviewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yelp-business-review-highlights'],
        params: YelpBusinessReviewHighlightsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YelpBusinessReviewHighlightsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yelp-business-reviews-search'],
        params: YelpBusinessReviewsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YelpBusinessReviewsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yelp-geocode'],
        params: YelpGeocodeParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YelpGeocodeResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yelp-search'],
        params: YelpSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YelpSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class YelpClient(CrawloraClient):
    def __enter__(self) -> YelpClient: ...
    @overload
    def business(self, **params: Unpack[YelpBusinessStreamParams]) -> BinaryIO: ...
    @overload
    def business(self, **params: Unpack[YelpBusinessTextResponseParams]) -> str: ...
    @overload
    def business(self, **params: Unpack[YelpBusinessDefaultParams]) -> YelpBusinessResponse: ...
    @overload
    def business_menu(self, **params: Unpack[YelpBusinessMenuStreamParams]) -> BinaryIO: ...
    @overload
    def business_menu(self, **params: Unpack[YelpBusinessMenuTextResponseParams]) -> str: ...
    @overload
    def business_menu(self, **params: Unpack[YelpBusinessMenuDefaultParams]) -> YelpBusinessMenuResponse: ...
    @overload
    def business_photos(self, **params: Unpack[YelpBusinessPhotosStreamParams]) -> BinaryIO: ...
    @overload
    def business_photos(self, **params: Unpack[YelpBusinessPhotosTextResponseParams]) -> str: ...
    @overload
    def business_photos(self, **params: Unpack[YelpBusinessPhotosDefaultParams]) -> YelpBusinessPhotosResponse: ...
    @overload
    def business_reviews(self, **params: Unpack[YelpBusinessReviewsStreamParams]) -> BinaryIO: ...
    @overload
    def business_reviews(self, **params: Unpack[YelpBusinessReviewsTextResponseParams]) -> str: ...
    @overload
    def business_reviews(self, **params: Unpack[YelpBusinessReviewsDefaultParams]) -> YelpBusinessReviewsResponse: ...
    @overload
    def business_review_highlights(self, **params: Unpack[YelpBusinessReviewHighlightsStreamParams]) -> BinaryIO: ...
    @overload
    def business_review_highlights(self, **params: Unpack[YelpBusinessReviewHighlightsTextResponseParams]) -> str: ...
    @overload
    def business_review_highlights(self, **params: Unpack[YelpBusinessReviewHighlightsDefaultParams]) -> YelpBusinessReviewHighlightsResponse: ...
    @overload
    def business_reviews_search(self, **params: Unpack[YelpBusinessReviewsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def business_reviews_search(self, **params: Unpack[YelpBusinessReviewsSearchTextResponseParams]) -> str: ...
    @overload
    def business_reviews_search(self, **params: Unpack[YelpBusinessReviewsSearchDefaultParams]) -> YelpBusinessReviewsSearchResponse: ...
    @overload
    def geocode(self, **params: Unpack[YelpGeocodeStreamParams]) -> BinaryIO: ...
    @overload
    def geocode(self, **params: Unpack[YelpGeocodeTextResponseParams]) -> str: ...
    @overload
    def geocode(self, **params: Unpack[YelpGeocodeDefaultParams]) -> YelpGeocodeResponse: ...
    @overload
    def search(self, **params: Unpack[YelpSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[YelpSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[YelpSearchDefaultParams]) -> YelpSearchResponse: ...

class AsyncYelpClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncYelpClient: ...
    yelp: _AsyncYelpGroup
    @overload
    async def business(self, **params: Unpack[YelpBusinessStreamParams]) -> BinaryIO: ...
    @overload
    async def business(self, **params: Unpack[YelpBusinessTextResponseParams]) -> str: ...
    @overload
    async def business(self, **params: Unpack[YelpBusinessDefaultParams]) -> YelpBusinessResponse: ...
    @overload
    async def business_menu(self, **params: Unpack[YelpBusinessMenuStreamParams]) -> BinaryIO: ...
    @overload
    async def business_menu(self, **params: Unpack[YelpBusinessMenuTextResponseParams]) -> str: ...
    @overload
    async def business_menu(self, **params: Unpack[YelpBusinessMenuDefaultParams]) -> YelpBusinessMenuResponse: ...
    @overload
    async def business_photos(self, **params: Unpack[YelpBusinessPhotosStreamParams]) -> BinaryIO: ...
    @overload
    async def business_photos(self, **params: Unpack[YelpBusinessPhotosTextResponseParams]) -> str: ...
    @overload
    async def business_photos(self, **params: Unpack[YelpBusinessPhotosDefaultParams]) -> YelpBusinessPhotosResponse: ...
    @overload
    async def business_reviews(self, **params: Unpack[YelpBusinessReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def business_reviews(self, **params: Unpack[YelpBusinessReviewsTextResponseParams]) -> str: ...
    @overload
    async def business_reviews(self, **params: Unpack[YelpBusinessReviewsDefaultParams]) -> YelpBusinessReviewsResponse: ...
    @overload
    async def business_review_highlights(self, **params: Unpack[YelpBusinessReviewHighlightsStreamParams]) -> BinaryIO: ...
    @overload
    async def business_review_highlights(self, **params: Unpack[YelpBusinessReviewHighlightsTextResponseParams]) -> str: ...
    @overload
    async def business_review_highlights(self, **params: Unpack[YelpBusinessReviewHighlightsDefaultParams]) -> YelpBusinessReviewHighlightsResponse: ...
    @overload
    async def business_reviews_search(self, **params: Unpack[YelpBusinessReviewsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def business_reviews_search(self, **params: Unpack[YelpBusinessReviewsSearchTextResponseParams]) -> str: ...
    @overload
    async def business_reviews_search(self, **params: Unpack[YelpBusinessReviewsSearchDefaultParams]) -> YelpBusinessReviewsSearchResponse: ...
    @overload
    async def geocode(self, **params: Unpack[YelpGeocodeStreamParams]) -> BinaryIO: ...
    @overload
    async def geocode(self, **params: Unpack[YelpGeocodeTextResponseParams]) -> str: ...
    @overload
    async def geocode(self, **params: Unpack[YelpGeocodeDefaultParams]) -> YelpGeocodeResponse: ...
    @overload
    async def search(self, **params: Unpack[YelpSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[YelpSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[YelpSearchDefaultParams]) -> YelpSearchResponse: ...

class _AsyncYelpGroup:
    @overload
    async def business(self, **params: Unpack[YelpBusinessStreamParams]) -> BinaryIO: ...
    @overload
    async def business(self, **params: Unpack[YelpBusinessTextResponseParams]) -> str: ...
    @overload
    async def business(self, **params: Unpack[YelpBusinessDefaultParams]) -> YelpBusinessResponse: ...
    @overload
    async def business_menu(self, **params: Unpack[YelpBusinessMenuStreamParams]) -> BinaryIO: ...
    @overload
    async def business_menu(self, **params: Unpack[YelpBusinessMenuTextResponseParams]) -> str: ...
    @overload
    async def business_menu(self, **params: Unpack[YelpBusinessMenuDefaultParams]) -> YelpBusinessMenuResponse: ...
    @overload
    async def business_photos(self, **params: Unpack[YelpBusinessPhotosStreamParams]) -> BinaryIO: ...
    @overload
    async def business_photos(self, **params: Unpack[YelpBusinessPhotosTextResponseParams]) -> str: ...
    @overload
    async def business_photos(self, **params: Unpack[YelpBusinessPhotosDefaultParams]) -> YelpBusinessPhotosResponse: ...
    @overload
    async def business_reviews(self, **params: Unpack[YelpBusinessReviewsStreamParams]) -> BinaryIO: ...
    @overload
    async def business_reviews(self, **params: Unpack[YelpBusinessReviewsTextResponseParams]) -> str: ...
    @overload
    async def business_reviews(self, **params: Unpack[YelpBusinessReviewsDefaultParams]) -> YelpBusinessReviewsResponse: ...
    @overload
    async def business_review_highlights(self, **params: Unpack[YelpBusinessReviewHighlightsStreamParams]) -> BinaryIO: ...
    @overload
    async def business_review_highlights(self, **params: Unpack[YelpBusinessReviewHighlightsTextResponseParams]) -> str: ...
    @overload
    async def business_review_highlights(self, **params: Unpack[YelpBusinessReviewHighlightsDefaultParams]) -> YelpBusinessReviewHighlightsResponse: ...
    @overload
    async def business_reviews_search(self, **params: Unpack[YelpBusinessReviewsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def business_reviews_search(self, **params: Unpack[YelpBusinessReviewsSearchTextResponseParams]) -> str: ...
    @overload
    async def business_reviews_search(self, **params: Unpack[YelpBusinessReviewsSearchDefaultParams]) -> YelpBusinessReviewsSearchResponse: ...
    @overload
    async def geocode(self, **params: Unpack[YelpGeocodeStreamParams]) -> BinaryIO: ...
    @overload
    async def geocode(self, **params: Unpack[YelpGeocodeTextResponseParams]) -> str: ...
    @overload
    async def geocode(self, **params: Unpack[YelpGeocodeDefaultParams]) -> YelpGeocodeResponse: ...
    @overload
    async def search(self, **params: Unpack[YelpSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[YelpSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[YelpSearchDefaultParams]) -> YelpSearchResponse: ...

YelpBusinessDefaultParams = TypedDict('YelpBusinessDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

YelpBusinessTextResponseParams = TypedDict('YelpBusinessTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

YelpBusinessStreamParams = TypedDict('YelpBusinessStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

YelpBusinessMenuDefaultParams = TypedDict('YelpBusinessMenuDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

YelpBusinessMenuTextResponseParams = TypedDict('YelpBusinessMenuTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

YelpBusinessMenuStreamParams = TypedDict('YelpBusinessMenuStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

YelpBusinessPhotosDefaultParams = TypedDict('YelpBusinessPhotosDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

YelpBusinessPhotosTextResponseParams = TypedDict('YelpBusinessPhotosTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

YelpBusinessPhotosStreamParams = TypedDict('YelpBusinessPhotosStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

YelpBusinessReviewsDefaultParams = TypedDict('YelpBusinessReviewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

YelpBusinessReviewsTextResponseParams = TypedDict('YelpBusinessReviewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

YelpBusinessReviewsStreamParams = TypedDict('YelpBusinessReviewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

YelpBusinessReviewHighlightsDefaultParams = TypedDict('YelpBusinessReviewHighlightsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
}, total=False)

YelpBusinessReviewHighlightsTextResponseParams = TypedDict('YelpBusinessReviewHighlightsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
}, total=False)

YelpBusinessReviewHighlightsStreamParams = TypedDict('YelpBusinessReviewHighlightsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
}, total=False)

YelpBusinessReviewsSearchDefaultParams = TypedDict('YelpBusinessReviewsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[str],
    'term': Required[str],
}, total=False)

YelpBusinessReviewsSearchTextResponseParams = TypedDict('YelpBusinessReviewsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[str],
    'term': Required[str],
}, total=False)

YelpBusinessReviewsSearchStreamParams = TypedDict('YelpBusinessReviewsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[str],
    'term': Required[str],
}, total=False)

YelpGeocodeDefaultParams = TypedDict('YelpGeocodeDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'address': Required[str],
}, total=False)

YelpGeocodeTextResponseParams = TypedDict('YelpGeocodeTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'address': Required[str],
}, total=False)

YelpGeocodeStreamParams = TypedDict('YelpGeocodeStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'address': Required[str],
}, total=False)

YelpSearchDefaultParams = TypedDict('YelpSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'term': Required[str],
    'location': Required[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

YelpSearchTextResponseParams = TypedDict('YelpSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'term': Required[str],
    'location': Required[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

YelpSearchStreamParams = TypedDict('YelpSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'term': Required[str],
    'location': Required[str],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)
