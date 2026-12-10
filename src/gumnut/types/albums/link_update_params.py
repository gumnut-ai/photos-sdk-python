# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Optional
from datetime import datetime
from typing_extensions import Annotated, TypedDict

from ..._utils import PropertyInfo

__all__ = ["LinkUpdateParams"]


class LinkUpdateParams(TypedDict, total=False):
    add_photos_enabled: Optional[bool]
    """Let people who joined through the link add photos.

    Omit to leave unchanged; null is rejected.
    """

    expires_at: Annotated[Union[str, datetime, None], PropertyInfo(format="iso8601")]
    """Absolute expiration instant with a timezone offset; must be in the future.

    Pass null to remove the expiry. Omit to leave unchanged.
    """

    link_enabled: Optional[bool]
    """Turn the link on or off. Omit to leave unchanged; null is rejected."""
