# Crawlora Yelp API client for Java

The official Java client for Crawlora's hosted Yelp API. It exposes 8 endpoints covering local business search, business details, reviews, menus, photos, and geocoding. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-yelp</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-java-console) to get an API key.

```java
import net.crawlora.yelp.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.search(Map.ofEntries(Map.entry("term", "coffee"), Map.entry("location", "Seattle, WA"), Map.entry("limit", 3)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Yelp API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-yelp/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-yelp)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-java-api-docs)
