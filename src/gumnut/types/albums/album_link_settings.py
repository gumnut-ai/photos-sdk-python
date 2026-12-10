# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from ..._models import BaseModel

__all__ = ["AlbumLinkSettings"]


class AlbumLinkSettings(BaseModel):
    add_photos_enabled: bool
    """Whether people who joined through the link may add photos.

    It applies to everyone whose role follows the link.
    """

    expires_at: Optional[datetime] = None
    """When the link stops working, or null for no expiry."""

    link_enabled: bool
    """Whether the link is on. Turning it off and on keeps the same URL."""
