import csv


#cleaning the dataset function
def clean_dataset(twitter_dataset):
    cleaned_tweets = []
    bad_rows = 0
    
    try:
        with open(twitter_dataset, 'r', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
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
    if not cleaned_tweets:
        return None
    
    viral = cleaned_tweets[0]
    for tweet in cleaned_tweets[1:]:
        if tweet['Likes'] > viral['Likes']:
            viral = tweet
    return viral


#sorting the tweets by likes function
def sort_by_likes(cleaned_tweets):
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
    if not sorted_tweets:
        print("No tweets to display!")
        return
    limit = min(10, len(sorted_tweets))

    print("Top 10 Tweets by Likes:")
    print("*" * 30)
    for i in range(limit):
        tweet = sorted_tweets[i]
        print(f"{i+1}. {tweet['Username']}: {tweet['Text']} - Likes: {tweet['Likes']}")


#searching for a keyword in tweets function
def seacrh_tweet(cleaned_tweets, keyword):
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
    if not results:
        print("No tweets found with the given keyword.")
        return
    
    print(f"Found {len(results)} tweets containing the keyword:")
    print("*" * 30)
    for tweet in results:
        print(f"{tweet['Username']}: {tweet['Text']} - Likes: {tweet['Likes']}")

#main function
if __name__ == "__main__":
    twitter_dataset = './twitter_dataset.csv'  # Path to your dataset
    cleaned_tweets, bad_rows = clean_dataset(twitter_dataset)
    print(f"Cleaned Tweets: {len(cleaned_tweets)}")
    #print(f"cleaned_tweets: {cleaned_tweets[-1]}")
    print(f"Bad Rows: {bad_rows}")
    print("_" * 30)
    #print(f"Viral Post: {viral_post(cleaned_tweets)}")
    viral = viral_post(cleaned_tweets)
    if viral:
        print("\nViral Tweet:")
        print(f"Username: {viral['Username']}")
        print(f"Text: {viral['Text']}")
        print(f"Likes: {viral['Likes']}")
    sorted_tweets = sort_by_likes(cleaned_tweets)
    print_top_10(sorted_tweets)
    print("_" * 30)
    keyword = input("\nEnter a keyword to search for in tweets: ")
    search_results = seacrh_tweet(cleaned_tweets, keyword)
    print_search_results(search_results)