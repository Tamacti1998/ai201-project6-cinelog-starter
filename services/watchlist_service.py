from app import db
from models import Film


class FilmNotFoundError(Exception):
    """Raised when a film_id does not exist."""
    pass


class AlreadyInWatchlistError(Exception):
    """Raised when a film is already in the user's watchlist."""
    pass


class WatchlistEntry(db.Model):
    """Represents a film a user wants to watch later."""
    id = db.Column(db.String(36), primary_key=True, default=lambda: str(__import__('uuid').uuid4()))
    user_id = db.Column(db.String(36), nullable=False)
    film_id = db.Column(db.String(36), nullable=False)

    __table_args__ = (
        db.UniqueConstraint("user_id", "film_id", name="unique_user_film_watchlist"),
    )


def add_to_watchlist(user_id, film_id):
    """Add a film to a user's watchlist."""
    film = Film.query.get(film_id)
    if film is None:
        raise FilmNotFoundError(f"No film found with id '{film_id}'")

    existing = WatchlistEntry.query.filter_by(user_id=user_id, film_id=film_id).first()
    if existing is not None:
        raise AlreadyInWatchlistError(
            f"Film '{film_id}' is already in this user's watchlist"
        )

    entry = WatchlistEntry(user_id=user_id, film_id=film_id)
    db.session.add(entry)
    db.session.commit()
    return {"user_id": user_id, "film_id": film_id}
