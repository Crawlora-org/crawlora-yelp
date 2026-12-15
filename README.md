# Yelp clients for Crawlora

Official Crawlora client packages for the hosted Yelp API. Access 8 API endpoints covering local business search, business details, reviews, menus, photos, and geocoding from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Yelp locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Yelp or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/yelp`](javascript/README.md)
- Python: [`crawlora-yelp`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-yelp`](go.mod)
- Ruby: [`crawlora-yelp`](ruby/README.md)
- Java: [`net.crawlora:crawlora-yelp:0.1.0`](java/README.md)
- PHP: [`crawlora/yelp`](php/README.md)
- Rust: [`crawlora-yelp`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 8 selected public Yelp API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
