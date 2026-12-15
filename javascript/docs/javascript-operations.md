# Crawlora Yelp JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `8`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| yelp | `yelp.business` | `yelp-business` | `GET /yelp/business/{id}` | `id` (path string required) | `ApiKeyAuth` | `YelpBusinessResponse` |  |
| yelp | `yelp.businessMenu` | `yelp-business-menu` | `GET /yelp/business/{id}/menu` | `id` (path string required) | `ApiKeyAuth` | `YelpBusinessMenuResponse` |  |
| yelp | `yelp.businessPhotos` | `yelp-business-photos` | `GET /yelp/business/{id}/photos` | `id` (path string required)<br>`limit` (query number)<br>`offset` (query number) | `ApiKeyAuth` | `YelpBusinessPhotosResponse` |  |
| yelp | `yelp.businessReviews` | `yelp-business-reviews` | `GET /yelp/business/{id}/reviews` | `id` (path string required)<br>`limit` (query number)<br>`offset` (query number) | `ApiKeyAuth` | `YelpBusinessReviewsResponse` |  |
| yelp | `yelp.businessReviewHighlights` | `yelp-business-review-highlights` | `GET /yelp/business/{id}/reviews/highlights` | `id` (path string required) | `ApiKeyAuth` | `YelpBusinessReviewHighlightsResponse` |  |
| yelp | `yelp.businessReviewsSearch` | `yelp-business-reviews-search` | `GET /yelp/business/{id}/reviews/search` | `id` (path string required)<br>`term` (query string required) | `ApiKeyAuth` | `YelpBusinessReviewsSearchResponse` |  |
| yelp | `yelp.geocode` | `yelp-geocode` | `GET /yelp/geocode` | `address` (query string required) | `ApiKeyAuth` | `YelpGeocodeResponse` |  |
| yelp | `yelp.search` | `yelp-search` | `GET /yelp/search` | `term` (query string required)<br>`location` (query string required)<br>`limit` (query number)<br>`offset` (query number) | `ApiKeyAuth` | `YelpSearchResponse` |  |
