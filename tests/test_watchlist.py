import pytest

from services.watchlist_service import (
    add_to_watchlist,
    AlreadyInWatchlistError,
)


def test_add_to_watchlist_returns_expected_payload():
    result = add_to_watchlist(user_id="user-1", film_id="film-2")

    assert result == {"user_id": "user-1", "film_id": "film-2"}


def test_add_to_watchlist_raises_for_duplicate_entry():
    with pytest.raises(AlreadyInWatchlistError):
        add_to_watchlist(user_id="user-1", film_id="film-1")
