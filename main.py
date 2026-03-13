import datetime
import json
import os
import re

# FILE_PATH = 'example.json'

PATTERN = r'^\d{1,2}/\d{1,2}/\d{2,}$'
# key_to_update = 'date'
new_date_value = '8/21/21'


def going_through_directory(directory):
    for filename in os.listdir(directory):
       print(filename)
       read_update_file(filename, "date")


def read_update_file(FILE_PATH, key_to_update):
    try:
        # 1. Read JSON file
        with open(FILE_PATH, 'r') as file:
            data = json.load(file)

        for item in data:
            if key_to_update in item and re.fullmatch(PATTERN, item[key_to_update]):
                current_date = item[key_to_update]
                date_obj = datetime.datetime.strptime(current_date, '%m/%d/%y')
                difference = 0 if date_obj.year >= 1900 or date_obj.year <= 1999 else 100
                starting_year = date_obj.replace(year=date_obj.year - difference)
                item[key_to_update] = starting_year.strftime('%Y-%m-%d')

        # 4. Write back to file
        with open(FILE_PATH, 'w') as file:
            json.dump(data, file, indent=4)

    except FileNotFoundError:
        print(f"Error: {FILE_PATH} not found.")
    except json.JSONDecodeError:
        print("Error: Failed to decode JSON.")

going_through_directory(r"<insert_full_path>git ")