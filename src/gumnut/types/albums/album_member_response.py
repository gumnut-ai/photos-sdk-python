# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel
from ..shared.user_summary import UserSummary

__all__ = ["AlbumMemberResponse"]


class AlbumMemberResponse(BaseModel):
    id: str
    """Stable album membership identifier."""

    album_id: str
    """Album this membership belongs to."""

    asset_count: int
    """Live (untrashed) photos and videos this member added to the album."""

    library_role: Optional[Literal["viewer", "collaborator"]] = None
    """Non-owner library permissions.

    viewer reads library content. collaborator also edits and organizes content,
    including trash and restore. Neither administers members or permanently deletes
    photos or albums.
    """

    role: Literal["viewer", "contributor", "collaborator"]
    """
    The member's current album role, read from the link's settings when
    `role_source` is `link`.
    """

    role_source: Literal["link", "manual"]
    """Where an album member's role comes from.

    link means the role follows the album link's settings: contributor while the
    link lets people add photos, otherwise viewer. manual means someone who manages
    the album's sharing set the role by hand.
    """

    user: UserSummary
    """Member account summary."""
