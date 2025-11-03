"""
Reflection (200 words):

Working on this project helped me understand the difference between lists and dictionaries in Python. 
Lists are straightforward and easy to iterate through, but they rely on index positions, which can 
be tricky when trying to identify specific entries. Dictionaries allow me to store key-value pairs, 
making it much easier to access or update specific pieces of data without knowing their position. 
However, dictionaries were more challenging when I needed to loop over multiple entries or maintain 
order, since their iteration is based on keys rather than sequence.

For future projects, I can see myself using lists when order matters, such as tracking events or 
timelines, and dictionaries when I need to map specific attributes to unique identifiers, like user 
profiles or inventory systems. Understanding how to combine these structures effectively will be 
important for scaling up projects or handling more complex datasets.

One thing I want to explore further is implementing filtering and sorting options for dictionaries, 
because it can be tricky to sort by values or multiple criteria efficiently. I also want to explore 
creating more interactive user interfaces for managing data programmatically, which could make 
projects more intuitive for end users.
"""

import json

DATA_FILE = "data.json"

# Initialize or load data
def initialize_data():
    try:
        with open(DATA_FILE, "r") as f:
            data = json.load(f)
        print("Data loaded successfully")
        return data
    except (FileNotFoundError, json.JSONDecodeError):
        print("Starting with empty data")
        return []
    except Exception as e:
        print(f"Unexpected error: {e}")
        return []

# Save data with error handling
def safe_save(data):
    try:
        with open(DATA_FILE, "w") as f:
            json.dump(data, f, indent=4)
        print("Data saved successfully")
    except Exception as e:
        print(f"Error saving data: {e}")

# Add item
def add_item(data, item):
    data.append(item)
    safe_save(data)

# Edit item
def edit_item(data, index, new_item):
    if 0 <= index < len(data):
        data[index] = new_item
        safe_save(data)
        print(f"Item at index {index} updated")
    else:
        print("Invalid index")

# Delete item with confirmation
def delete_item(data, index):
    if 0 <= index < len(data):
        confirm = input(f"Are you sure you want to delete item {data[index]}? (yes/no) ").lower()
        if confirm == "yes":
            removed = data.pop(index)
            safe_save(data)
            print(f"Deleted item: {removed}")
        else:
            print("Deletion cancelled")
    else:
        print("Invalid index")

# Creative feature: Summary/statistics view
def summary(data):
    print("\nDatabase Summary")
    print(f"Total entries: {len(data)}")
    keys = set()
    for item in data:
        if isinstance(item, dict):
            keys.update(item.keys())
    print(f"Keys in entries: {', '.join(keys)}\n")

# Example usage
if __name__ == "__main__":
    data = initialize_data()

    # Example adds
    add_item(data, {"name": "Alice", "score": 90})
    add_item(data, {"name": "Bob", "score": 85})
    add_item(data, {"name": "Charlie", "score": 88})

    # Example edit
    edit_item(data, 0, {"name": "Alice", "score": 95})

    # Show summary
    summary(data)
    
    print("\nAll operations completed successfully!")
    print("\nNote: The delete_item() function includes user confirmation.")
    print("To test deletion, call: delete_item(data, index) and respond 'yes' or 'no'.")
