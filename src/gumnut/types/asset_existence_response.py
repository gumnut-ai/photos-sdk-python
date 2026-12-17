# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from typing import List, Optional
from typing_extensions import Literal

from .._models import BaseModel
from .asset_lite_response import AssetLiteResponse

__all__ = ["AssetExistenceResponse", "Exclusion"]


class Exclusion(BaseModel):
    """A requested original excluded from automatic backup to this library."""

    checksum: str
    """Base64-encoded SHA-256 of the excluded original"""

    reason: Optional[Literal["moved_out", "deleted"]] = None
    """Last removal from this library.

    Only the current library owner receives this field.
    """


class AssetExistenceResponse(BaseModel):
    """Response for asset existence check endpoint."""

    assets: List[AssetLiteResponse]
    """Matching assets, including those in Trash"""

    exclusions: Optional[List[Exclusion]] = None
    """Matching exclusions for a SHA-256 check.

    An empty list means none matched. Omitted for SHA-1 and device identifiers. A
    missing field means exclusions were not checked.
    """
