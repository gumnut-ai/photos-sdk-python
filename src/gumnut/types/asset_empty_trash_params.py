# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["AssetEmptyTrashParams"]


class AssetEmptyTrashParams(TypedDict, total=False):
    library_id: Optional[str]
    """Library whose trashed assets to permanently delete.

    With all-library scope, this ID is optional for a single live (non-trashed)
    library and required for multiple live libraries. With a credential restricted
    to selected libraries, always pass an allowed ID or the request returns 403.
    """
