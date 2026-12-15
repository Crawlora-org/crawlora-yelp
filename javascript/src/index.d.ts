import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class YelpClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  business(params: OperationParamsMap["yelp-business"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  businessMenu(params: OperationParamsMap["yelp-business-menu"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  businessPhotos(params: OperationParamsMap["yelp-business-photos"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  businessReviews(params: OperationParamsMap["yelp-business-reviews"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  businessReviewHighlights(params: OperationParamsMap["yelp-business-review-highlights"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  businessReviewsSearch(params: OperationParamsMap["yelp-business-reviews-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  geocode(params: OperationParamsMap["yelp-geocode"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["yelp-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  business(params: OperationParamsMap["yelp-business"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  businessMenu(params: OperationParamsMap["yelp-business-menu"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  businessPhotos(params: OperationParamsMap["yelp-business-photos"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  businessReviews(params: OperationParamsMap["yelp-business-reviews"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  businessReviewHighlights(params: OperationParamsMap["yelp-business-review-highlights"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  businessReviewsSearch(params: OperationParamsMap["yelp-business-reviews-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  geocode(params: OperationParamsMap["yelp-geocode"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["yelp-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  business(...args: OperationRequestArgs<"yelp-business">): Promise<OperationResponseMap["yelp-business"]>;
  businessMenu(...args: OperationRequestArgs<"yelp-business-menu">): Promise<OperationResponseMap["yelp-business-menu"]>;
  businessPhotos(...args: OperationRequestArgs<"yelp-business-photos">): Promise<OperationResponseMap["yelp-business-photos"]>;
  businessReviews(...args: OperationRequestArgs<"yelp-business-reviews">): Promise<OperationResponseMap["yelp-business-reviews"]>;
  businessReviewHighlights(...args: OperationRequestArgs<"yelp-business-review-highlights">): Promise<OperationResponseMap["yelp-business-review-highlights"]>;
  businessReviewsSearch(...args: OperationRequestArgs<"yelp-business-reviews-search">): Promise<OperationResponseMap["yelp-business-reviews-search"]>;
  geocode(...args: OperationRequestArgs<"yelp-geocode">): Promise<OperationResponseMap["yelp-geocode"]>;
  search(...args: OperationRequestArgs<"yelp-search">): Promise<OperationResponseMap["yelp-search"]>;
}
export { YelpClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default YelpClient;
