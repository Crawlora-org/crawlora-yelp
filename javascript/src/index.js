import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class YelpClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-yelp-js/0.1.0" });
    this["business"] = (...args) => this.request("yelp-business", ...args);
    this["businessMenu"] = (...args) => this.request("yelp-business-menu", ...args);
    this["businessPhotos"] = (...args) => this.request("yelp-business-photos", ...args);
    this["businessReviews"] = (...args) => this.request("yelp-business-reviews", ...args);
    this["businessReviewHighlights"] = (...args) => this.request("yelp-business-review-highlights", ...args);
    this["businessReviewsSearch"] = (...args) => this.request("yelp-business-reviews-search", ...args);
    this["geocode"] = (...args) => this.request("yelp-geocode", ...args);
    this["search"] = (...args) => this.request("yelp-search", ...args);
  }
}

export { YelpClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default YelpClient;
