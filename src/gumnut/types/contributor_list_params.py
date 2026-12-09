# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["ContributorListParams"]


class ContributorListParams(TypedDict, total=False):
    album_id: Optional[str]
    """
    List only the contributors of assets in this album — the album's `album_` ID —
    and count only those assets.
    """

    library_id: Optional[str]
    """Library whose contributors to list.

    Optional if the user has a single live (non-trashed) library; required when they
    have multiple.
    """

    limit: int
    """Maximum number of contributors to return per page (1–200). Defaults to 20."""

    starting_after_id: Optional[str]
    """Cursor for pagination.

    Pass the `id` of the last contributor in the previous response's `data` to fetch
    the next page. Repeat the same `library_id` and `album_id`. Omit for the first
    page.
    """
