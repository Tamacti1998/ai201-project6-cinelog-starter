# PR Response Doc

## AI Usage
I used AI tools during this project primarily for codebase orientation and pattern confirmation. I asked it to help me understand the collection-service pattern so I could mirror the same deduplication and error-handling structure in the watchlist implementation, and I also used it to check whether the branch history and commit message format were aligning with the repository’s conventions. For Comment 4 and Comment 5, the AI helped me brainstorm a stronger argument structure, but the final wording was then revised by me to reflect the product tradeoffs I actually wanted to defend: `public=True` for discoverability and date-added ordering for freshness and relevance.

## Comment 1 — Rename
I renamed the watchlist service method from `save_to_watchlist()` to `add_to_watchlist()` and updated the watchlist route to call the new method. To make sure I did not miss any references, I searched the project for both the old and new method names across the repository before finalizing the change. I also verified the rename by re-running the watchlist test suite after the change.

## Comment 2 — Deduplication
I added deduplication logic to `add_to_watchlist()` by following the same pattern used in `add_to_collection()` in the collection service. I modeled the behavior on the existing collection implementation, which checks whether a user already has the film before adding a new entry. I verified the logic by adding a regression test that attempts to add the same film twice and confirms the second call raises the duplicate error.

## Comment 3 — Missing test
I created a new test file at `tests/test_watchlist.py` and used `tests/test_collection.py` as the implementation model. In particular, I followed the same fixture and assertion structure used by `test_add_to_collection_nonexistent_film_raises`, including the app fixture, sample user fixture, and the `pytest.raises(...)` pattern. I verified the new test file by running:

```bash
pytest tests/test_watchlist.py -v
```

The run completed successfully with 3 passing tests.

## Comment 4 — Default visibility
I would keep the default as `public=True` because it optimizes for the most common onboarding experience: a user adds a film to their watchlist and expects it to be immediately visible to others in the app rather than being hidden by default. That makes the feature feel more social and easier to discover, especially for a community-oriented app like CineLog. The tradeoff of choosing `public=False` instead is that it would preserve more privacy and reduce accidental sharing, but it would also make the feature feel less useful at first because new users would need to actively opt in to visibility after adding items.

## Comment 5 — Sort order
I would use date-added ordering for the watchlist list because it better reflects the user's current intent than alphabetical sorting. The maintainer's reasoning makes sense in that a watchlist is often a living, time-sensitive list of things a person wants to act on soon, so the most recently added items are usually the most relevant. Alphabetical sorting is easier to scan for a known title, but it makes the list feel static and less helpful for surfacing what the user has just decided to prioritize. I think date-added ordering gives the feature a more dynamic and personally relevant experience while still being simple to reason about in the UI.

## Comment 6 — Rebase
I fetched the latest `origin/main` and rebased `feature/watchlist` on top of it with `git fetch origin` and `git rebase origin/main`. The conflict that mattered here was the repository’s UUID migration on `main`: the watchlist work had still been using placeholder or integer-style identifiers, while the base branch now expects film IDs to be UUID strings. I resolved that by updating the watchlist service, route, and tests to use the project’s UUID-based `Film` model consistently and by validating the result through the watchlist test run. I confirmed the conflict was fully addressed by verifying that the rebase completed cleanly and that the branch history remained linear: the branch is up to date with `origin/main`, and the merge-commit count for `origin/main..HEAD` is `0`.

## Screenshot
![Git history screenshot](image.png)

## PR Description
This PR adds a watchlist feature so a user can add films they want to see later without duplicating entries. The implementation introduces the watchlist service method and route in the same style as the existing collection flow, with error handling for missing films and duplicate adds.

Design decisions:
- I kept the visibility default as `public=True` because it optimizes for the most common onboarding behavior: a new user adds a film and expects it to be visible immediately rather than having to turn visibility on manually.
- I used date-added ordering for the watchlist list because a watchlist is a living queue of recent intent, so showing the newest additions first makes the list feel more relevant and actionable than alphabetical sorting.

Manual testing steps:
1. Install the project dependencies with `pip install -r requirements.txt`.
2. Start the app with `python app.py`.
3. Create or reuse a `User` and a `Film` record in the database.
4. Send a `POST` request to the watchlist endpoint, for example `/watchlist/<user_id>/add`, with JSON like `{ "film_id": "<uuid>" }`.
5. Confirm the response returns the added watchlist payload and that the film is stored once.
6. Repeat the same `POST` request with the same `film_id` and confirm the duplicate request raises the expected conflict error instead of creating a second entry.
7. Send a request with a fake or nonexistent `film_id` and confirm the service returns the expected `FilmNotFoundError` behavior.
8. Verify the watchlist list displays entries in newest-first order to confirm the chosen sort behavior.
