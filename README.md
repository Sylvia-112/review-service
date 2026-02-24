# Review Service Microservice

## Overview
The Review Service Microservice stores and retrieves user reviews for various items, such as activities, restaurants, and purchases.

The service:
- Stores multiple reviews per item
- Returns stored reviews
- Provides summary analytics including:
  - Average rating
  - Review count
  - Percentage of "would do again" responses

The service communicates via a REST API and exchanges JSON data over HTTP

> **Note:** `item_id` is defined by the client program and should be a stable identifier made from the item name, for example, a slug made from the item name. The microservice does not create or validate items; it stores reviews for any `item_type + item_id` provided.

___

## Communication Contract

### Base URL
```
http://127.0.0.1:5000
```
___

# How to REQUEST data

The microservice exposes the following endpoints.

___

## 1. Create a Review

**POST /reviews**

### Required JSON body parameters
- `item_type` (string)
- `item_id` (string)
- `rating` (integer 1-5)
- `would_do_again` (boolean)

### Optional parameter
- `review_text` (string)

### Example Request (Python)

```python
import requests

BASE_URL = "http://127.0.0.1:5000"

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

print(response.json())
```

___

## 2. Retrieve Stored Reviews

**GET /reviews/<item_type>/<item_id>**

### Example
```python
response = requests.get(
    f"{BASE_URL}/reviews/activity/climb_at_red_rocks"
)

print(response.json())
```

___

## 3. Retrieve Summary Analytics
**GET /reviews/<item_type>/<item_id>/summary**

### Example

```python
response = requests.get(
    f"{BASE_URL}/reviews/activity/climb_at_red_rocks/summary"
)

print(response.json())
```

___

# How to RECEIVE Data
All responses are returned in JSON format.

___

## Example: Successful Create Response
```json
{
  "status": "ok"
}
```

___

## Example: Retrieve Reviews Response

```json
{
  "status": "ok",
  "reviews": [
    {
      "rating": 5,
      "review_text": "Super fun!",
      "would_do_again": true
    }
  ]
}
```

___

## Example: Summary Response

```json
{
  "status": "ok",
  "review_count": 1,
  "average_rating": 5.0,
  "would_do_again_percent": 100.0
}
```

___

# UML Sequence Diagram

![UML Diagram](uml-sequence-diagram.png)

This diagram shows: 
- The test program sends HTTP requests
- The microservice processes them
- The microservice reads from and writes to `reviews.json`
- The microservice returns JSON responses

___

# How to Run the Microservice

### 1. Activate virtual environment

```
source venv/bin/activate
```

### 2. Start the service
```
python app.py
```

### 3. Run the test program
```
python test_client.py
```
