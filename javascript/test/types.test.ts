import { YelpClient } from "../src/index.js";

const client = new YelpClient({ apiKey: "test-key" });
void client.business({"id": "sample"});
void client.request("yelp-business", {"id": "sample"});
const streamResponse: Promise<Response> = client.request("yelp-business", {"id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("yelp-business", {"id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.business({"id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("yelp-business", {"id": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("yelp-business", {"id": "sample"}, { responseType: "text" });
void rawText;



// @ts-expect-error The selected operation requires its documented params.
void client.business();
