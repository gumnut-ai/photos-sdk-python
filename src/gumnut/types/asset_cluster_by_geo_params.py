# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable, Optional
from datetime import datetime
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._types import SequenceNotStr
from .._utils import PropertyInfo

__all__ = ["AssetClusterByGeoParams"]


class AssetClusterByGeoParams(TypedDict, total=False):
    bbox: Required[str]
    """
    Bounding-box (map viewport) location filter: four comma-separated decimal-degree
    numbers `min_longitude,min_latitude,max_longitude,max_latitude`
    (west,south,east,north), e.g. `-77.1,38.9,-77.0,39.0`. A box whose
    `min_longitude` exceeds `max_longitude` crosses the antimeridian: it selects the
    band running east from `min_longitude` over ±180° to `max_longitude`, so there
    is no need to split it client-side. Longitude order is therefore significant —
    transposed corners read as a crossing viewport, not as an error. A viewport 360°
    or wider must be sent as the full range `-180,...,180,...`, which the wrapped
    form cannot express.
    """

    cell_size: Required[float]
    """Grid cell edge in decimal degrees — the clustering granularity.

    Larger values give coarser clusters; the client maps map-zoom to `cell_size`.
    Must be at least 0.0001 (~11 m).
    """

    album_filter: Literal["all", "in_album", "not_in_album"]
    """
    Filter by album membership in general, rather than by membership of one specific
    album. This filter is independent of `album_id`, but combining `not_in_album`
    with `album_id` is contradictory and returns 422. Defaults to `all`.
    """

    album_id: Optional[str]
    """Return only assets in this album — the album's `album_` ID, not its name."""

    contributor_ids: Optional[SequenceNotStr[str]]
    """
    Return only assets uploaded by any of these users (a union: each asset has one
    uploader). Pass an asset's `contributor_id`, or the `id` of an entry in the
    library's contributor list; an ID that matches no contributor adds no assets.
    Accepts up to 200 IDs, as repeated `contributor_ids` values or comma-delimited
    in one value.
    """

    library_id: Optional[str]
    """Library to cluster assets from.

    Optional if the user has a single live (non-trashed) library; required when they
    have multiple.
    """

    local_datetime_after: Annotated[Union[str, datetime, None], PropertyInfo(format="iso8601")]
    """Only include assets captured strictly after this instant (ISO 8601; exclusive).

    Convert a relative or natural-language date phrase ('in 2023') into an explicit
    bound before sending. `local_datetime` is the photo's wall-clock time in the
    device's own timezone. Naive values compare directly against `local_datetime`.
    Timezone-aware values: assets with a known offset are compared in UTC
    (`local_datetime - offset`); assets without an offset fall back to wall-clock
    comparison against `local_datetime`.
    """

    local_datetime_before: Annotated[Union[str, datetime, None], PropertyInfo(format="iso8601")]
    """Only include assets captured strictly before this instant (ISO 8601; exclusive).

    Same conversion requirement and awareness/offset semantics as
    `local_datetime_after`.
    """

    media_type: Optional[Literal["image", "video"]]
    """Filter to one media class (`image` or `video`).

    Omit to include both images and videos.
    """

    person_ids: Optional[SequenceNotStr[str]]
    """
    Filter to assets where ALL of these people appear (intersection, not union), by
    a face or a body linked to them unless `person_link` says otherwise. Accepts up
    to 200 IDs across repeated `person_ids=` query params or comma-delimited values.
    Person IDs are carried by the entries of an asset's `people` field (returned
    with `include=people`).
    """

    person_link: Literal["any", "face", "body"]
    """
    How every person in `person_ids` must appear: `any` (a face or a linked body),
    `face` (photos where their face was detected), or `body` (a linked body only).
    Requires `person_ids`. Defaults to `any`.
    """

    ratings: Optional[Iterable[int]]
    """Return assets whose effective rating is one of these exact values.

    Values must be integers from `0` through `5`; `5` is a favorite. `0` matches
    every unrated form: an explicit zero, a null or legacy out-of-range effective
    rating, or an asset with no metadata. Accepts repeated `ratings=` parameters or
    one comma-delimited value. Omit the parameter for no rating filter.
    """

    state: Literal["live", "trashed", "all"]
    """
    Which set of assets to cluster: `live` (default — excludes trashed assets),
    `trashed` (only trashed assets), or `all` (both).
    """
