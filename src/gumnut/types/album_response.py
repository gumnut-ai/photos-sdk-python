# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from typing import Dict, Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .shared.asset_variant import AssetVariant

__all__ = ["AlbumResponse"]


class AlbumResponse(BaseModel):
    """Represents a collection of assets organized by the user."""

    id: str
    """Unique album identifier with 'album\\__' prefix"""

    asset_count: int
    """Number of live assets in this album. Excludes assets in trash."""

    created_at: datetime
    """When this album was created"""

    name: str
    """Display name of the album.

    Names supplied as text on create or update are trimmed and must not be blank.
    """

    role: Literal["owner", "collaborator", "contributor", "viewer"]
    """The caller's role in this album.

    For a library member it is at least their library role. In the Gumnut app, when
    listing or fetching albums, a role they hold on this album alone can raise it.
    """

    updated_at: datetime
    """When this album was last updated"""

    album_cover_asset_id: Optional[str] = None
    """ID of the asset displayed as the album cover.

    May be a server-selected default when the album has no explicit cover set, or
    null when the album has no live assets.
    """

    asset_urls: Optional[Dict[str, AssetVariant]] = None
    """Asset variants for the album cover: 'thumbnail'"""

    description: Optional[str] = None
    """Optional description text for the album"""

    end_date: Optional[datetime] = None
    """The newest asset date (local_datetime) in the album, or null if empty"""

    start_date: Optional[datetime] = None
    """The oldest asset date (local_datetime) in the album, or null if empty"""

    trashed_at: Optional[datetime] = None
    """When this album was moved to trash (ISO 8601, UTC).

    `null` for live albums. Albums in trash are excluded from default list results,
    keep their assets, and are permanently deleted after the configured retention
    window.
    """
