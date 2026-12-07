def test_unregister_removes_only_selected_participant(client, activity):
    # Act
    response = client.delete(
        "/activities/Test%20Activity/signup",
        params={"email": "first+tag@example.org"},
    )
    listing = client.get("/activities")

    # Assert
    assert response.status_code == 200
    assert response.json() == {
        "message": "Unregistered first+tag@example.org from Test Activity"
    }
    assert activity["participants"] == ["other@example.org"]
    assert listing.json()["Test Activity"]["participants"] == ["other@example.org"]


def test_unknown_activity_returns_not_found(client, activity):
    # Act
    response = client.delete(
        "/activities/Unknown/signup", params={"email": "first+tag@example.org"}
    )

    # Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "Activity not found"}
    assert activity["participants"] == ["first+tag@example.org", "other@example.org"]


def test_unknown_participant_returns_not_found(client, activity):
    # Act
    response = client.delete(
        "/activities/Test%20Activity/signup", params={"email": "missing@example.org"}
    )

    # Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "Student is not signed up for this activity"}
    assert activity["participants"] == ["first+tag@example.org", "other@example.org"]


def test_unregister_requires_email(client, activity):
    # Act
    response = client.delete("/activities/Test%20Activity/signup")

    # Assert
    assert response.status_code == 422
    assert activity["participants"] == ["first+tag@example.org", "other@example.org"]
