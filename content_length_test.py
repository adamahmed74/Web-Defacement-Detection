# import hashlib
# import requests
# import time
# import json
# import difflib


# # URL to monitor
# ##url = 'http://127.0.0.1/Projects/planets%20project%2030-8-2023/planets.html'

# # Frequency of checks (in seconds)
# check_interval = 5  # 5 seconds

# # Function to get the content of the web PAGE
# def get_content(url):
#     response = requests.get(url)
#     content = response.text
#     return (content)

# def detect_defacment(diff_percent,url):
#     print(f'diff percentage: {diff_percent:.2f}%')
#     if diff_percent >= 5 : 
#         print(f'WARNING: Web defacement detected on {url}!')
#         return 1
#     else:
        
#         print(f'No change detected for {url}.')
#         return 0

# def compare_strings(string1, string2):
#     # Split the strings into lines for comparison
#     content1 = string1.splitlines(keepends=True)
#     content2 = string2.splitlines(keepends=True)
#     # Compare the contents of the two strings
#     diff = difflib.unified_diff(content1, content2, fromfile='string1', tofile='string2', lineterm='')
#     return list(diff)

# def content_length_main(url,baseline,url_id,client_name):
#     from db_data import update_baseline
#     # Initial content of the webpage
#     initial_content= baseline
#     #number of lines of initial content 1000
#     number_of_lines_initial = len(initial_content.splitlines())
#     #number of lines for diff content  250  ,   percent = 250/1000 x 100 = 25%

#     while True:
#         time.sleep(check_interval)
#         current_content = get_content(url)
#         diff_content = compare_strings(initial_content, current_content)
#         number_of_lines_diff = len(diff_content)
#         diff_percent = (number_of_lines_diff/number_of_lines_initial) * 100
#         result = detect_defacment(diff_percent,url)
#         if result == 0 and  diff_percent != 0 : 
#             update_baseline(current_content,url_id)
#             initial_content = current_content
#         elif result == 1:
#             client = {
#                     'Client Name':f'{client_name}', 
#                     'Difference': f'{diff_percent}%'  # Using an f-string for formatting
#                     }
#             print(json.dumps(client))

import hashlib
import requests
import time
import json
import difflib

# Frequency of checks (in seconds)
check_interval = 5  # 5 seconds

# Function to get the content of the web page
def get_content(url):
    response = requests.get(url)
    return response.text

def detect_defacement(diff_percent, url, length_difference):
    print(f'Difference percentage: {diff_percent:.2f}%, Length difference: {length_difference}')
    if diff_percent >= 5: 
        print(f'WARNING: Web defacement detected on {url}!')
        return 1
    else:
        print(f'No change detected for {url}.')
        return 0

def compare_strings(string1, string2):
    # Split the strings into lines for comparison
    content1 = string1.splitlines(keepends=True)
    content2 = string2.splitlines(keepends=True)
    # Compare the contents of the two strings
    diff = difflib.unified_diff(content1, content2, fromfile='string1', tofile='string2', lineterm='')
    return list(diff)

def content_length_main(url, baseline, url_id, client_name):
    from db_data import update_baseline
    # Initial content of the webpage
    initial_content = baseline
    baseline_length = len(initial_content)

    while True:
        time.sleep(check_interval)
        current_content = get_content(url)
        
        # Calculate absolute length difference
        current_length = len(current_content)
        length_difference = abs(current_length - baseline_length)
        
        # Calculate the percentage change
        diff_percent = (length_difference / baseline_length) * 100
        
        # Compare contents and detect defacement
        result = detect_defacement(diff_percent, url, length_difference)

        if result == 0 and diff_percent != 0: 
            update_baseline(current_content, url_id)
            initial_content = current_content
            baseline_length = current_length  # Update the baseline length
        elif result == 1:
            client = {
                'Client Name': client_name, 
                'Difference Percentage': f'{diff_percent:.2f}%',  # Using f-string for formatting
                'Length Difference': length_difference
            }
            print(json.dumps(client))