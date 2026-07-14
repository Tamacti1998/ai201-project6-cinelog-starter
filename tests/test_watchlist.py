from services.watchlist_service import add_to_watchlist


def test_add_to_watchlist_returns_expected_payload():
    result = add_to_watchlist(user_id="user-1", film_id="film-1")

    assert result == {"user_id": "user-1", "film_id": "film-1"}
