# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from typing import Optional
from typing_extensions import Literal

from ..._models import BaseModel
from .album_membership_response import AlbumMembershipResponse

__all__ = ["AlbumLinkJoinResponse"]


class AlbumLinkJoinResponse(BaseModel):
    membership: Optional[AlbumMembershipResponse] = None
    """
    The caller's active album membership; null when the caller owns the library or
    is a library Collaborator, whose role a link can't raise.
    """

    outcome: Literal["joined", "already_member"]
    """Whether this request admitted the caller or returned unchanged access."""
