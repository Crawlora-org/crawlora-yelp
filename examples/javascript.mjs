import { YelpClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new YelpClient({ apiKey });

  const search = await client.search({ term: "coffee", location: "Seattle, WA", limit: 3 });
  console.log("search", search);
  const geocode = await client.geocode({ address: "Seattle, WA" });
  console.log("geocode", geocode);
