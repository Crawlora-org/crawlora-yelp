# Crawlora Yelp API client for PHP (`crawlora/yelp`)

This PHP package calls Crawlora's hosted Yelp API at `https://api.crawlora.net/api/v1`. It exposes 8 endpoints covering local business search, business details, reviews, menus, photos, and geocoding. It does not call or scrape Yelp directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-php-pricing)

## Install

```sh
composer require crawlora/yelp
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Yelp\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("yelp-search", ['term' => 'coffee', 'location' => 'Seattle, WA', 'limit' => 3]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 8 API operations.

## Supported Yelp API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-yelp/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-yelp). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-yelp/blob/main/docs/usage.md).
