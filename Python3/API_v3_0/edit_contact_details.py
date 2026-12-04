import json
import requests

# First ask the user to enter a path to a json and the id of the user
file = input("Enter the path to a JSON: ")
user = input("Please enter the contact details ID: ")
if file.endswith(".json") and user.isdigit():
    try:
        with open(file, 'r') as json_file_data:
            raw_data = json_file_data.read()
            data = json.loads(raw_data)
    except FileNotFoundError:
        print("File not found.")
        quit()
    except IOError:
        print("Could not read the file.")
        quit()
    except json.decoder.JSONDecodeError:
        print("The file is not valid JSON.")
        quit()
    # Add a access-token and hand over the json to the server
    print("The given file seems to be valid, doing the transfer...")
    header={'Authorization': 'Bearer <YOUR-API-KEY>'}
    request = requests.patch(f'https://easyverein.com/api/v3.0/contact-details/{user}/', headers=header, json=data)
    print(request.headers)
    print(request.status_code)
elif user.isdigit():
    print("Please enter the path to a .json file.")
else:
    print("Invalid member ID")
