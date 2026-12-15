require_relative "lib/crawlora/yelp/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-yelp"
  spec.version = Crawlora::Yelp::VERSION
  spec.summary = "Yelp API client for Crawlora (8 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Yelp API. Access local business search, business details, reviews, menus, photos, and geocoding. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=yelp-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-yelp", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-yelp/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
