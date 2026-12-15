# Crawlora Yelp API client for Ruby (`crawlora-yelp`)

This Ruby gem calls Crawlora's hosted Yelp API at `https://api.crawlora.net/api/v1`. It exposes 8 endpoints covering local business search, business details, reviews, menus, photos, and geocoding; it does not call or scrape Yelp directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-ruby-pricing)

## Install

```ruby
gem "crawlora-yelp"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/yelp"

client = Crawlora::Yelp::Client.new
result = client.request("yelp-search", JSON.parse("{\"term\": \"coffee\", \"location\": \"Seattle, WA\", \"limit\": 3}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 8 API operations.

```ruby
client = Crawlora::Yelp::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Yelp API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-yelp/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-yelp) for account setup, the API operation reference, and release history.
