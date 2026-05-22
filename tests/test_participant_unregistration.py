"""
Tests for participant unregistration endpoint
"""


def test_unregister_existing_participant(client, reset_activities):
    """Test successfully unregistering an existing participant"""
    response = client.delete(
        "/activities/Chess%20Club/unregister?email=michael@mergington.edu",
        params={"email": "michael@mergington.edu"}
    )
    assert response.status_code == 200
    
    data = response.json()
    assert "message" in data
    assert "michael@mergington.edu" in data["message"]
    assert "Chess Club" in data["message"]


def test_unregister_removes_from_participants(client, reset_activities):
    """Test that unregister actually removes participant from activity"""
    # Initial count
    initial_response = client.get("/activities")
    initial_count = len(initial_response.json()["Drama Club"]["participants"])
    
    # Unregister a participant
    client.delete(
        "/activities/Drama%20Club/unregister?email=lucas@mergington.edu",
        params={"email": "lucas@mergington.edu"}
    )
    
    # Check updated count
    updated_response = client.get("/activities")
    updated_count = len(updated_response.json()["Drama Club"]["participants"])
    assert updated_count == initial_count - 1
    assert "lucas@mergington.edu" not in updated_response.json()["Drama Club"]["participants"]


def test_unregister_nonexistent_activity(client, reset_activities):
    """Test unregister fails for non-existent activity"""
    response = client.delete(
        "/activities/Nonexistent%20Club/unregister?email=test@mergington.edu",
        params={"email": "test@mergington.edu"}
    )
    assert response.status_code == 404
    
    data = response.json()
    assert "detail" in data
    assert "not found" in data["detail"].lower()


def test_unregister_non_registered_participant(client, reset_activities):
    """Test unregister fails when participant not registered"""
    response = client.delete(
        "/activities/Chess%20Club/unregister?email=notregistered@mergington.edu",
        params={"email": "notregistered@mergington.edu"}
    )
    assert response.status_code == 400
    
    data = response.json()
    assert "detail" in data
    assert "not registered" in data["detail"].lower()
