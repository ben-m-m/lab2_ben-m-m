import csv
import sys
import os

#cleaning the dataset function
"""
Reads the csv file, checks for invalid(text column) data, returns:
-cleaned up tweets: a list of dictionaries with keys: Tweet_ID, Username, Text, Retweets, Likes, Timestamp
-number of bad rows: a count of rows with missing or invalid text data
"""
def clean_dataset(twitter_dataset):
    cleaned_tweets = []
    bad_rows = 0
    
    try:
        with open(twitter_dataset, 'r', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                #Extract fields and remove whitespace
                text = row.get('Text', '').strip()
                likes = row.get('Likes', '').strip()
                retweets = row.get('Retweets', '').strip()
                username = row.get('Username', '').strip()
                tweet = row.get('Tweet_ID', '').strip()
                time = row.get('Timestamp', '').strip()

                if not text:
                    bad_rows += 1
                    continue
                if not likes:
                    likes = 0
                if not retweets:
                    retweets = 0
                
                cleaned_tweets.append({
                    "Tweet_ID": tweet,
                    "Username": username,
                    "Text": text,
                    "Retweets": int(retweets),
                    "Likes": int(likes),
                    "Timestamp": time
                })

    except FileNotFoundError:
        print("File not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

    return cleaned_tweets, bad_rows


#finding the viral post function
def viral_post(cleaned_tweets):
    #Finds tweet with the highest number of likes. If there are no tweets, returns None.
    if not cleaned_tweets:
        return None
    
    viral = cleaned_tweets[0]
    for tweet in cleaned_tweets[1:]:
        if tweet['Likes'] > viral['Likes']:
            viral = tweet
    return viral


#sorting the tweets by likes function
def sort_by_likes(cleaned_tweets):
    #uses selection sort to sort the tweets in descending order based on the number of likes. Returns the sorted list of tweets.
    tweets = cleaned_tweets.copy()

    for i in range(len(tweets)):
        max_index = i
        for j in range(i+1, len(tweets)):
            if tweets[j]['Likes'] > tweets[max_index]['Likes']:
                max_index = j
        tweets[i], tweets[max_index] = tweets[max_index], tweets[i]

    return tweets


#printing the top 10 tweets function
def print_top_10(sorted_tweets):
    #prints the top 10 tweets from the sorted list,
    # displaying the username, text, and number of likes for each tweet.
    # If there are fewer than 10 tweets,
    # it prints all of them.
    if not sorted_tweets:
        print("No tweets to display!")
        return
    limit = min(10, len(sorted_tweets))
    print("-" * 50)
    print()

    print("Top 10 Tweets by Likes:")
    print("*" * 50)
    for i in range(limit):
        tweet = sorted_tweets[i]
        print(f"{i+1}. {tweet['Username']}: {tweet['Text']} - Likes: {tweet['Likes']}")
        print("-" * 50)
        print()


#searching for a keyword in tweets function
def search_tweet(cleaned_tweets, keyword):
    #searches for tweets containing a keyword in the text.
    # It returns a list of tweets that contain the keyword,
    # ignoring case sensitivity. 
    # If the keyword is empty, it returns an empty list.
    results = []
    if not keyword:
        print("Keyword cannot be empty.")
        return results
    
    for tweet in cleaned_tweets:
        if keyword.lower() in tweet['Text'].lower():
            results.append(tweet)
    return results

#printing the search results function
def print_search_results(results):
    #prints tweets that much the keyword search
    if not results:
        print("No tweets found with the given keyword.")
        return
    
    print(f"Found {len(results)} tweets containing the keyword:")
    print("*" * 50)
    for tweet in results:
        print(f"{tweet['Username']}: {tweet['Text']} - Likes: {tweet['Likes']}")
        print("-" * 50)
        print()

#main function
if __name__ == "__main__":
    twitter_dataset = './twitter_dataset.csv'  # Path to your dataset
    
    #Step 1: Clean the dataset and count bad rows
    cleaned_tweets, bad_rows = clean_dataset(twitter_dataset)
    print(f"Cleaned Tweets: {len(cleaned_tweets)}")
    print(f"Bad Rows: {bad_rows}")
    print("=" * 50)

    #Step 2: Find and print the viral post
    viral = viral_post(cleaned_tweets)
    if viral:
        print("\nTop Viral Tweet:")
        print("-" * 50)
        print(f"Username: {viral['Username']}")
        print(f"Text: {viral['Text']}")
        print(f"Likes: {viral['Likes']}")

    #Step 3: Sort tweets by likes and print the top 10
    sorted_tweets = sort_by_likes(cleaned_tweets)
    print_top_10(sorted_tweets)
    print("=" * 50)

    #Step 4: Search for a keyword in tweets and print results
    keyword = input("\nEnter a keyword to search for in tweets: ")
    search_results = search_tweet(cleaned_tweets, keyword)
    print_search_results(search_results)
    print("The End:")
