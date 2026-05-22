"""
Tests for activities retrieval endpoint
"""


def test_get_all_activities(client, reset_activities):
    """Test retrieving all activities"""
    response = client.get("/activities")
    assert response.status_code == 200
    
    data = response.json()
    assert isinstance(data, dict)
    assert len(data) > 0


def test_get_activities_returns_required_fields(client, reset_activities):
    """Test that activities include required fields"""
    response = client.get("/activities")
    data = response.json()
    
    # Check first activity has all required fields
    first_activity = list(data.values())[0]
    assert "description" in first_activity
    assert "schedule" in first_activity
    assert "max_participants" in first_activity
    assert "participants" in first_activity


def test_get_activities_participants_list(client, reset_activities):
    """Test that activities include participant list"""
    response = client.get("/activities")
    data = response.json()
    
    # Chess Club should have 2 initial participants
    assert "Chess Club" in data
    assert len(data["Chess Club"]["participants"]) == 2
    assert "michael@mergington.edu" in data["Chess Club"]["participants"]
    assert "daniel@mergington.edu" in data["Chess Club"]["participants"]
