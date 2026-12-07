def test_root_redirects_to_static_index(client):
    # Act
    response = client.get("/", follow_redirects=False)

    # Assert
    assert response.status_code == 307
    assert response.headers["location"] == "/static/index.html"


def test_get_activities_returns_activity_details(client, activity):
    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    assert response.json() == {"Test Activity": activity}


def test_signup_adds_participant_to_listing(client):
    # Arrange
    email = "new+tag@example.org"

    # Act
    response = client.post(
        "/activities/Test%20Activity/signup", params={"email": email}
    )
    listing = client.get("/activities")

    # Assert
    assert response.status_code == 200
    assert response.json() == {"message": f"Signed up {email} for Test Activity"}
    assert listing.json()["Test Activity"]["participants"] == [
        "first+tag@example.org", "other@example.org", email
    ]


def test_duplicate_signup_does_not_change_participants(client, activity):
    # Act
    response = client.post(
        "/activities/Test%20Activity/signup",
        params={"email": "first+tag@example.org"},
    )

    # Assert
    assert response.status_code == 400
    assert response.json() == {"detail": "Student is already signed up for this activity"}
    assert activity["participants"] == ["first+tag@example.org", "other@example.org"]


def test_signup_for_unknown_activity_does_not_change_participants(client, activity):
    # Act
    response = client.post(
        "/activities/Unknown/signup", params={"email": "new@example.org"}
    )

    # Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "Activity not found"}
    assert activity["participants"] == ["first+tag@example.org", "other@example.org"]


def test_signup_requires_email(client, activity):
    # Act
    response = client.post("/activities/Test%20Activity/signup")

    # Assert
    assert response.status_code == 422
    assert activity["participants"] == ["first+tag@example.org", "other@example.org"]
