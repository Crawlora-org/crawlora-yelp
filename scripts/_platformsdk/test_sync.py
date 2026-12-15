"""Portable tests for the bounded platform-contract synchronization core."""

from __future__ import annotations

import copy
import hashlib
import json
import re
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import URLError
from urllib.parse import parse_qs, urlsplit
from xml.etree import ElementTree as ET

from . import sync
from .generate import regenerate
from .spec import PLATFORMS as SUPPORTED_PLATFORMS, config_for, dumps, select


ALL_PLATFORMS = tuple(SUPPORTED_PLATFORMS)
_PACKAGE_ROOT = Path(__file__).resolve().parents[2]
_PACKAGE_CONFIG = _PACKAGE_ROOT / "platform.json"
if _PACKAGE_CONFIG.is_file():
    _PACKAGE_PLATFORM = json.loads(_PACKAGE_CONFIG.read_text(encoding="utf-8")).get("platform")
    if _PACKAGE_PLATFORM not in SUPPORTED_PLATFORMS:
        raise ValueError(f"unsupported package platform in {_PACKAGE_CONFIG}: {_PACKAGE_PLATFORM!r}")
    # Vendored sync tests run in a single-platform package repository. The
    # canonical generator suite has no root platform.json and tests every
    # platform from PLATFORMS.
    PLATFORMS = (_PACKAGE_PLATFORM,)
else:
    PLATFORMS = ALL_PLATFORMS


def _operation(platform: str, suffix: str, *, description: str = "A fixture operation") -> dict:
    tag = {
        "tiktok-mobile": "TikTok",
        "fussballde": "Fussball.de",
        "lolesports": "LoL Esports",
        "speedrun": "Speedrun.com",
    }.get(platform, platform.title())
    return {
        "operationId": f"{platform}-{suffix}",
        "summary": description,
        "tags": [tag],
        "parameters": [{"name": "q", "in": "query", "type": "string", "required": True}],
        "responses": {"200": {"description": "OK", "schema": {"$ref": "#/definitions/Envelope"}}},
    }


# Preserve the argument names and path/query positions used by the scaffold examples.
_EXAMPLE_PARAMETERS = {
    "stockx-search": [("category", "query", "string", True), ("query", "query", "string", False), ("limit", "query", "integer", False)],
    "stockx-categories": [],
    "yelp-search": [("term", "query", "string", True), ("location", "query", "string", True), ("limit", "query", "integer", False)],
    "yelp-geocode": [("address", "query", "string", True)],
    "courtyard-recently-listed": [("limit", "query", "integer", False)],
    "courtyard-market-search": [("body", "body", "body", True)],
    "cbssports-news": [],
    "cbssports-sections": [],
    "fiverr-search": [("q", "query", "string", True)],
    "fiverr-seller": [("username", "path", "string", True)],
    "apple-maps-search": [("query", "query", "string", True), ("latitude", "query", "number", True), ("longitude", "query", "number", True), ("limit", "query", "integer", False)],
    "apple-maps-reverse-geocode": [("latitude", "query", "number", True), ("longitude", "query", "number", True)],
    "googlepatents-search": [("q", "query", "string", True), ("num", "query", "integer", False)],
    "googlepatents-detail": [("number", "query", "string", True)],
    "espn-scoreboard": [("sport", "query", "string", True), ("league", "query", "string", True)],
    "espn-standings": [("sport", "query", "string", True), ("league", "query", "string", True)],
    "reverb-search": [("query", "query", "string", False), ("limit", "query", "integer", False)],
    "reverb-categories": [],
    "twitch-search": [("query", "query", "string", True), ("limit", "query", "integer", False)],
    "twitch-channel": [("login", "query", "string", True)],
    "letterboxd-search": [("q", "query", "string", True), ("limit", "query", "integer", False)],
    "letterboxd-film": [("slug", "path", "string", True)],
    "skyscanner-places-autosuggest": [("query", "query", "string", True)],
    "skyscanner-markets": [],
    "depop-search": [("query", "query", "string", True)],
    "depop-categories": [],
    "grailed-search": [("q", "query", "string", False), ("limit", "query", "integer", False)],
    "grailed-categories": [],
    "poshmark-search": [("query", "query", "string", True)],
    "poshmark-categories": [],
    "walmart-search": [("q", "query", "string", True)],
    "walmart-product": [("item_id", "path", "string", True)],
    "web-capabilities": [],
    "web-search": [("request", "body", "body", True)],
    "datasets-list": [],
    "datasets-airbnb-hosts-search": [("location", "query", "string", False), ("page_size", "query", "integer", False)],
    "threads-search": [("q", "query", "string", True)],
    "threads-profile": [("username", "path", "string", True)],
    "chromewebstore-search": [("term", "query", "string", True), ("num", "query", "integer", False)],
    "chromewebstore-reviews": [("id", "query", "string", True)],
    "target-search": [("q", "query", "string", True)],
    "target-stores": [("place", "query", "string", True), ("limit", "query", "integer", False)],
    "pinterest-search": [("query", "query", "string", True)],
    "pinterest-categories": [],
    "comc-search": [("query", "query", "string", False)],
    "comc-categories": [],
    "goldin-search": [("keyword", "query", "string", False)],
    "goldin-auctions": [],
    "chewy-search": [("q", "query", "string", True)],
    "chewy-brands": [("limit", "query", "integer", False)],
    "mapgenie-homepage": [],
    "mapgenie-game": [("game_slug", "path", "string", True)],
    "xbox-search": [("query", "query", "string", True)],
    "xbox-collection": [("id", "query", "string", True)],
    "metacritic-browse": [("type", "query", "string", True), ("per_page", "query", "integer", False)],
    "metacritic-game": [("slug", "path", "string", True)],
    "boxofficemojo-year-worldwide": [("year", "query", "integer", True)],
    "boxofficemojo-title": [("id", "query", "string", False)],
    "pricecharting-search": [("q", "query", "string", True)],
    "pricecharting-product": [("console", "query", "string", False), ("slug", "query", "string", False)],
}


