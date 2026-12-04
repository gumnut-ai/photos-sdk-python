# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, TypedDict

from .._types import SequenceNotStr

__all__ = ["AlbumAssetListParams"]


class AlbumAssetListParams(TypedDict, total=False):
    album_id: Optional[str]
    """Return only link records for this album ID.

    Equivalent to 'list the assets in this album', but returns lightweight link
    records; listing assets with `album_id` returns the asset metadata directly.
    """

    asset_id: Optional[str]
    """Return only link records for this asset ID.

    Equivalent to 'which albums contain this asset', but returns link records;
    listing albums with `asset_id` returns the album metadata directly.
    """

    asset_state: Literal["live", "all"]
    """
    Which link records to return by their asset's trash state: `live` (default)
    leaves out assets in trash, and `all` also returns link records of assets in
    trash. Link records of albums in trash are never returned.
    """

    ids: Optional[SequenceNotStr[str]]
    """Look up specific album-asset link records by ID (max 200).

    The ID has the `album_asset_` prefix. Accepts multiple `ids=` query params or a
    single comma-delimited value (e.g., `ids=album_asset_1,album_asset_2`).
    """

    library_id: Optional[str]
    """Library to list from.

    Optional if the user has a single live (non-trashed) library; required when they
    have multiple.
    """

    limit: int
    """Maximum number of link records per page (1–200). Defaults to 20."""

    starting_after_id: Optional[str]
    """Cursor for pagination.

    Pass the `id` of the last album-asset in the previous response's `data` to fetch
    the next page. Omit for the first page.
    """
