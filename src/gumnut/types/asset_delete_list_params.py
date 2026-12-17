# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

from .._types import SequenceNotStr

__all__ = ["AssetDeleteListParams"]


class AssetDeleteListParams(TypedDict, total=False):
    ids: Required[SequenceNotStr[str]]
    """Asset IDs (each with the `asset_` prefix) to operate on.

    Up to 200 ids per request.
    """

    library_id: Optional[str]
    """Library that owns the assets.

    With all-library scope, this ID is optional for a single live (non-trashed)
    library and required for multiple live libraries. With a credential restricted
    to selected libraries, always pass an allowed ID or the request returns 403.
    """
