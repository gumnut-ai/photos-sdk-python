# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel
from .album_link_settings import AlbumLinkSettings

__all__ = ["AlbumLinkResponse"]


class AlbumLinkResponse(BaseModel):
    settings: Optional[AlbumLinkSettings] = None
    """The link's settings, or null unless the caller manages the album's sharing."""

    url: str
    """Complete browser link to the album; its fragment contains a bearer secret."""
