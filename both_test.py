import hashlib
import requests
import time
import difflib
from bs4 import BeautifulSoup
import json

# Frequency of checks (in seconds)
check_interval = 5  # 5 seconds

def both_main(url,baseline,url_id,client_name):
    # 1) run content length
    from db_data import update_baseline
    from content_length_test import get_content,compare_strings,detect_defacement
    from blacklist_test import get_content_new,get_content_blacklist,load_blacklist,find_unique_words
    # # Initial content of the webpage
    # initial_content= baseline
    # #number of lines of initial content 1000
    # number_of_lines_initial = len(initial_content.splitlines())
    # while True:
    #     time.sleep(check_interval)
    #     current_content = get_content(url)
    #     diff_content = compare_strings(initial_content, current_content)
    #     number_of_lines_diff = len(diff_content)
    #     diff_percent = number_of_lines_diff/number_of_lines_initial * 100
    #     result = detect_defacement(diff_percent,url,length_difference)
    #     if result == 0 and  diff_percent != 0 : 
    #         update_baseline(current_content,url_id)
    #         initial_content = current_content
    #     elif result == 1:


    # Initial content of the webpage
    initial_content = baseline
    # Number of lines of initial content
    number_of_lines_initial = len(initial_content.splitlines())

    while True:
        time.sleep(check_interval)  # Ensure check_interval is defined globally or passed as needed
        current_content = get_content(url)  # Fetch current content

        # Compare the current content with the initial content
        diff_content = compare_strings(initial_content, current_content)
        number_of_lines_diff = len(diff_content)
        
        # Calculate the percentage difference
        diff_percent = (number_of_lines_diff / number_of_lines_initial) * 100 if number_of_lines_initial > 0 else 0
        
        # Calculate the absolute length difference
        length_difference = abs(len(current_content) - len(initial_content))

        # Detect defacement using the updated detect_defacement function
        result = detect_defacement(diff_percent, url, length_difference)

        if result == 0 and diff_percent != 0: 
            # No defacement detected and change is present
            update_baseline(current_content, url_id)  # Update the baseline in the database
            initial_content = current_content  # Update initial content for next iteration
            number_of_lines_initial = len(initial_content.splitlines())  # Update line count for future comparisons
        elif result == 1:
            # Handle the case where defacement is detected
            print(f"WARNING: Defacement detected on {url}. Difference percentage: {diff_percent:.2f}%, Length difference: {length_difference}.")
                
# Note: Ensure that check_interval is defined globally or passed to this function if necessary.

    
    
            # 2) run blacklist 
                # Initial content of the webpage
                initial_content_blacklist = get_content_new(baseline)
                current_content = get_content_blacklist(url)
                diff_content = find_unique_words(initial_content_blacklist, current_content)
                number_of_words_diff = len(diff_content)
                for one_word in diff_content : 
                        defaced_word= load_blacklist(one_word)
                        if  defaced_word is not None : # defacement attack exist
                            # Calculate the percentage of differences
                            client = {
                                    'Client Name':f'{client_name}', 
                                    'Defaced Word': f'{defaced_word}',
                                    'Difference': f'{diff_percent}%' 
                                    # Using an f-string for formatting
                                    }
                            print(json.dumps(client))
                
                            
                print(number_of_words_diff)