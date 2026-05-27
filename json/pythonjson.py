# ----------------------------
# Python JSON Files
# ----------------------------

import json
import os

# ----------------------------
# Function to create a JSON file from a list of responses
# ----------------------------
def create_json_file(filename):
    api_responses = [
        {"id": 1, "first_name": "Alice", "last_name": "Johnson"},
        {"id": 2, "first_name": "Bob", "last_name": "Smith"},
        {"id": 3, "first_name": "Charlie", "last_name": "Brown"},
        {"id": 4, "first_name": "Diana", "last_name": "Martinez"},
        {"id": 5, "first_name": "Ethan", "last_name": "Williams"}
    ]

    # Write each dictionary as a JSON string in the file
    with open(filename, 'w') as outfile:
        for response in api_responses:
            print(json.dumps(response), file=outfile)

    print(f"Created sample JSON file: {filename}\n")

# ----------------------------
# Function to read JSON file
# ----------------------------
def read_json_file(filename):
    try:
        with open(filename, 'r') as file:
            # Load all JSON objects into a list
            data = [json.loads(line) for line in file]
            print(f"Data from {filename}:")
            for item in data:
                print(item)
            return data
    except FileNotFoundError:
        print(f"File {filename} not found!")
        return []

# ----------------------------
# Function to append new data to a JSON file
# ----------------------------
def append_to_json_file(filename, new_entry):
    data = read_json_file(filename)  # Read current data
    data.append(new_entry)           # Add new entry

    # Write updated data back
    with open(filename, 'w') as file:
        json.dump(data, file, indent=4)

    print(f"\nAdded new entry to {filename}:", new_entry)

# ----------------------------
# Function to create JSON representation of a directory
# ----------------------------
def create_directory_json(path):
    result = {'name': os.path.basename(path), 'type': 'folder', 'children': []}

    if not os.path.isdir(path):
        return result

    for entry in os.listdir(path):
        entry_path = os.path.join(path, entry)
        if os.path.isdir(entry_path):
            result['children'].append(create_directory_json(entry_path))
        else:
            result['children'].append({'name': entry, 'type': 'file'})

    return result

# ----------------------------
# Main Program
# ----------------------------
def main():
    # 1. Create a sample JSON file
    sample_file = 'sample.json'
    create_json_file(sample_file)

    # 2. Read the JSON file
    data = read_json_file(sample_file)

    # 3. Append a new entry
    new_data = {"id": 6, "first_name": "Peyton", "last_name": "Ford"}
    append_to_json_file(sample_file, new_data)

    # 4. Create JSON representation of a directory
    path = input("\nEnter a directory path to create JSON representation: ")
    if not os.path.exists(path):
        print("Directory does not exist!")
    else:
        directory_json = create_directory_json(path)
        with open('directory.json', 'w') as outfile:
            json.dump(directory_json, outfile, indent=4)
        print(f"\nDirectory JSON saved to 'directory.json'.")

# ----------------------------
# Run main program
# ----------------------------
if __name__ == "__main__":
    main()
