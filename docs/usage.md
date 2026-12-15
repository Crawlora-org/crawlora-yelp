# Yelp API endpoint reference and client usage

This reference lists all 8 public Yelp API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/yelp`, `crawlora-yelp`, and `crawlora-yelp` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Yelp locally; Crawlora is independent from and not endorsed by Yelp or its owners.

The package tracks the public API contract revision `sha256:246c8c5345ac118d756bc9370af4a74a6e4523e49a8b00095fea25f264e0826e` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `yelp`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `business` | `business` | `yelp.business` | `GET /yelp/business/{id}` | `id` (path, required) | Get Yelp business detail |
| `businessMenu` | `business_menu` | `yelp.business_menu` | `GET /yelp/business/{id}/menu` | `id` (path, required) | Get Yelp business menu |
| `businessPhotos` | `business_photos` | `yelp.business_photos` | `GET /yelp/business/{id}/photos` | `id` (path, required), `limit` (query, optional), `offset` (query, optional) | Get Yelp business photos |
| `businessReviewHighlights` | `business_review_highlights` | `yelp.business_review_highlights` | `GET /yelp/business/{id}/reviews/highlights` | `id` (path, required) | Get Yelp business review highlights |
| `businessReviews` | `business_reviews` | `yelp.business_reviews` | `GET /yelp/business/{id}/reviews` | `id` (path, required), `limit` (query, optional), `offset` (query, optional) | Get Yelp business reviews |
| `businessReviewsSearch` | `business_reviews_search` | `yelp.business_reviews_search` | `GET /yelp/business/{id}/reviews/search` | `id` (path, required), `term` (query, required) | Search Yelp business reviews by keyword |
| `geocode` | `geocode` | `yelp.geocode` | `GET /yelp/geocode` | `address` (query, required) | Geocode a free-form address |
| `search` | `search` | `yelp.search` | `GET /yelp/search` | `term` (query, required), `location` (query, required), `limit` (query, optional), `offset` (query, optional) | Search Yelp businesses |

## Client forms

- JavaScript: import `YelpClient` (also exported as `Client`) from `@crawlora-org/yelp`; use `new YelpClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `YelpClient` (also exported as `Client`) from `crawlora_yelp`; use `with YelpClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncYelpClient`, used with `async with` and `await`.
- Rust: add `crawlora-yelp` with Cargo; import `Client` and the generated operation parameter struct, then call `client.yelp.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-yelp/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
