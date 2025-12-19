import requests
import csv

BASE_URL = "https://jsonplaceholder.typicode.com/users"

# --------------------
# GET METHOD
# --------------------
print("----- GET METHOD -----")
get_url = f"{BASE_URL}/1"
get_response = requests.get(get_url)

if get_response.status_code == 200:
    data = get_response.json()
    print(data)

    # Save GET response to CSV
    csv_file = "user.csv"
    with open(csv_file, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=data.keys())
        writer.writeheader()
        writer.writerow(data)

    print(f"GET response saved to {csv_file}")
else:
    print("GET failed:", get_response.status_code)


# --------------------
# PUT METHOD
# --------------------
print("\n----- PUT METHOD -----")
put_url = f"{BASE_URL}/1"

put_payload = {
    "userId": 1,
    "id": 1,
    "title": "Updated todo using PUT from Python",
    "completed": True
}

put_response = requests.put(put_url, json=put_payload)

if put_response.status_code == 200:
    print(put_response.json())
else:
    print("PUT failed:", put_response.status_code)


# --------------------
# DELETE METHOD
# --------------------
print("\n----- DELETE METHOD -----")
delete_url = f"{BASE_URL}/1"
delete_response = requests.delete(delete_url)

if delete_response.status_code == 200:
    print("Delete successful")
else:
    print("DELETE failed:", delete_response.status_code)
