from flask import Blueprint, jsonify
from services.watchlist_service import add_to_watchlist

watchlist_bp = Blueprint("watchlist", __name__)


@watchlist_bp.route("/<user_id>/add", methods=["POST"])
def add_film(user_id):
    """Add a film to a user's watchlist."""
    payload = add_to_watchlist(user_id=user_id, film_id="film-1")
    return jsonify(payload)
