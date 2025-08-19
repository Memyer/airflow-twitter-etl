import tweepy
import pandas as pd 
import json
from datetime import datetime
import s3fs 
import sys
from dotenv import load_dotenv
import os

def run_twitter_etl():
    # Load environment variables from .env file
    load_dotenv()
    # Get the bearer token from environment variable
    bearer_token = os.getenv("BEARER_TOKEN")
    if not bearer_token:
        print("Error: BEARER_TOKEN not found in environment variables. Please create a .env file with BEARER_TOKEN=<your_token>.")
        sys.exit(1)

    # Check Tweepy version
    print(f"Tweepy version: {tweepy.__version__}")
    if tuple(map(int, tweepy.__version__.split('.'))) < (4, 0, 0):
        print("Tweepy version must be >= 4.0.0 for Twitter API v2 support.")
        sys.exit(1)

    # Minimal Tweepy v2 test
    client = tweepy.Client(bearer_token=bearer_token)
    try:
        user = client.get_user(username="elonmusk")
        print(f"User fetch test successful: {user}")
    except Exception as e:
        print(f"Bearer token authentication failed: {e}")
        sys.exit(1)

    # Get user ID for the username
    user_id = user.data.id

    # Fetch recent tweets from the user (max 100 per request)
    tweets = client.get_users_tweets(
        id=user_id,
        max_results=100,  # v2 max is 100 per request
        tweet_fields=["created_at", "public_metrics", "text"]
    )

    tweet_list = []
    if tweets.data:
        for tweet in tweets.data:
            refined_tweet = {
                "user": "elonmusk",
                "text": tweet.text,
                "favorite_count": tweet.public_metrics.get("like_count", 0),
                "retweet_count": tweet.public_metrics.get("retweet_count", 0),
                "created_at": tweet.created_at
            }
            tweet_list.append(refined_tweet)

    df = pd.DataFrame(tweet_list)
    df.to_csv('refined_tweets.csv')
    print('CSV file refined_tweets.csv has been created.')

if __name__ == "__main__":
    try:
        run_twitter_etl()
    except Exception as e:
        print(f"Error: {e}")