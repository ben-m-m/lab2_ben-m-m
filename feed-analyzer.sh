#!/bin/bash

#script to find the top 5 most active users
FILE="twitter_dataset.csv"

#check if file exists in the current directory
if [ ! -f "$FILE" ]; then
    echo "Error: $FILE not found!"
    exit 1
fi


# Use an inline Python command to:
# 1. Read the CSV file safely using csv.DictReader
# 2. Count how many times each Username appears
# 3. Sort users by highest frequency
# 4. Print the top 5 most active users

python3 -c "import csv; import sys; f=open('$FILE'); r=csv.DictReader(f);
from collections import Counter; c=Counter(row['Username'] for row in r); print('\n'.join(f'{v} {k}' for k,v in c.most_common(5)))"
