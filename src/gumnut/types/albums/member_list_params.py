# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["MemberListParams"]


class MemberListParams(TypedDict, total=False):
    limit: int
    """Maximum members per page."""

    starting_after_id: Optional[str]
    """Continue after this membership ID from the previous page."""
