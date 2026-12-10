# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from typing import List

from ..._models import BaseModel
from .album_member_response import AlbumMemberResponse

__all__ = ["AlbumMemberPage"]


class AlbumMemberPage(BaseModel):
    data: List[AlbumMemberResponse]
    """Active album members, most recently joined first.

    The library's owner and library members without an album membership aren't
    listed.
    """

    has_more: bool
    """Whether another page exists. Pass the last item's ID as `starting_after_id`."""
