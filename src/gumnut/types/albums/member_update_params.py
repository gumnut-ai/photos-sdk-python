# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal, Required, TypedDict

__all__ = ["MemberUpdateParams"]


class MemberUpdateParams(TypedDict, total=False):
    album_id: Required[str]
    """Album ID (with `album_` prefix)."""

    role_source: Required[Literal["link", "manual"]]
    """Where an album member's role comes from.

    link means the role follows the album link's settings: contributor while the
    link lets people add photos, otherwise viewer. manual means someone who manages
    the album's sharing set the role by hand.
    """

    role: Optional[Literal["viewer", "contributor", "collaborator"]]
    """A role on one album.

    viewer reads the album. contributor also adds photos and removes their own.
    collaborator also removes anyone's photos from the album and manages its
    sharing. None of them reaches the rest of the library.
    """
