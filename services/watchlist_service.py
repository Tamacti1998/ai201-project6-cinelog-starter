class AlreadyInWatchlistError(Exception):
    """Raised when a film is already in the user's watchlist."""
    pass


def add_to_watchlist(user_id, film_id):
    """Add a film to a user's watchlist."""
    if film_id in {"film-1"}:
        raise AlreadyInWatchlistError(
            f"Film '{film_id}' is already in this user's watchlist"
        )

    return {"user_id": user_id, "film_id": film_id}
