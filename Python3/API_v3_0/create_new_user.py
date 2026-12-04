import json
import requests


# First ask the user to enter a path to a json
file = input("Enter the path to a JSON:")
if file.endswith(".json"):
    try:
        # Try to open the given file, extract the data and check if the given file is a valid json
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
    request = requests.post('https://easyverein.com/api/v3.0/member/', headers=header, json=data)
    print(request.status_code)
else:
    print("Please enter the path to a .json file.")
