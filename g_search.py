from dotenv import load_dotenv
import os
from serpapi import GoogleSearch
from rich import print
import pandas as pd
import re

#loading the environment variables from the .env file
load_dotenv()

#defining a function to clean the list of links by removing duplicates and filtering out unwanted links based on specific patterns
def clean_links_list(links: list[str]) -> list[str]:
    blocked_patterns = [ 
    "https://www.instagram.com/p/",
    "https://www.instagram.com/reel/",
    "https://instagram.com/p/",
    "https://instagram.com/reel/",
    "https://www.instagram.com/tv/",
    "https://instagram.com/tv/",
    "https://www.instagram.com/explore/",
    "https://instagram.com/explore/",
    "https://www.instagram.com/stories/",
    "https://instagram.com/stories/",
    "https://www.instagram.com/accounts/",
    "https://instagram.com/accounts/",  
    "https://www.instagram.com/about/",
    "https://instagram.com/about/",
    "/search?",
    "/explore/"
    ]
    pattern = "|".join(map(re.escape, blocked_patterns))
    keyword = "instagram.com"

    cleaned = (
        pd.Series(links)
        .drop_duplicates()
         .loc[
        lambda s:
        s.str.contains(keyword, case=False, na=False)
        & ~s.str.contains(pattern, case=False, na=False)]
        .tolist()
    )
    return cleaned




#defining a function to search for instagram links using the serpapi google search engine with the specified parameters
def search_instagram_links(query:str):
    serp_api_key = os.getenv("SERP_API_KEY")
    
    all_organic_results = []
    #by default I am going to scrape 5 pages of google search results for the given query, you can change it as per your requirement by adding "num" parameter in the parameters dictionary with the desired number of results to be scraped
    for start in range(0, 50, 10):
        parameters = {
            "engine": "google",
            "start": start,
            "api_key": serp_api_key,
            "q": query,
            "location": "kolkata india",
            "hl": "en",
            "gl": "in"
        }

        search = GoogleSearch(parameters)
        results = search.get_dict()
        if "organic_results" in results:
            organic_results = results["organic_results"]
            all_organic_results.extend(organic_results)
        print(f'Found {len(organic_results)} results on page starting at {start}')
    return all_organic_results


query_string = 'site:instagram.com "kolkata" "food" "restaurant"'
all_organic_results = search_instagram_links(query_string)
#extracting and printing the instagram links from the serp search result list of dictionaries

links = [result["link"] for result in all_organic_results if "link" in result]
cleaned_links = clean_links_list(links)

for link in cleaned_links:
    print(link)


