# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, TypedDict

from .._types import SequenceNotStr

__all__ = ["AlbumListParams"]


class AlbumListParams(TypedDict, total=False):
    asset_id: Optional[str]
    """Return only albums that contain this asset.

    Useful for answering 'which albums is this photo in?'.
    """

    ids: Optional[SequenceNotStr[str]]
    """Look up specific albums by ID (max 200; each ID has the `album_` prefix).

    Accepts multiple `ids=` query params or a single comma-delimited value (e.g.,
    `ids=album_1,album_2`).
    """

    library_id: Optional[str]
    """Library to list albums from.

    With all-library scope, this ID is optional for a single live (non-trashed)
    library and required for multiple live libraries. With a credential restricted
    to selected libraries, always pass an allowed ID or the request returns 403.
    """

    limit: int
    """Maximum number of albums to return per page (1–200). Defaults to 20."""

    name: Optional[str]
    """Filter by name using case-insensitive substring matching.

    Surrounding whitespace is trimmed; blank values apply no name filter. Characters
    such as `%` and `_` are matched literally.
    """

    order: Optional[Literal["asc", "desc"]]
    """Sort direction.

    Defaults to `asc` when `sort=name`, otherwise to `desc` (most recent first). The
    album ID tie-breaker uses the same direction.
    """

    sort: Optional[Literal["created_at", "last_modified", "end_date", "name"]]
    """
    What to sort by: `created_at`, `last_modified` (when assets were last added or
    removed, or the name, description or cover changed), `end_date` (the album's
    newest asset date, or its creation date if it has none), or `name`
    (alphabetical, locale-aware). Defaults to `created_at`, or to trash time with
    `state=trashed`.
    """

    starting_after_id: Optional[str]
    """Cursor for pagination.

    Pass the `id` of the last album in the previous response's `data` to fetch the
    next page. Omit for the first page.
    """

    state: Literal["live", "trashed", "all"]
    """
    Which albums to return: `live` (default; excludes albums in trash), `trashed`
    (only albums in trash, most recently trashed first by default), or `all` (both).
    """
