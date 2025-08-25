import hashlib
import requests
import time
import difflib
from bs4 import BeautifulSoup
import json

def load_blacklist(diff_content):
    diff_content = diff_content.replace('\n', '').replace(' ', '').lower()
    filename="blacklist.txt"
    with open(filename, 'r') as file:
        for line in file:
            line = line.replace('\n', '').replace(' ', '').lower()
            if diff_content.lower() == line.lower():
                return  diff_content

# URL to monitor

# url = 'http://127.0.0.1/Projects/planets%20project%2030-8-2023/planets.html'

# Frequency of checks (in seconds)
check_interval = 5  # 5 seconds

# Function to get the text content of the web page
def get_content_blacklist(url):
    words_arr = []
    response = requests.get(url)
    response.raise_for_status()  # Ensure we notice bad responses
    print(f"Status Code: {response.status_code}")
    html = response.text
    
    soup = BeautifulSoup(html, 'html.parser')
    content = soup.get_text('\n')
    # Split content by new lines and loop through each line
    for line in content.split('\n'):
        if line.strip():  # Only print lines that are not empty
            words = line.split()  # Split the line into words
            for word in words:
                words_arr.append(word)
                
    return words_arr

def get_content_new(baseline):
    words_arr = []
    soup = BeautifulSoup(baseline, 'html.parser')
    content = soup.get_text('\n')
    # Split content by new lines and loop through each line
    for line in content.split('\n'):
        if line.strip():  # Only print lines that are not empty
            words = line.split()  # Split the line into words
            for word in words:
                words_arr.append(word)
                
    return words_arr

def find_unique_words(original_words,new_words):
    set1 = set(original_words)
    set2 = set(new_words)
    return set2 - set1


def blacklist_main(url,baseline,url_id,client_name):
    from db_data import update_baseline
    # Initial content of the webpage 
    initial_content = get_content_new(baseline)
    while True:
        time.sleep(check_interval)
        current_content = get_content_blacklist(url)
        diff_content = find_unique_words(initial_content, current_content)
        defaced_flag = 0
        number_of_words_diff = len(diff_content)
        for one_word in diff_content : 
                defaced_word= load_blacklist(one_word)
                if  defaced_word is not None : # defacement attack exist
                    defaced_flag = 1
                    # Calculate the percentage of differences
                    client = {
                            'Client Name':f'{client_name}', 
                            'Defaced Word': f'{defaced_word}'  # Using an f-string for formatting
                            }
                    print(json.dumps(client))
        if defaced_flag == 0 and number_of_words_diff >=1 : 
                        modfied_content  = requests.get(url)
                        modfied_content = modfied_content.text
                        update_baseline(modfied_content,url_id)
                        initial_content = current_content
                    
        print(number_of_words_diff)