def _raw_spec(platform: str, *, extra: bool = False) -> dict:
    operation_ids = {
        "sofascore": [("search", "search")],
        "flashscore": [("search", "search"), ("sports", "sports"), ("scores", "scores")],
        "fotmob": [("leagues", "leagues"), ("search", "search")],
        "youtube": [("search", "search"), ("video", "video"), ("transcript", "transcript")],
        "bbb": [("search", "search"), ("business", "business"), ("scamtracker-search", "scamtracker/search")],
        "reddit": [("search", "search"), ("subreddit-posts", "subreddit/posts")],
        "tiktok": [("search", "search"), ("trending", "trending")],
        "tiktok-mobile": [("feed", "feed"), ("search-sug", "search/sug")],
        "xiaohongshu": [("explore", "explore"), ("search-suggest", "search-suggest")],
        "rednote": [("explore", "explore"), ("search-suggest", "search-suggest")],
        "kick": [("categories", "categories"), ("livestreams", "livestreams")],
        "wattpad": [("search", "search"), ("categories", "categories")],
        "reelshort": [("home", "home"), ("search", "search")],
        "dramabox": [("home", "home"), ("categories", "categories"), ("search", "search")],
        "wallapop": [("filters", "filters"), ("categories", "categories")],
        "jumia": [("countries", "countries"), ("search", "search")],
        "cardmarket": [("games", "games"), ("catalog", "catalog")],
        "fanduel": [("casino-categories", "casino/categories"), ("racing-tracks", "racing/tracks")],
        "fussballde": [("club-search", "club-search"), ("federation", "federation")],
        "opendota": [("heroes", "heroes"), ("pro-matches", "pro-matches")],
        "cricbuzz": [("matches", "matches"), ("schedule", "schedule")],
        "gosugamers": [("games", "games"), ("matches", "matches")],
        "lolesports": [("leagues", "leagues"), ("schedule", "schedule")],
        "vlr": [("matches", "matches"), ("events", "events")],
        "bo3": [("economy-baseline", "economy-baseline"), ("match-history", "match-history")],
        "modrinth": [("statistics", "statistics"), ("search", "search")],
        "openligadb": [("leagues", "leagues"), ("sports", "sports"), ("result-types", "result-types")],
        "speedrun": [("games", "games")],
        "fortnite": [("genres", "genres"), ("islands", "islands")],
        "lichess": [("enums", "enums"), ("puzzle-daily", "puzzle/daily")],
        "liquipedia": [("wikis", "wikis"), ("search", "search")],
        "chesscom": [("puzzle", "puzzle"), ("puzzle-random", "puzzle/random")],
        "nba": [("games", "games"), ("standings", "standings")],
        "faceit": [("games", "games"), ("leaderboard", "leaderboard")],
        "mlb": [("discovery", "discovery"), ("game", "game")],
        "yahoo-sports": [("dropdown-catalog", "dropdown-catalog"), ("game", "game")],
        "yahoo-finance": [("calendars", "calendars"), ("industries", "industries")],
        "draftkings": [("casino-directory", "casino/directory"), ("casino-slots-guide", "casino/slots-guide")],
        "rottentomatoes": [("browse-filters", "browse/filters"), ("browse-movies", "browse/movies")],
        "x": [("trending", "trending"), ("post", "post/{id}")],
        "instagram": [("profile", "profile/{username}"), ("post", "post/{id}/{post_id}")],
        "linkedin": [("company", "company/{id}"), ("product-categories", "product/categories")],
        "luma": [("categories", "categories"), ("places", "places")],
        "booksy": [("categories", "categories"), ("businesses", "businesses")],
        "fever": [("top-cities", "top-cities"), ("cities", "cities")],
        "boardgamegeek": [("taxonomy", "taxonomy"), ("game", "game/1")],
        "klook": [("categories", "categories"), ("search", "search")],
        "hltv": [("matches", "matches"), ("search", "search")],
        "livescore": [("sports", "sports"), ("live-scores", "live-scores")],
        "netshort": [("home", "home"), ("search", "search")],
        "amazon": [("search", "search"), ("product", "product")],
        "imdb": [("search", "search"), ("charts", "charts")],
        "google": [("news", "news"), ("suggest", "suggest")],
        "bing": [("search", "search"), ("news", "news")],
        "brave": [("search", "search"), ("suggest", "suggest")],
        "duckduckgo": [("search", "search"), ("news", "news")],
        "ebay": [("seller", "seller"), ("live-streams", "live/streams")],
        "googleplay": [("search", "search"), ("app", "app")],
        "appstore": [("search", "search"), ("app", "app")],
        "airbnb": [("search", "search"), ("room", "room")],
        "spotify": [("search", "search"), ("track", "track")],
        "alt": [("search", "search"), ("sold-listings", "sold-listings")],
        "snkrdunk": [("search", "search"), ("sales-history", "product/sales-history")],
        "tcgplayer": [("search", "search"), ("price-history", "price-history")],
        "futgg": [("fc27-players", "fc27/players"), ("fc27-prices", "fc27/prices")],
        "fanaticscollect": [("auctions", "auctions"), ("sold-items", "sold-items")],
        "pinedrama": [("browse", "browse"), ("scenes", "scenes")],
        "playstation": [("search", "search"), ("deals", "deals")],
        "limitless": [("tournaments", "tournaments"), ("cards", "cards")],
        "vk": [("music-artist", "music/artist"), ("music-playlist", "music/playlist")],
        "tradingview": [("search", "search"), ("ideas", "ideas")],
        "steam": [("search", "search"), ("guides", "guides")],
        "crunchyroll": [("search", "search"), ("categories", "categories")],
        "mastodon": [("instance", "instance"), ("trends-tags", "trends/tags")],
        "gab": [("explore", "explore"), ("marketplace-categories", "marketplace/categories")],
        "defillama": [("chains", "chains"), ("chain-history", "chains/{chain}/history")],
        "flightaware": [("airlines", "airlines"), ("airport", "airport")],
        "christies": [("artists", "artists"), ("search", "search")],
        "coinmarketcap": [("categories", "cryptocurrency/categories"), ("altcoin-season", "altcoin-season")],
        "flightradar24": [("aircraft-families", "aircraft/families"), ("airline", "airline")],
        "dexscreener": [("chains", "chains"), ("search", "search")],
        "truthsocial": [("account-lookup", "account/lookup"), ("instance", "instance")],
        "eventbrite": [("locations", "locations"), ("things-to-do", "things-to-do")],
        "jobs": [("company-search", "company-search"), ("ashby-board", "ashby/board")],
        "threads": [("search", "search"), ("profile", "profile/{username}")],
        "chromewebstore": [("search", "search"), ("reviews", "reviews")],
        "target": [("search", "search"), ("stores", "stores")],
        "pinterest": [("search", "search"), ("categories", "categories")],
        "comc": [("search", "search"), ("categories", "categories")],
        "goldin": [("search", "search"), ("auctions", "auctions")],
        "chewy": [("search", "search"), ("brands", "brands")],
        "mapgenie": [("homepage", "homepage"), ("game", "games/{game_slug}")],
        "xbox": [("search", "search"), ("collection", "collection")],
        "metacritic": [("browse", "browse"), ("game", "game/{slug}")],
        "boxofficemojo": [("year-worldwide", "year/worldwide"), ("title", "title")],
        "pricecharting": [("search", "search"), ("product", "product")],
        "stockx": [("search", "search"), ("categories", "categories")],
        "yelp": [("search", "search"), ("geocode", "geocode")],
        "courtyard": [("recently-listed", "marketplace/recently-listed"), ("market-search", "marketplace/search")],
        "cbssports": [("news", "news"), ("sections", "sections")],
        "fiverr": [("search", "search"), ("seller", "seller/{username}")],
        "apple-maps": [("search", "search"), ("reverse-geocode", "reverse-geocode")],
        "googlepatents": [("search", "search"), ("detail", "detail")],
        "espn": [("scoreboard", "scoreboard"), ("standings", "standings")],
        "reverb": [("search", "search"), ("categories", "categories")],
        "twitch": [("search", "search"), ("channel", "channel")],
        "letterboxd": [("search", "search"), ("film", "film/{slug}")],
        "skyscanner": [("places-autosuggest", "places/autosuggest"), ("markets", "markets")],
        "depop": [("search", "search"), ("categories", "categories")],
        "grailed": [("search", "search"), ("categories", "categories")],
        "poshmark": [("search", "search"), ("categories", "categories")],
        "walmart": [("search", "search"), ("product", "product/{item_id}")],
        "web": [("capabilities", "capabilities"), ("search", "search")],
        "datasets": [("list", ""), ("airbnb-hosts-search", "airbnb-hosts/search")],
    }[platform]
    paths = {}
    path_prefix = "/tiktok/mobile/" if platform == "tiktok-mobile" else f"/{platform}/"
    for suffix, path_suffix in operation_ids:
        operation = _operation(platform, suffix)
        example_parameters = _EXAMPLE_PARAMETERS.get(operation["operationId"])
        if example_parameters == []:
            operation.pop("parameters")
        elif example_parameters is not None:
            operation["parameters"] = [
                {"name": name, "in": location, "type": kind, "required": required}
                for name, location, kind, required in example_parameters
            ]
        if platform in {
            "tiktok-mobile", "xiaohongshu", "rednote", "kick", "wattpad", "reelshort",
            "dramabox", "wallapop", "jumia", "cardmarket", "fanduel", "fussballde",
            "opendota", "cricbuzz", "gosugamers", "lolesports", "vlr", "bo3",
            "modrinth", "openligadb", "speedrun",
            "fortnite", "lichess", "liquipedia", "chesscom", "nba", "faceit",
            "mlb", "yahoo-sports", "yahoo-finance", "draftkings", "rottentomatoes",
            "x", "instagram", "linkedin", "luma", "booksy", "fever", "boardgamegeek", "klook",
        }:
            operation["parameters"] = [
                {"name": "q", "in": "query", "type": "string", "required": False},
            ]
            if platform == "fussballde" and suffix == "club-search":
                operation["parameters"].append({
                    "name": "text", "in": "query", "type": "string", "required": False,
                })
            if platform == "speedrun":
                operation["parameters"] = [
                    {"name": "name", "in": "query", "type": "string", "required": False},
                    {"name": "max", "in": "query", "type": "integer", "required": False},
                ]
            if platform == "openligadb":
                if suffix == "leagues":
                    operation["parameters"] = [
                        {"name": "season", "in": "query", "type": "integer", "required": False}
                    ]
                else:
                    operation.pop("parameters", None)
            if (platform, suffix) == ("x", "post"):
                operation["parameters"] = [
                    {"name": "id", "in": "path", "type": "string", "required": True},
                    {"name": "username", "in": "query", "type": "string", "required": False},
                ]
            if (platform, suffix) == ("instagram", "profile"):
                operation["parameters"] = [
                    {"name": "username", "in": "path", "type": "string", "required": True},
                ]
            if (platform, suffix) == ("instagram", "post"):
                operation["parameters"] = [
                    {"name": "id", "in": "path", "type": "string", "required": True},
                    {"name": "post_id", "in": "path", "type": "string", "required": True},
                ]
            if (platform, suffix) == ("linkedin", "company"):
                operation["parameters"] = [
                    {"name": "id", "in": "path", "type": "string", "required": True},
                ]
        if (platform, suffix) == ("ebay", "seller"):
            operation["parameters"][0]["name"] = "seller"
        if (platform, suffix) in {("google", "news"), ("ebay", "seller")}:
            # These packages have no "<platform>-search" operation; their first
            # operation carries the raw header parameter instead.
            operation["parameters"].append({"name": "X-API-Key", "in": "header", "type": "string"})
        if suffix == "search":
            query_name = {
                "tiktok": "keyword", "amazon": "k", "imdb": "query",
                "googleplay": "term", "appstore": "term", "airbnb": "location",
            }.get(platform)
            if query_name:
                operation["parameters"][0]["name"] = query_name
            operation.setdefault("parameters", []).append({"name": "X-API-Key", "in": "header", "type": "string"})
        verb = "get"
        for parameter in operation.get("parameters", []):
            if parameter["in"] == "body":
                verb = "post"
                parameter.pop("type")
                parameter["schema"] = {"type": "object"}
        path = f"{path_prefix}{path_suffix}" if path_suffix else path_prefix.rstrip("/")
        paths[path] = {verb: operation}
    search = next(iter(next(iter(paths.values())).values()))
    if not any(
        param.get("in") == "header" and param.get("name", "").lower() == "x-api-key"
        for methods in paths.values()
        for operation in methods.values()
        for param in operation.get("parameters", [])
    ):
        search.setdefault("parameters", []).append({"name": "X-API-Key", "in": "header", "type": "string"})
    if extra:
        extra_op = _operation(platform, "new-feed", description="A useful new feed")
        extra_op["parameters"] = [
            {"name": "id", "in": "path", "type": "string", "required": True},
            {"name": "X-API-Key", "in": "header", "type": "string"},
        ]
        extra_path = "/tiktok/mobile/feeds/{id}" if platform == "tiktok-mobile" else f"/{platform}/feeds/{{id}}"
        paths[extra_path] = {"get": extra_op}
    return {
        "swagger": "2.0",
        "info": {"title": "Crawlora API", "version": "2026.10", "description": "fixture"},
        "host": "api.crawlora.net",
        "basePath": "/api/v1",
        "schemes": ["https"],
        "paths": paths,
        "definitions": {
            "Envelope": {"type": "object", "properties": {"data": {"$ref": "#/definitions/Item"}}},
            "Item": {"type": "object", "properties": {"name": {"type": "string"}}},
            "Unused": {"type": "string"},
        },
    }


