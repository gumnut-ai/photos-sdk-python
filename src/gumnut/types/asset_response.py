# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from typing import Dict, List, Optional
from datetime import datetime

from .._models import BaseModel
from .body_response import BodyResponse
from .face_response import FaceResponse
from .person_response import PersonResponse
from .metadata_response import MetadataResponse
from .file_data_response import FileDataResponse
from .shared.asset_variant import AssetVariant

__all__ = ["AssetResponse"]


class AssetResponse(BaseModel):
    """Represents a photo or video asset with metadata and access URLs.

    Top-level fields describe the asset's current rendering (the version
    identified by `current_version_id`) unless they explicitly name the
    original upload, like `original_file_name` and the `file_data` group.
    """

    id: str
    """Unique asset identifier with 'asset\\__' prefix"""

    created_at: datetime
    """When this asset record was created in the database"""

    current_version_id: str
    """
    ID (`asset_version_` prefix) of the current version, which the top-level
    rendering fields describe. For a current derived version, this ID supplies the
    path target for replacement or deletion.
    """

    file_size_bytes: int
    """
    Size of the current rendering in bytes: the exact byte count the
    `asset_urls.original` download serves. For an unedited asset this equals the
    upload's `file_data.file_size_bytes`; for an edited asset it is the derived
    rendering's size.
    """

    kind: str
    """
    What produced the current rendering: `original` (the upload), `edit` (an edit
    rendered by the client), or `external:<service>`. The namespace is open — derive
    edited-ness as `kind != "original"`.
    """

    local_datetime: datetime
    """When the photo/video was taken, in the device's local timezone"""

    mime_type: str
    """MIME type of the current rendering (e.g., 'image/jpeg', 'video/mp4')."""

    original_file_name: str
    """Filename the asset was uploaded under."""

    updated_at: datetime
    """When this asset record was last updated"""

    asset_urls: Optional[Dict[str, AssetVariant]] = None
    """Named asset variants.

    Images: 'original', 'thumbnail', 'small', 'preview', 'large', 'fullsize'.
    Videos: 'original', plus 'thumbnail_image', 'small_image', 'preview_image',
    'large_image', 'fullsize_image' pointing at the extracted still. A size can be
    missing, so use the ones present: without 'large', use 'preview', or 'fullsize'
    when you need more detail. 'original' is served with a Content-Disposition
    attachment header (signed 'dl' filename param) so a top-level navigation saves
    it to disk, while inline subresource loads (<video>, fetch) still render it. An
    image size of a new photo, video or edit can answer 404 until it is ready, then
    the same URL serves it.
    """

    bodies: Optional[List[BodyResponse]] = None
    """
    People found in this asset without a face record, each a `body`: a box and its
    person, if linked. `null` when not requested via `include=bodies`; `[]` when
    requested but the asset has none.
    """

    contributor_id: Optional[str] = None
    """
    ID of the user who uploaded this asset, or `null` when no uploader is recorded:
    the asset predates upload attribution, or the uploader's user record was
    removed. A deleted account is deactivated and keeps its ID. Resolve display
    names with the library's contributor list; an ID with no entry there (a
    deactivated account, or one with no live uploads in that scope) has no display
    name to show.
    """

    description: Optional[str] = None
    """AI-generated description of the asset's content, quality, and composition.

    null means description generation has not yet run; empty string means the model
    refused to describe the asset. Distinct from metadata.description
    (camera-embedded EXIF metadata).
    """

    duration: Optional[float] = None
    """Video length in seconds.

    `null` for images and for videos whose duration has not been extracted yet.
    """

    faces: Optional[List[FaceResponse]] = None
    """All faces detected in this asset.

    `null` when not requested via `include=faces`; `[]` when requested but the asset
    has no faces.
    """

    file_data: Optional[FileDataResponse] = None
    """File/provenance scalars describing the uploaded _file_ (not its content).

    Returned only when requested via `include=file_data`; the whole object is `null`
    otherwise. When present, every field carries its real value, except that
    `checksum_sha1` is `null` for legacy rows that never had a SHA-1 and the device
    identifiers are `null` for a shared-album guest. This nested object is the home
    for the file/provenance group.
    """

    height: Optional[int] = None
    """Height of the current rendering in pixels."""

    metadata: Optional[MetadataResponse] = None
    """Metadata for an asset — camera/EXIF fields, GPS, and location names."""

    people: Optional[List[PersonResponse]] = None
    """Each person in this asset once, linked by a face, a body or both.

    `null` when not requested via `include=people`; `[]` when requested but none are
    identified.
    """

    quality_score: Optional[float] = None
    """
    Photographic quality judged from the image alone (focus, exposure, noise,
    composition, capture flaws), from 0 (worst) to 1 (best) on a fixed scale that is
    comparable across photos and libraries. Scores take a few distinct values, so
    photos of similar quality tie. It does not reflect who is pictured. `null` means
    the asset has no score.
    """

    stack_id: Optional[str] = None
    """
    ID of the stack this asset belongs to (`asset_stack_` prefix), or `null` when
    the asset is not part of a stack. Group assets by this value to collapse a stack
    into a single tile; the stack's own cover and member count are not carried on
    the asset. Distinct from `metadata.auto_stack_id`, which is the camera's in-EXIF
    `MakerNotes:AutoStackID` string — this is the server-assigned foreign key to the
    asset's stack.
    """

    thumbhash: Optional[str] = None
    """Base64-encoded ThumbHash placeholder (~28 chars).

    Clients decode with the `thumbhash` library (JS / Swift / Kotlin) to render an
    instant blurred preview before the CDN thumbnail arrives. `null` while
    generation is pending.
    """

    trashed_at: Optional[datetime] = None
    """When this asset was moved to trash (ISO 8601, UTC).

    `null` for live assets. Trashed assets are excluded from default list/search
    results and are purged after the configured retention window.
    """

    width: Optional[int] = None
    """Width of the current rendering in pixels."""
