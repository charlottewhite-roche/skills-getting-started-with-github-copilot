"""
Tests for root endpoint
"""


def test_root_redirect(client):
    """Test that root redirects to /static/index.html"""
    response = client.get("/", follow_redirects=False)
    assert response.status_code == 307
    assert "/static/index.html" in response.headers.get("location", "")


def test_root_redirect_followed(client):
    """Test that root can be followed to /static/index.html"""
    response = client.get("/", follow_redirects=True)
    assert response.status_code == 200
