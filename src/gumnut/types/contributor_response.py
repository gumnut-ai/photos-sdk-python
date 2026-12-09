# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from typing import Optional

from .._models import BaseModel

__all__ = ["ContributorResponse"]


class ContributorResponse(BaseModel):
    """A user who uploaded assets, with the number of those assets counted."""

    id: str
    """User identifier"""

    asset_count: int
    """
    Live (untrashed) assets this user uploaded: in the album when `album_id` is
    given, otherwise in the library.
    """

    display_name: Optional[str] = None
    """Public display name, when available"""
