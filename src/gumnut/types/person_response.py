# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from typing import Dict, Optional
from datetime import date, datetime

from .._models import BaseModel
from .shared.asset_variant import AssetVariant
from .cluster_metrics_response import ClusterMetricsResponse

__all__ = ["PersonResponse"]


class PersonResponse(BaseModel):
    """Represents a person identified through face clustering and recognition."""

    id: str
    """Unique person identifier with 'person\\__' prefix"""

    created_at: datetime
    """When this person record was created"""

    is_favorite: Optional[bool] = None
    """Whether this person is marked as a favorite.

    Null for a caller who reaches it only through a shared album (in the Gumnut app,
    a `guest` library).
    """

    is_hidden: bool
    """Whether this person should be hidden from the UI.

    Hidden people are never returned to a caller who reaches it only through a
    shared album (in the Gumnut app, a `guest` library).
    """

    updated_at: datetime
    """When this person record was last updated"""

    asset_count: Optional[int] = None
    """
    Number of unique photos this person appears in, by a face or a body linked to
    them, or null if not computed
    """

    asset_urls: Optional[Dict[str, AssetVariant]] = None
    """Asset variants from this person's thumbnail face.

    May be null when embedded in an AssetResponse; use /api/people endpoints for
    full person data.
    """

    birth_date: Optional[date] = None
    """Optional birth date of this person"""

    cluster_metrics: Optional[ClusterMetricsResponse] = None
    """
    Cohesion metrics for a Person's face cluster — surfaced via
    `include=cluster_metrics` on the people endpoints. These describe how tight the
    cluster is in embedding space (lower = more cohesive).
    """

    name: Optional[str] = None
    """Name assigned to this person, or null when unnamed.

    Names supplied as text on create or update are trimmed and must not be blank.
    """

    thumbnail_face_id: Optional[str] = None
    """ID of the face resource used as this person's thumbnail.

    For a caller who reaches it only through a shared album (in the Gumnut app, a
    `guest` library), null unless that face is on a photo in the album being listed.
    """
