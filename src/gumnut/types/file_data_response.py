# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime

from .._models import BaseModel

__all__ = ["FileDataResponse"]


class FileDataResponse(BaseModel):
    """File/provenance scalars describing the uploaded *file* (not its content).

    Returned only when requested via `include=file_data`; the whole object is
    `null` otherwise. When present, every field carries its real value, except
    that `checksum_sha1` is `null` for legacy rows that never had a SHA-1 and
    the device identifiers are `null` for a shared-album guest. This nested
    object is the home for the file/provenance group.
    """

    checksum: str
    """
    Base64-encoded SHA-256 hash of the asset contents for duplicate detection and
    integrity.
    """

    device_asset_id: Optional[str] = None
    """Original asset identifier from the device that uploaded this asset.

    Null for a caller who reaches it only through a shared album (in the Gumnut app,
    a `guest` library).
    """

    device_id: Optional[str] = None
    """Identifier of the device that uploaded this asset.

    Null for a caller who reaches it only through a shared album (in the Gumnut app,
    a `guest` library).
    """

    file_created_at: datetime
    """When the file was created on the uploading device."""

    file_modified_at: datetime
    """When the file was last modified on the uploading device."""

    file_size_bytes: int
    """Size of the uploaded file in bytes.

    The current rendering's size is the top-level `file_size_bytes`; the two differ
    once the asset is edited.
    """

    checksum_sha1: Optional[str] = None
    """Base64-encoded SHA-1 hash of the asset contents.

    `null` for older assets that have no SHA-1.
    """
