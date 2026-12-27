# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from typing import Optional

from ..._models import BaseModel

__all__ = ["AssetVariant"]


class AssetVariant(BaseModel):
    """A single image variant with its URL, MIME type, and target width."""

    mimetype: str
    """Expected MIME type of this variant.

    An image size (any variant except 'original') can be served as JPEG, PNG or WebP
    whatever this says, so go by the response's `Content-Type` header.
    """

    url: str
    """URL to fetch this variant.

    An image size can answer 404 until it is ready, so retry the same URL a limited
    number of times.
    """

    width: Optional[int] = None
    """Target width in pixels (null if unknown)"""
