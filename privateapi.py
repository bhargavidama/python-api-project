import requests
import pandas as pd
import os
from config import API_KEY   # Make sure API_KEY="your_key" in config.py

BASE_URL = "https://httpbin.org"   # Your test private API base URL


# ---------------------------------------------
# Utility: Save JSON data as CSV
# ---------------------------------------------
def save_to_csv(data, filename="api_output.csv"):
    """
    Convert API JSON response to CSV and save on your PC.
    """
    try:
        df = pd.json_normalize(data)
        filepath = os.path.join(os.getcwd(), filename)
        df.to_csv(filepath, index=False)
        print(f"📁 CSV saved successfully: {filepath}\n")
    except Exception as e:
        print("❌ Failed to save CSV:", e)


# ---------------------------------------------
# GET Request (Headers Authentication)
# ---------------------------------------------
def get_data():
    url = f"{BASE_URL}/get"
    headers = {"Authorization": f"Bearer {API_KEY}"}

    response = requests.get(url, headers=headers)
    data = response.json()

    print("\n🟢 GET RESPONSE:")
    print(data)

    save_to_csv(data, "get_output.csv")


# ---------------------------------------------
# POST Request (Bearer Authentication)
# ---------------------------------------------
def post_data():
    url = f"{BASE_URL}/post"
    headers = {"Authorization": f"Bearer {API_KEY}"}
    payload = {"message": "Testing POST request"}

    response = requests.post(url, json=payload, headers=headers)
    data = response.json()

    print("\n🟠 POST RESPONSE:")
    print(data)

    save_to_csv(data, "post_output.csv")


# ---------------------------------------------
# PUT Request (Bearer Authentication)
# ---------------------------------------------
def put_data():
    url = f"{BASE_URL}/put"
    headers = {"Authorization": f"Bearer {API_KEY}"}
    payload = {"update": "Testing PUT request"}

    response = requests.put(url, json=payload, headers=headers)
    data = response.json()

    print("\n🔵 PUT RESPONSE:")
    print(data)

    save_to_csv(data, "put_output.csv")


# ---------------------------------------------
# DELETE Request (Bearer Authentication)
# ---------------------------------------------
def delete_data():
    url = f"{BASE_URL}/delete"
    headers = {"Authorization": f"Bearer {API_KEY}"}

    response = requests.delete(url, headers=headers)
    data = response.json()

    print("\n🔴 DELETE RESPONSE:")
    print(data)

    save_to_csv(data, "delete_output.csv")


# ---------------------------------------------
# MAIN EXECUTION
# ---------------------------------------------
if __name__ == "__main__":
    print("\n======= PRIVATE API AUTOMATION STARTED =======")

    get_data()
    post_data()
    put_data()
    delete_data()

    print("======= COMPLETED SUCCESSFULLY =======\n")