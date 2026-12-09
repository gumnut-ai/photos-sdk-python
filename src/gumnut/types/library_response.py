# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from typing import Optional
from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .shared.user_summary import UserSummary

__all__ = ["LibraryResponse"]


class LibraryResponse(BaseModel):
    """Represents a user's photo library."""

    id: str
    """Unique library identifier with 'lib\\__' prefix"""

    asset_count: Optional[int] = None
    """Total number of assets in this library. Null for `guest`."""

    created_at: datetime
    """When this library was created"""

    name: str
    """Display name of the library"""

    owner: UserSummary

    role: Literal["owner", "viewer", "collaborator", "guest"]
    """The caller's role in this library.

    `guest` marks a library the caller reaches only through albums they joined: they
    see those albums and nothing else in it.
    """

    storage_used_bytes: Optional[int] = None
    """Bytes of assets currently stored in this library. Null for `guest`."""

    updated_at: datetime
    """When this library was last updated"""

    user_id: str
    """ID of the user who owns this library"""

    description: Optional[str] = None
    """Optional description text for the library"""

    joined_album_count: Optional[int] = None
    """For `guest`, the number of albums the caller joined in this library.

    Null for every other role.
    """

    storage_limit_bytes: Optional[int] = None
    """Maximum bytes this library may store, or null if no per-library limit applies.

    Null for `guest`.
    """
