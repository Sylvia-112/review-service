import requests

BASE_URL = "http://127.0.0.1:5000"

# Create review
response = requests.post(
    f"{BASE_URL}/reviews",
    json={
        "item_type": "activity",
        "item_id": "climb_at_red_rocks",
        "rating": 5,
        "review_text": "Super fun!",
        "would_do_again": True
    }
)

print("POST response:", response.json())

# Get reviews
response = requests.get(f"{BASE_URL}/reviews/activity/climb_at_red_rocks")
print("GET reviews:", response.json())

# Get summary
response = requests.get(f"{BASE_URL}/reviews/activity/climb_at_red_rocks/summary")
print("GET summary:", response.json())