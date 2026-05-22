"""
Tests for participant registration (signup) endpoint
"""


def test_signup_new_participant(client, reset_activities):
    """Test successfully signing up a new participant"""
    response = client.post(
        "/activities/Chess%20Club/signup?email=newemail@mergington.edu",
        params={"email": "newemail@mergington.edu"}
    )
    assert response.status_code == 200
    
    data = response.json()
    assert "message" in data
    assert "newemail@mergington.edu" in data["message"]
    assert "Chess Club" in data["message"]


def test_signup_updates_participants_list(client, reset_activities):
    """Test that signup actually adds participant to activity"""
    # Initial count
    initial_response = client.get("/activities")
    initial_count = len(initial_response.json()["Programming Class"]["participants"])
    
    # Sign up new participant
    client.post(
        "/activities/Programming%20Class/signup?email=newstudent@mergington.edu",
        params={"email": "newstudent@mergington.edu"}
    )
    
    # Check updated count
    updated_response = client.get("/activities")
    updated_count = len(updated_response.json()["Programming Class"]["participants"])
    assert updated_count == initial_count + 1
    assert "newstudent@mergington.edu" in updated_response.json()["Programming Class"]["participants"]


def test_signup_nonexistent_activity(client, reset_activities):
    """Test signup fails for non-existent activity"""
    response = client.post(
        "/activities/Nonexistent%20Club/signup?email=test@mergington.edu",
        params={"email": "test@mergington.edu"}
    )
    assert response.status_code == 404
    
    data = response.json()
    assert "detail" in data
    assert "not found" in data["detail"].lower()


def test_signup_duplicate_participant(client, reset_activities):
    """Test signup fails when participant already registered"""
    # michael@mergington.edu is already in Chess Club
    response = client.post(
        "/activities/Chess%20Club/signup?email=michael@mergington.edu",
        params={"email": "michael@mergington.edu"}
    )
    assert response.status_code == 400
    
    data = response.json()
    assert "detail" in data
    assert "already" in data["detail"].lower()
