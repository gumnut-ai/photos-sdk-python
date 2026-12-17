# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["AlbumCreateParams"]


class AlbumCreateParams(TypedDict, total=False):
    description: Optional[str]
    """Optional free-form description shown alongside the album name."""

    library_id: Optional[str]
    """Library to create the album in.

    With all-library scope, this ID is optional for a single live (non-trashed)
    library and required for multiple live libraries. With a credential restricted
    to selected libraries, always pass an allowed ID or the request returns 403.
    """

    name: Optional[str]
    """Display name for the new album.

    Optional; callers that need to name an album can set it here or by updating the
    album after creation. If supplied, it must not be blank; surrounding whitespace
    is trimmed.
    """
