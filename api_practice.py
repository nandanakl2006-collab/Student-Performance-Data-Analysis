from pathlib import Path

import requests
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url, timeout=15)
    response.raise_for_status()

    users = response.json()

    if not isinstance(users, list):
        raise ValueError("Unexpected API response")

    records = []

    for user in users:
        records.append({
            "ID": user["id"],
            "Name": user["name"],
            "Email": user["email"],
            "City": user["address"]["city"]
        })

    df = pd.DataFrame(records)

    print("\n===== REST API DATA =====")
    print(df)

    df.to_csv(BASE_DIR / "api_users.csv", index=False)

    print("\nAPI data saved successfully!")

except (requests.RequestException, ValueError, KeyError, TypeError) as error:
    print("API processing failed:", error)
