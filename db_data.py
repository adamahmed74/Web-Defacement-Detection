import mysql.connector
from content_length_test import *
from both_test import *
from blacklist_test import *

# Global configuration for MySQL connection
DB_HOST = 'localhost'          # Replace with your database host
DB_USER = 'root'      # Replace with your MySQL username
DB_PASSWORD = ''  # Replace with your MySQL password
DB_NAME = 'defacement_detection'

METHODS = {
        0:'OFF',
        1:'CONTENT_LENGTH',
        2:'BLACKLIST',
        3:'BOTH'
        }

### DB __________________________

def get_active_clients_and_urls():
    # Connect to MySQL database using explicit arguments
    connection = mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )

    cursor = connection.cursor(dictionary=True)

    try:
        # Fetch all clients
        cursor.execute("SELECT * FROM clients WHERE status = 1")
        clients = cursor.fetchall()

        # Prepare a dictionary to hold clients and their URLs
        clients_urls_data = {}

        for client in clients:
            client_id = client['id']
            client_name = client['client_name']

            # Fetch URLs for each client
            cursor.execute("SELECT * FROM clients_urls WHERE client_id = %s", (client_id,))
            urls_rows = cursor.fetchall()
            
            # Add client and its URLs to the dictionary
            clients_urls_data[client_name] = urls_rows
                

        return clients_urls_data

    finally:
        # Close the connection
        cursor.close()
        connection.close()
        
        
        
def update_baseline(baseline , url_id):
    # Connect to MySQL database using explicit arguments
    connection = mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )

    cursor = connection.cursor(dictionary=True)

    try:
        
        # Fetch URLs for each client
        cursor.execute("UPDATE `clients_urls` SET `baseline`=%s WHERE `id` = %s  ", (baseline,url_id,) )
                # Commit the transaction
        connection.commit()

        # Validate the response
        if cursor.rowcount > 0:
            print(f"Successfully updated {cursor.rowcount} row(s).")
        else:
            print("No rows were updated. Please check the URL ID.")


    finally:
        # Close the connection
        cursor.close()
        connection.close()


def get_baseline(url_id):
# Connect to MySQL database using explicit arguments
    connection = mysql.connector.connect(
        host=DB_HOST,
        user=DB_USER,
        password=DB_PASSWORD,
        database=DB_NAME
    )

    cursor = connection.cursor()

    try:
        
        # Fetch URLs for each client
        cursor.execute("SELECT `baseline` FROM `clients_urls` WHERE `id` = %s  ", (url_id,) )
        baseline = cursor.fetchone()
        return baseline[0]

    finally:
        # Close the connection
        cursor.close()
        connection.close()
        

### DB __________________________


active_clients = get_active_clients_and_urls()

baseline = ""


if active_clients:
    for client_name,url_records in active_clients.items():
        for url_record in url_records:
            url_id = url_record['id']
            url = url_record['url']
            method_id = url_record['method_id']
            
            if (not url_record['baseline']):
                baseline = requests.get(url)
                baseline = baseline.text
                update_baseline(baseline, url_id)
            baseline = get_baseline(url_id)
            if method_id == 0:
                continue
            elif method_id == 1:
                print(METHODS[1]) 
                content_length_main(url,baseline,url_id,client_name)
            elif method_id == 2:
                print(METHODS[2])
                blacklist_main(url,baseline,url_id,client_name)
            elif method_id == 3:
                print(METHODS[3])
                both_main(url,baseline,url_id,client_name)
