use crawlora_yelp::{Client, ModelYelpMobileSearchResponseDoc, YelpSearchParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .yelp
        .search(YelpSearchParams {
            term: Some("coffee".to_owned()),
            location: Some("Seattle, WA".to_owned()),
            limit: Some(3),
            ..Default::default()
        })
        .await?;
    let data: ModelYelpMobileSearchResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
