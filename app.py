# Import Flask class to create the web server
# Import request to access incoming HTTP request data
# Import jsonify to convert Python dictionaries into JSON responses
from flask import Flask, request, jsonify

# Import built-in JSON library to read / write JSON files
import json

# Import os to check files exist
import os

# Create a Flask application object
# __name__ tells Flask where file is located; app represents web server
app = Flask(__name__)

# Create constant to store reviews; Will access file later when string is used as path when calling open()
DATA_FILE = "reviews.json"


def load_reviews():
    """
    Helper function that opens JSON file and converts JSON to Python dictionary
    """
    # Return empty dictionary if file does not exist
    if not os.path.exists(DATA_FILE):
        return {}

    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_reviews(data):
    """
    Helper function that converts Python dictionary to JSON file
    """
    # Add indent for readability
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)


@app.route("/reviews", methods=["POST"])
def create_review():
    """
    Runs when POST /reviews is called
    """
    # Flask reads from HTTP request body sent by client
    data = request.get_json()

    if not isinstance(data, dict):
        return jsonify({"status": "error", "message": "JSON body required"}), 400

    # Define requirements that must exist in HTTP request
    # Return error message with status code for bad request if any required field is missing
    required_fields = ["item_type", "item_id", "rating", "would_do_again"]
    for field in required_fields:
        if field not in data:
            # In Flask, can return (response_body, status_code)
            return jsonify({"status": "error", "message": f"{field} required"}), 400

    # Ensure rating is between 1 and 5; otherwise, return error message with status code 400
    if not isinstance(data["rating"], int) or not (1 <= data["rating"] <= 5):
        return jsonify({"status": "error", "message": "rating must be an integer 1-5"}), 400

    # Ensure valid boolean value and not string
    if not isinstance(data["would_do_again"], bool):
        return jsonify({"status": "error", "message": "would_do_again must be boolean"}), 400

    # Create unique key with item type and id, e.g. activity:hike or restaurant:sushi101
    key = f"{data['item_type']}:{data['item_id']}"

    # Load existing reviews from file
    reviews = load_reviews()

    # If no reviews exist yet for the item, create and empty list
    if key not in reviews:
        reviews[key] = []

    # Add a new review to list; reviews[key] is the list of review dictionaries for specific item
    # .get() is used for optional field; returns none if review_text is missing rather than crash
    reviews[key].append({
        "rating": data["rating"],
        "review_text": data.get("review_text"),
        "would_do_again": data["would_do_again"]
    })

    # Save updated dictionary back to file
    save_reviews(reviews)

    # Return successful JSON
    return jsonify({"status": "ok"})


# Decorator that registers function below as handler for URL and method
# When Flask receives a GET request for /reviews/activity/hike, for example, it calls get_reviews()
# And passes in those URL parts
@app.route("/reviews/<item_type>/<item_id>", methods=["GET"])
def get_reviews(item_type, item_id):
    """
    Parameters come from URL
    """
    # Rebuild keys
    key = f"{item_type}:{item_id}"

    # Load reviews
    reviews = load_reviews()

    # Return status code 404 if review does not exist
    if key not in reviews:
        return jsonify({"status": "not_found"}), 404

    # Return list of reviews for specified key
    return jsonify({"status": "ok", "reviews": reviews[key]})


# Derived endpoint: Returns computed data based on stored data
@app.route("/reviews/<item_type>/<item_id>/summary", methods=["GET"])
def get_summary(item_type, item_id):
    """
    Returns summary analytics derived from stored reviews
    """
    key = f"{item_type}:{item_id}"
    reviews = load_reviews()

    # Address case where no reviews exist for an item yet
    if key not in reviews or len(reviews[key]) == 0:
        return jsonify({
            "status": "ok",
            "review_count": 0,
            "average_rating": None,
            "would_do_again_percent": None
        })

    # Count number of reviews per item
    review_list = reviews[key]
    review_count = len(review_list)

    # Generator expression: For each item in review_list, temporarily call it r and take r["rating"]; r is loop variable
    avg_rating = sum(r["rating"] for r in review_list) / review_count

    # count how many reviews contained True
    would_do_again_count = sum(1 for r in review_list if r["would_do_again"])

    # Calculate percentage of users wanting to repeat the meal, purchase, or activity
    percent = (would_do_again_count / review_count) * 100

    # Return JSON
    # Round to 2 decimal places
    return jsonify({
        "status": "ok",
        "review_count": review_count,
        "average_rating": round(avg_rating, 2),
        "would_do_again_percent": round(percent, 2)
    })


if __name__ == "__main__":
    app.run(debug=True)
