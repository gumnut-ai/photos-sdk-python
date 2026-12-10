# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["MemberRemoveParams"]


class MemberRemoveParams(TypedDict, total=False):
    album_id: Required[str]
    """Album ID (with `album_` prefix)."""

    reset_link: bool
    """Also give the album link a new URL.

    People who already joined keep their access.
    """