def _write_json(path: Path, value: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(dumps(value), encoding="utf-8")


def _make_root(root: Path, platform: str, raw: dict | None = None) -> dict:
    raw = raw or _raw_spec(platform)
    selected = sync.normalize_public_spec(raw, platform)
    config = config_for(platform, version="1.2.3", revision=sync._contract_hash(selected))
    config["source_contract_sha256"] = hashlib.sha256(dumps(raw).encode()).hexdigest()
    (root / "openapi").mkdir(parents=True)
    _write_json(root / "platform.json", config)
    _write_json(root / "openapi/public.json", selected)
    regenerate(root)
    return config


def _snapshot(root: Path) -> dict[str, bytes]:
    return {str(path.relative_to(root)): path.read_bytes() for path in root.rglob("*") if path.is_file()}


class ContractSyncTests(unittest.TestCase):
    def test_source_bound_accepts_current_production_size(self):
        payload = b"{}" + b" " * (37_119_927 - 2)
        with tempfile.TemporaryDirectory() as temp:
            spec = Path(temp) / "swagger.json"
            spec.write_bytes(payload)
            raw, parsed = sync.read_source(spec_path=spec)
            self.assertEqual(len(raw), len(payload))
            self.assertEqual(parsed, {})
            with patch.object(sync, "MAX_SOURCE_BYTES", 32 * 1024 * 1024):
                with self.assertRaisesRegex(ValueError, "source exceeds"):
                    sync.read_source(spec_path=spec)
    def test_generated_readme_crawlora_links_have_surface_specific_utms(self) -> None:
        readmes = {
            "README.md": ("github", "repository"),
            "javascript/README.md": ("npm", "javascript"),
            "python/README.md": ("pypi", "python"),
            "ruby/README.md": ("rubygems", "ruby"),
            "java/README.md": ("maven-central", "java"),
            "php/README.md": ("packagist", "php"),
            "rust/README.md": ("crates.io", "rust"),
        }
        destinations = {
            "": "homepage",
            "/": "homepage",
            "/signup": "signup",
            "/app": "console",
            "/app/api-keys": "api-keys",
            "/docs": "api-docs",
            "/pricing": "pricing",
            "/playground": "playground",
            "/playground/bing-search": "playground",
        }
        for platform in PLATFORMS:
            with self.subTest(platform=platform), tempfile.TemporaryDirectory(prefix="platform-utm-") as temp:
                root = Path(temp)
                _make_root(root, platform)
                for relative, (source, surface) in readmes.items():
                    readme = root / relative
                    self.assertTrue(readme.is_file(), f"missing {relative}")
                    links = re.findall(r"\]\((https://crawlora\.net[^)\s]*)\)", readme.read_text(encoding="utf-8"))
                    self.assertTrue(
                        {"/signup", "/app/api-keys", "/pricing",
                         "/playground/bing-search" if platform == "bing" else "/playground"}
                        <= {urlsplit(link).path for link in links},
                        f"missing onboarding links in {relative}",
                    )
                    for link in links:
                        parsed = urlsplit(link)
                        query = parse_qs(parsed.query, strict_parsing=True)
                        self.assertEqual(query.get("utm_source"), [source], link)
                        self.assertEqual(query.get("utm_medium"), ["referral"], link)
                        self.assertEqual(query.get("utm_campaign"), ["platform-clients"], link)
                        destination = destinations.get(parsed.path, parsed.path.strip("/").replace("/", "-"))
                        self.assertEqual(query.get("utm_content"), [f"{platform}-{surface}-{destination}"], link)

    def test_registry_package_metadata_has_tracked_homepage_and_docs_links(self) -> None:
        def assert_utm(url: str, *, source: str, platform: str, surface: str, destination: str, path: str = "/") -> None:
            parsed = urlsplit(url)
            self.assertEqual((parsed.scheme, parsed.netloc, parsed.path), ("https", "crawlora.net", path), url)
            query = parse_qs(parsed.query, strict_parsing=True)
            self.assertEqual(
                set(query), {"utm_source", "utm_medium", "utm_campaign", "utm_content"},
                f"unexpected or duplicate UTM keys in {url}",
            )
            self.assertEqual(query["utm_source"], [source], url)
            self.assertEqual(query["utm_medium"], ["referral"], url)
            self.assertEqual(query["utm_campaign"], ["platform-clients"], url)
            self.assertEqual(query["utm_content"], [f"{platform}-{surface}-{destination}"], url)

        for platform in PLATFORMS:
            with self.subTest(platform=platform), tempfile.TemporaryDirectory(prefix="platform-utm-metadata-") as temp:
                root = Path(temp)
                _make_root(root, platform)

                npm = json.loads((root / "javascript/package.json").read_text(encoding="utf-8"))
                assert_utm(npm["homepage"], source="npm", platform=platform, surface="javascript", destination="homepage")
                self.assertIn(f"https://github.com/Crawlora-org/crawlora-{platform}", npm["repository"]["url"])

                pyproject = (root / "python/pyproject.toml").read_text(encoding="utf-8")
                python_urls = {
                    key: value
                    for key, value in re.findall(r'(?m)^(Homepage|Documentation|Repository) = "([^"]+)"$', pyproject)
                }
                assert_utm(python_urls["Homepage"], source="pypi", platform=platform, surface="python", destination="homepage")
                assert_utm(python_urls["Documentation"], source="pypi", platform=platform, surface="python", destination="api-docs", path="/docs")
                self.assertEqual(python_urls["Repository"], f"https://github.com/Crawlora-org/crawlora-{platform}")

                gemspec = next((root / "ruby").glob("*.gemspec")).read_text(encoding="utf-8")
                ruby_homepage = re.search(r'(?m)^\s*spec\.homepage = "([^"]+)"$', gemspec)
                ruby_docs = re.search(r'"documentation_uri"\s*=>\s*"([^"]+)"', gemspec)
                ruby_source = re.search(r'"source_code_uri"\s*=>\s*"([^"]+)"', gemspec)
                self.assertIsNotNone(ruby_homepage)
                self.assertIsNotNone(ruby_docs)
                self.assertIsNotNone(ruby_source)
                assert_utm(ruby_homepage.group(1), source="rubygems", platform=platform, surface="ruby", destination="homepage")
                self.assertEqual(
                    ruby_docs.group(1),
                    f"https://github.com/Crawlora-org/crawlora-{platform}/blob/main/ruby/README.md",
                )
                self.assertEqual(ruby_source.group(1), f"https://github.com/Crawlora-org/crawlora-{platform}")

                pom = ET.parse(root / "java/pom.xml").getroot()
                namespace = "{http://maven.apache.org/POM/4.0.0}"
                config = json.loads((root / "platform.json").read_text(encoding="utf-8"))
                expected_description = config.get("java_description") or (
                    f"Java client for Crawlora's hosted {config['display_name']} API, with direct methods for supported operations. "
                    "Requires a Crawlora API key."
                )
                self.assertEqual(pom.findtext(f"{namespace}description"), expected_description)
                assert_utm(pom.findtext(f"{namespace}url"), source="maven-central", platform=platform, surface="java", destination="homepage", path="/platforms/bing" if platform == "bing" else "/")
                assert_utm(pom.findtext(f"{namespace}developers/{namespace}developer/{namespace}organizationUrl"), source="maven-central", platform=platform, surface="java", destination="organization-homepage")
                self.assertEqual(
                    pom.findtext(f"{namespace}scm/{namespace}url"),
                    f"https://github.com/Crawlora-org/crawlora-{platform}/blob/main/java/README.md",
                )

                for relative in ("composer.json", "php/composer.json"):
                    composer = json.loads((root / relative).read_text(encoding="utf-8"))
                    assert_utm(composer["homepage"], source="packagist", platform=platform, surface="php", destination="homepage")
                    self.assertEqual(
                        composer["support"]["docs"],
                        f"https://github.com/Crawlora-org/crawlora-{platform}/blob/main/php/README.md",
                    )
                    self.assertEqual(composer["support"]["source"], f"https://github.com/Crawlora-org/crawlora-{platform}")

                cargo = (root / "rust/Cargo.toml").read_text(encoding="utf-8")
                cargo_values = {
                    key: value
                    for key, value in re.findall(r'(?m)^(homepage|documentation|repository) = "([^"]+)"$', cargo)
                }
                assert_utm(cargo_values["homepage"], source="crates.io", platform=platform, surface="rust", destination="homepage")
                assert_utm(cargo_values["documentation"], source="crates.io", platform=platform, surface="rust", destination="api-docs", path="/docs")
                self.assertEqual(cargo_values["repository"], f"https://github.com/Crawlora-org/crawlora-{platform}")

    def test_raw_header_normalization_matches_selected_public_contract(self) -> None:
        for platform in PLATFORMS:
            with self.subTest(platform=platform):
                source = _raw_spec(platform)
                normalized = sync.normalize_public_spec(source, platform)
                prepared = copy.deepcopy(source)
                prepared["securityDefinitions"] = copy.deepcopy(sync._AUTH_DEFINITIONS)
                search = next(
                    operation for methods in prepared["paths"].values() for operation in methods.values()
                    if any(p.get("in") == "header" for p in operation.get("parameters", []))
                )
                filtered = [p for p in search["parameters"] if p.get("in") != "header"]
                if filtered:
                    search["parameters"] = filtered
                else:
                    search.pop("parameters", None)
                search["security"] = [{"ApiKeyAuth": []}]
                expected = select(prepared, platform)
                self.assertEqual(normalized, expected)
                self.assertEqual(set(normalized["definitions"]), {"Envelope", "Item"})

    def test_discovers_and_generates_new_operation_for_all_clients(self) -> None:
        for platform in PLATFORMS:
            with self.subTest(platform=platform), tempfile.TemporaryDirectory(prefix="platform-sync-") as temp:
                root = Path(temp)
                _make_root(root, platform)
                source = _raw_spec(platform, extra=True)
                new_path = f"/{platform}/feeds/{{id}}"
                if platform == "tiktok":
                    source["paths"][new_path]["get"]["tags"] = ["TikTok Creative Center"]
                if platform == "tiktok-mobile":
                    new_path = "/tiktok/mobile/feeds/{id}"
                    source["paths"][new_path]["get"]["tags"] = ["TikTok"]
                if platform == "amazon":
                    source["paths"]["/amazon-jobs/search"] = {
                        "get": {
                            "operationId": "amazon-jobs-search",
                            "tags": ["Amazon Jobs"],
                            "responses": {"200": {"description": "OK"}},
                        }
                    }
                before_ids = {
                    operation["operationId"]
                    for methods in json.loads((root / "openapi/public.json").read_text())["paths"].values()
                    for operation in methods.values()
                }
                dry_run_before = _snapshot(root)
                report = sync.synchronize(root, spec_path=self._source_file(root, source))
                self.assertEqual(report["added"], [f"{platform}-new-feed"])
                self.assertEqual(report["version"], "1.3.0")
                self.assertEqual(_snapshot(root), dry_run_before, "dry run must leave the repository untouched")

                report = sync.synchronize(root, spec_path=self._source_file(root, source), apply=True, date="2026-10-07")
                self.assertTrue(report["changed"])
                self.assertEqual(report["contract_revision"], sync._contract_hash(sync.normalize_public_spec(source, platform)))
                config = json.loads((root / "platform.json").read_text())
                self.assertEqual(config["version"], "1.3.0")
                self.assertEqual(config["golang_version"], "1.3.0")
                self.assertEqual([release["version"] for release in config["releases"]], ["1.3.0", "1.2.3"])
                selected = json.loads((root / "openapi/public.json").read_text())
                selected_ids = {
                    operation["operationId"]
                    for methods in selected["paths"].values()
                    for operation in methods.values()
                }
                self.assertEqual(selected_ids, before_ids | {f"{platform}-new-feed"})
                self.assertNotIn("amazon-jobs-search", selected_ids)
                operation = selected["paths"][new_path]["get"]
                self.assertEqual(operation["security"], [{"ApiKeyAuth": []}])
                self.assertFalse(any(p.get("in") == "header" for p in operation.get("parameters", [])))

                class_name = config_for(platform)["class_name"]
                js = (root / "javascript/src/operations.js").read_text()
                js_types = (root / "javascript/src/index.d.ts").read_text()
                py_ops = (root / "python" / config["module_name"] / "operations.py").read_text()
                py_types = (root / "python" / config["module_name"] / "platform.pyi").read_text()
                docs = (root / "javascript/docs/javascript-operations.md").read_text()
                operation_count = sum(len(methods) for methods in selected["paths"].values())
                self.assertIn(f"operationCount = {operation_count};", js)
                self.assertIn(f"OPERATION_COUNT = {operation_count}", py_ops)
                self.assertIn("newFeed", js)
                self.assertIn("newFeed", js_types)
                self.assertIn("new_feed", py_ops)
                self.assertIn("new_feed", py_types)
                self.assertIn("newFeed", docs)
                self.assertIn(class_name, js_types)
                self.assertTrue((root / "javascript/package.json").exists())
                self.assertRegex((root / "client.go").read_text(), r'(?m)\bVersion\s*=\s*"1\.3\.0"')
                generated_operation_files = (
                    root / "javascript/src/operations.js",
                    root / "python" / config["module_name"] / "operations.py",
                    root / "operations.go",
                    root / "ruby/lib/crawlora" / platform / "operations.json",
                    root / "java/src/main/java/net/crawlora" / platform.replace("-", "_") / "Client.java",
                    root / "php/src/Crawlora" / "".join(part.capitalize() for part in platform.split("-")) / "operations.json",
                    root / "rust/src/services_generated.rs",
                )
                for generated_file in generated_operation_files:
                    with self.subTest(platform=platform, generated_file=str(generated_file)):
                        self.assertIn(f"{platform}-new-feed", generated_file.read_text())
                self.assertIn('VERSION = "1.3.0"', (root / "ruby/lib/crawlora" / platform / "version.rb").read_text())
                self.assertIn("<version>1.3.0</version>", (root / "java/pom.xml").read_text())
                self.assertIn('version = "1.3.0"', (root / "rust/Cargo.toml").read_text())
                self.assertIn('version = "1.3.0"', (root / "rust/Cargo.lock").read_text())
                self.assertEqual(json.loads((root / "php/composer.json").read_text())["name"], f"crawlora/{platform}")
                self.assertIn(f"github.com/Crawlora-org/crawlora-{platform}", (root / "README.md").read_text())

    def test_platform_tagged_operation_with_unexpected_id_is_not_silently_ignored(self) -> None:
        tag_by_platform = {
            "reddit": "Reddit",
            "tiktok": "TikTok Top Ads",
            "amazon": "Amazon",
            "imdb": "IMDb",
        }
        for platform, tag in tag_by_platform.items():
            with self.subTest(platform=platform):
                source = _raw_spec(platform)
                operation = _operation(platform, "unexpected-id")
                operation["operationId"] = "new-endpoint-without-platform-prefix"
                operation["tags"] = [tag]
                source["paths"][f"/{platform}/new-endpoint"] = {"get": operation}
                with self.assertRaisesRegex(ValueError, "unexpected operation ID"):
                    sync.normalize_public_spec(source, platform)

    @staticmethod
    def _source_file(root: Path, value: dict) -> Path:
        path = root.parent / (root.name + "-source.json")
        _write_json(path, value)
        return path

    def test_cycles_are_retained_and_unrelated_changes_are_noop(self) -> None:
        for platform in PLATFORMS:
            with self.subTest(platform=platform), tempfile.TemporaryDirectory(prefix="platform-sync-") as temp:
                root = Path(temp) / "client"
                root.mkdir()
                raw = _raw_spec(platform)
                raw["definitions"]["Envelope"]["properties"]["parent"] = {"$ref": "#/definitions/Item"}
                raw["definitions"]["Item"]["properties"]["envelope"] = {"$ref": "#/definitions/Envelope"}
                config = _make_root(root, platform, raw)
                self.assertEqual(set(json.loads((root / "openapi/public.json").read_text())["definitions"]), {"Envelope", "Item"})
                before = _snapshot(root)
                unrelated = copy.deepcopy(raw)
                unrelated["info"]["version"] = "2027.01"
                unrelated["paths"]["/other/endpoint"] = {"get": _operation("other", "endpoint")}
                report = sync.synchronize(root, spec_path=self._source_file(root, unrelated))
                self.assertFalse(report["changed"])
                self.assertEqual(report["contract_revision"], config["contract_revision"])
                self.assertEqual(_snapshot(root), before)
                self.assertEqual(json.loads((root / "platform.json").read_text())["source_contract_sha256"], config["source_contract_sha256"])

    def test_description_only_change_is_patch_and_applies_with_history(self) -> None:
        with tempfile.TemporaryDirectory(prefix="platform-sync-") as temp:
            root = Path(temp)
            _make_root(root, "sofascore")
            source = _raw_spec("sofascore")
            source["paths"]["/sofascore/search"]["get"]["description"] = "Updated documentation only"
            report = sync.synchronize(root, spec_path=self._source_file(root, source))
            self.assertEqual(report["version"], "1.2.4")
            self.assertEqual(report["modified"], ["sofascore-search"])
            sync.synchronize(root, spec_path=self._source_file(root, source), apply=True, date="2026-10-07")
            changelog = (root / "CHANGELOG.md").read_text()
            self.assertIn("## 1.2.4 — 2026-10-07", changelog)
            self.assertIn("## 1.2.3 — 2026-10-07", changelog)

    def test_schema_property_named_title_is_wire_data_and_keeps_info_version(self) -> None:
        with tempfile.TemporaryDirectory(prefix="platform-sync-") as temp:
            root = Path(temp)
            raw = _raw_spec("sofascore")
            raw["definitions"]["Item"]["properties"]["title"] = {"type": "string"}
            _make_root(root, "sofascore", raw)
            source = copy.deepcopy(raw)
            source["info"]["version"] = "2027.01"
            source["definitions"]["Item"]["properties"]["title"] = {"type": "integer"}
            report = sync.synchronize(root, spec_path=self._source_file(root, source))
            self.assertEqual(report["version"], "1.3.0")
            self.assertEqual(report["modified"], ["sofascore-search"])
            self.assertTrue(report["contract_revision"].startswith("sha256:"))
            sync.synchronize(root, spec_path=self._source_file(root, source), apply=True, date="2026-10-07")
            selected = json.loads((root / "openapi/public.json").read_text())
            config = json.loads((root / "platform.json").read_text())
            self.assertEqual(selected["info"]["version"], raw["info"]["version"])
            self.assertEqual(selected["definitions"]["Item"]["properties"]["title"]["type"], "integer")
            self.assertEqual(config["contract_revision"], "sha256:" + hashlib.sha256(dumps(selected).encode()).hexdigest())

    def test_transport_metadata_change_requires_runtime_review_before_mutation(self) -> None:
        with tempfile.TemporaryDirectory(prefix="platform-sync-") as temp:
            root = Path(temp)
            _make_root(root, "sofascore")
            before = _snapshot(root)
            for field, value in (("host", "api-next.crawlora.net"), ("basePath", "/api/v2"), ("schemes", ["http"])):
                source = _raw_spec("sofascore", extra=True)
                source[field] = value
                with self.subTest(field=field), self.assertRaisesRegex(ValueError, "runtime transport review required"):
                    sync.synchronize(root, spec_path=self._source_file(root, source), apply=True)
                self.assertEqual(_snapshot(root), before)

    def test_replacement_failure_after_first_write_restores_tree_and_removes_temps(self) -> None:
        with tempfile.TemporaryDirectory(prefix="platform-sync-") as temp:
            root = Path(temp)
            _make_root(root, "sofascore")
            before = _snapshot(root)
            source = self._source_file(root, _raw_spec("sofascore", extra=True))
            original_replace = sync.os.replace
            replacements = 0

            def fail_second_replace(source_path, target_path):
                nonlocal replacements
                replacements += 1
                if replacements == 2:
                    raise OSError("injected replacement failure")
                return original_replace(source_path, target_path)

            with patch.object(sync.os, "replace", side_effect=fail_second_replace):
                with self.assertRaisesRegex(ValueError, "previous files restored"):
                    sync.synchronize(root, spec_path=source, apply=True)
            self.assertGreaterEqual(replacements, 2)
            self.assertEqual(_snapshot(root), before)
            self.assertFalse(any(".sync-" in path.name for path in root.rglob("*")))

    def test_failed_inputs_removals_and_generation_leave_files_untouched(self) -> None:
        with tempfile.TemporaryDirectory(prefix="platform-sync-") as temp:
            root = Path(temp) / "client"
            root.mkdir()
            _make_root(root, "sofascore")
            source_file = self._source_file(root, _raw_spec("sofascore", extra=True))
            before = _snapshot(root)
            broken = root.parent / "broken.json"
            broken.write_text("{")
            for candidate in (broken, self._source_file(root, {"swagger": "2.0", "paths": {}})):
                with self.subTest(candidate=candidate.name), self.assertRaises(ValueError):
                    sync.synchronize(root, spec_path=candidate, apply=True)
                self.assertEqual(_snapshot(root), before)

            removed = _raw_spec("sofascore")
            removed["paths"].pop("/sofascore/search")
            removed["paths"]["/sofascore/status"] = {"get": _operation("sofascore", "status")}
            with self.assertRaisesRegex(ValueError, "removed"):
                sync.synchronize(root, spec_path=self._source_file(root, removed), apply=True)
            self.assertEqual(_snapshot(root), before)

            with patch.object(sync, "regenerate", side_effect=RuntimeError("fixture generation failure")):
                with self.assertRaisesRegex(RuntimeError, "fixture generation"):
                    sync.synchronize(root, spec_path=self._source_file(root, _raw_spec("sofascore", extra=True)), apply=True)
            self.assertEqual(_snapshot(root), before)

    def test_dangling_refs_retrieval_and_invalid_semver_fail_without_writes(self) -> None:
        with tempfile.TemporaryDirectory(prefix="platform-sync-") as temp:
            root = Path(temp)
            config = _make_root(root, "sofascore")
            before = _snapshot(root)
            invalid = _raw_spec("sofascore", extra=True)
            invalid["paths"]["/sofascore/search"]["get"]["responses"]["200"]["schema"] = {"$ref": "#/definitions/Missing"}
            with self.assertRaisesRegex(ValueError, "dangling"):
                sync.synchronize(root, spec_path=self._source_file(root, invalid), apply=True)
            invalid_auth = _raw_spec("sofascore", extra=True)
            invalid_auth["paths"]["/sofascore/search"]["get"]["security"] = [{"UnconfiguredAuth": []}]
            with self.assertRaisesRegex(ValueError, "security definition"):
                sync.synchronize(root, spec_path=self._source_file(root, invalid_auth), apply=True)
            with patch.object(sync, "urlopen", side_effect=URLError("offline")):
                with self.assertRaisesRegex(ValueError, "source request failed"):
                    sync.synchronize(root)
            invalid_config = copy.deepcopy(config)
            invalid_config["version"] = "1.2"
            _write_json(root / "platform.json", invalid_config)
            with self.assertRaisesRegex(ValueError, "semantic version"):
                sync.synchronize(root, spec_path=self._source_file(root, _raw_spec("sofascore", extra=True)), apply=True)
            _write_json(root / "platform.json", config)
            self.assertEqual(_snapshot(root), before)

    def test_private_routes_jwt_operations_and_alias_collisions_are_rejected(self) -> None:
        with tempfile.TemporaryDirectory(prefix="platform-sync-") as temp:
            root = Path(temp)
            _make_root(root, "sofascore")
            before = _snapshot(root)
            raw = _raw_spec("sofascore", extra=True)
            for section in ("admin", "internal", "private"):
                raw["paths"][f"/sofascore/{section}/probe"] = {
                    "get": _operation("sofascore", f"{section}-probe")
                }
            jwt = _operation("sofascore", "jwt-probe")
            jwt["parameters"].append({"name": "Authorization", "in": "header", "type": "string"})
            raw["paths"]["/sofascore/jwt-probe"] = {"get": jwt}
            selected = sync.normalize_public_spec(raw, "sofascore")
            ids = {operation["operationId"] for methods in selected["paths"].values() for operation in methods.values()}
            self.assertEqual(ids, {"sofascore-search", "sofascore-new-feed"})

            for suffix in ("request", "close", "constructor"):
                collision = copy.deepcopy(raw)
                collision["paths"][f"/sofascore/{suffix}"] = {"get": _operation("sofascore", suffix)}
                with self.subTest(alias=suffix), self.assertRaisesRegex(ValueError, "collisionalias"):
                    sync.synchronize(root, spec_path=self._source_file(root, collision), apply=True)
                self.assertEqual(_snapshot(root), before)

    def test_apply_is_deterministic_and_repeat_sync_is_byte_identical(self) -> None:
        with tempfile.TemporaryDirectory(prefix="platform-sync-") as temp:
            root = Path(temp)
            _make_root(root, "youtube")
            source = self._source_file(root, _raw_spec("youtube", extra=True))
            first = sync.synchronize(root, spec_path=source, apply=True, date="2026-10-07")
            after_first = _snapshot(root)
            second = sync.synchronize(root, spec_path=source, apply=True, date="2026-10-07")
            self.assertTrue(first["changed"])
            self.assertFalse(second["changed"])
            self.assertEqual(first["contract_revision"], second["contract_revision"])
            self.assertEqual(after_first, _snapshot(root))


if __name__ == "__main__":
    unittest.main()
