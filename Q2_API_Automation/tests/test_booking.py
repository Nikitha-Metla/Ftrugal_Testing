import requests

BASE_URL = "https://restful-booker.herokuapp.com"
AUTH_URL = f"{BASE_URL}/auth"
BOOKING_URL = f"{BASE_URL}/booking"
AUTH_CREDENTIALS = {"username": "admin", "password": "password123"}

BOOKING_PAYLOAD = {
    "firstname": "Nikitha",
    "lastname": "Metla",
    "totalprice": 450,
    "depositpaid": True,
    "bookingdates": {
        "checkin": "2026-12-10",
        "checkout": "2026-12-15"
    },
    "additionalneeds": "Breakfast"
}


def get_token():
    response = requests.post(AUTH_URL, json=AUTH_CREDENTIALS, timeout=20)
    assert response.status_code == 200, response.text
    token = response.json().get("token")
    assert token, "Auth response did not contain a token"
    return token


def create_booking():
    response = requests.post(BOOKING_URL, json=BOOKING_PAYLOAD, timeout=20)
    assert response.status_code == 200, response.text
    body = response.json()
    booking_id = body.get("bookingid")
    assert booking_id is not None
    assert body["booking"]["firstname"] == BOOKING_PAYLOAD["firstname"]
    return booking_id


def test_booking_happy_path_chain():
    """POST auth -> POST booking -> GET -> PUT -> DELETE."""
    token = get_token()

    create_response = requests.post(
        BOOKING_URL, json=BOOKING_PAYLOAD, timeout=20
    )
    assert create_response.status_code == 200, create_response.text
    created = create_response.json()
    booking_id = created["bookingid"]
    assert created["booking"]["firstname"] == "Nikitha"

    read_response = requests.get(f"{BOOKING_URL}/{booking_id}", timeout=20)
    assert read_response.status_code == 200, read_response.text
    assert read_response.json()["lastname"] == "Metla"

    updated_payload = dict(BOOKING_PAYLOAD)
    updated_payload["additionalneeds"] = "Breakfast and airport pickup"
    update_response = requests.put(
        f"{BOOKING_URL}/{booking_id}",
        json=updated_payload,
        headers={"Cookie": f"token={token}", "Accept": "application/json"},
        timeout=20,
    )
    assert update_response.status_code == 200, update_response.text
    assert update_response.json()["additionalneeds"] == (
        "Breakfast and airport pickup"
    )

    delete_response = requests.delete(
        f"{BOOKING_URL}/{booking_id}",
        headers={"Cookie": f"token={token}"},
        timeout=20,
    )
    assert delete_response.status_code == 201, delete_response.text

    deleted_read = requests.get(f"{BOOKING_URL}/{booking_id}", timeout=20)
    assert deleted_read.status_code == 404


def test_negative_api_cases():
    """Check update without token, missing ID, and read after deletion."""
    booking_id = create_booking()

    # (i) Update without authentication token.
    no_token_response = requests.put(
        f"{BOOKING_URL}/{booking_id}",
        json=BOOKING_PAYLOAD,
        headers={"Accept": "application/json"},
        timeout=20,
    )
    assert no_token_response.status_code == 403

    # (ii) Fetch an ID that should not exist.
    missing_response = requests.get(
        f"{BOOKING_URL}/999999999", timeout=20
    )
    assert missing_response.status_code == 404

    # (iii) Delete the created booking, then fetch it again.
    token = get_token()
    delete_response = requests.delete(
        f"{BOOKING_URL}/{booking_id}",
        headers={"Cookie": f"token={token}"},
        timeout=20,
    )
    assert delete_response.status_code == 201, delete_response.text

    deleted_response = requests.get(
        f"{BOOKING_URL}/{booking_id}", timeout=20
    )
    assert deleted_response.status_code == 404
