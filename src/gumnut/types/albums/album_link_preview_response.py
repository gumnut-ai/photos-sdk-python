# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel
from ..album_response import AlbumResponse
from ..shared.user_summary import UserSummary

__all__ = ["AlbumLinkPreviewResponse", "Library"]


class Library(BaseModel):
    """The album's library, without content or storage details."""

    id: str
    """Library identifier."""

    name: str
    """Library name."""

    owner: UserSummary
    """Owning account summary."""


class AlbumLinkPreviewResponse(BaseModel):
    album: AlbumResponse
    """The album the link opens."""

    current_role: Optional[Literal["viewer", "contributor", "collaborator", "owner"]] = None
    """
    A person's role inside one album: the higher of their library role and their
    album role. owner is the library's owner.
    """

    library: Library
    """The album's library, without content or storage details."""

    offered_role: Literal["viewer", "contributor", "collaborator"]
    """
    Album role the caller would have after joining now: usually contributor while
    the link lets people add photos, otherwise viewer. A former member whose role
    was lowered by hand keeps that role, and an existing member keeps their current
    album role. For the library's owner and its Collaborators, joining changes
    nothing; see current_role.
    """
