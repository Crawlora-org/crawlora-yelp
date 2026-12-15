# Crawlora Yelp Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `8`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| yelp | `yelp.business` | `yelp-business` | `GET /yelp/business/{id}` | `id` (path String required) | `ApiKeyAuth` | `YelpBusinessResponse` |  |
| yelp | `yelp.business_menu` | `yelp-business-menu` | `GET /yelp/business/{id}/menu` | `id` (path String required) | `ApiKeyAuth` | `YelpBusinessMenuResponse` |  |
| yelp | `yelp.business_photos` | `yelp-business-photos` | `GET /yelp/business/{id}/photos` | `id` (path String required)<br>`limit` (query i64)<br>`offset` (query i64) | `ApiKeyAuth` | `YelpBusinessPhotosResponse` |  |
| yelp | `yelp.business_reviews` | `yelp-business-reviews` | `GET /yelp/business/{id}/reviews` | `id` (path String required)<br>`limit` (query i64)<br>`offset` (query i64) | `ApiKeyAuth` | `YelpBusinessReviewsResponse` |  |
| yelp | `yelp.business_review_highlights` | `yelp-business-review-highlights` | `GET /yelp/business/{id}/reviews/highlights` | `id` (path String required) | `ApiKeyAuth` | `YelpBusinessReviewHighlightsResponse` |  |
| yelp | `yelp.business_reviews_search` | `yelp-business-reviews-search` | `GET /yelp/business/{id}/reviews/search` | `id` (path String required)<br>`term` (query String required) | `ApiKeyAuth` | `YelpBusinessReviewsSearchResponse` |  |
| yelp | `yelp.geocode` | `yelp-geocode` | `GET /yelp/geocode` | `address` (query String required) | `ApiKeyAuth` | `YelpGeocodeResponse` |  |
| yelp | `yelp.search` | `yelp-search` | `GET /yelp/search` | `term` (query String required)<br>`location` (query String required)<br>`limit` (query i64)<br>`offset` (query i64) | `ApiKeyAuth` | `YelpSearchResponse` |  |
