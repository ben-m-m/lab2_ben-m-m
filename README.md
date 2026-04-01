Lab 2 - Project overview

This project analyzes a dataset of social media posts from Twitter. The goal is to clean the dataset, extract meaningful insights, and implement core programming logic such as searching and sorting without using built-in Python functions like sort() or max().

Additionally, a Bash script is used to analyze user activity directly from the command line.

Project Folders structure

Features implemented
1. Data Cleaning
-Removes tweets with missing or empty text
-Replaces missing or invalid Likes and Retweets with 0
-Tracks and reports the number of bad rows removed

2 Viral post detection
-Finds the tweet with the highest number of Likes
-Implemented manually (no use of max())

3. Custom Sorting Algorithim
-Finds the tweet with the highest number of Likes
-Implemented manually (no use of max())

4. Top 10 viral tweets
-Displays the top 10 tweets after sorting

5. Keyword Search
-Allows user to search tweets by keyword
-Case-insensitive matching
-Displays number of matches and corresponding tweets

6. Bash Script Analyzer
-Extracts usernames from the dataset
-Counts frequency of tweets per user
-Displays the Top 5 Most Active Users

Sorting Algorithm(Selection sort)

The sorting algorithm used is Selection Sort.

It works by repeatedly finding the tweet with the highest number of likes in the unsorted portion of the list and swapping it into its correct position. This process continues until the entire list is sorted from highest to lowest likes.


How to run The project
1. Run the Python Script
-python3 data-detective.py

You will see:

1.Total cleaned tweets
2.Number of bad rows
3.Most liked tweet
4.Top 10 tweets
5.Prompt to search tweets by keyword
6.Output from keyword search

2. Run the bash script
First, make it executable:

chmod +x feed-analyzer.sh

Then run:

./feed-analyzer.sh

This will display the Top 5 most active users.


REquirements
-Python 3.x
-Bash (Linux/Mac terminal or WSL on Windows)

Notes:
-No built-in sorting or max functions were used in Python
-The solution handles missing and invalid data robustly
-The Bash script provides a quick command-line alternative for analysis

Skils Developed
Through this project, the following skills were developed:

-Data cleaning and validation
-Working with CSV files in Python
-Implementing custom algorithms (sorting & searching)
-Using Bash pipelines for data analysis

