# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from typing import List

from ..._models import BaseModel

__all__ = ["AssetsAssociationRemoveResponse"]


class AssetsAssociationRemoveResponse(BaseModel):
    not_in_album_assets: List[str]
    """
    Requested asset IDs that were not in the album when this call ran, so nothing
    was removed for them (not an error). This includes IDs another request removed
    first, and IDs that do not exist or belong to another library. A retried request
    whose first attempt already committed reports that attempt's IDs here, not in
    `removed_assets`, so a client's Undo may have nothing to re-add.
    """

    removed_assets: List[str]
    """Asset IDs whose album membership this call removed.

    Each distinct requested ID appears in exactly one of `removed_assets` and
    `not_in_album_assets`.
    """
