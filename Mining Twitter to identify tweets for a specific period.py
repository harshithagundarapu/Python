import tweepy
# Replace with your own Bearer Token from Twitter Developer Portal
bearer_token = 
"AAAAAAAAAAAAAAAAAAAAADhM4QEAAAAAEhGXBfqa4kNwgb3%2F3XEC8JceL
Ys%3D0AVX5bRfhoQTvuRjjokbg7zOQ6egn1VOGtL2xEXIW4N7IGsX9P"
# Initialize Tweepy client with bearer token
client = tweepy.Client(bearer_token=bearer_token)
# Define your search query
query = "AI OR Machine Learning"
# Fetch recent tweets matching the query
tweets = client.search_recent_tweets(
query=query,
 max_results=100, 
 tweet_fields=['created_at', 'text'] 
)
# Check if tweets are returned
if tweets.data is not None:
 # Print tweet creation date and text
 for tweet in tweets.data:
 print(f"Created at: {tweet.created_at}")
 print(f"Tweet text: {tweet.text}\n")
else:
 print("No tweets found for this query.")
