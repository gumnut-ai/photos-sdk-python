# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["FaceUpdateParams"]


class FaceUpdateParams(TypedDict, total=False):
    library_id: Optional[str]
    """Library the face belongs to.

    With all-library scope, this ID is optional for a single live (non-trashed)
    library and required for multiple live libraries. With a credential restricted
    to selected libraries, always pass an allowed ID or the request returns 403.
    """

    person_id: Optional[str]
    """Target person ID (with `person_` prefix) to assign this face to.

    Pass `null` to detach the face from its current person without deleting either.
    Create the person first if the target identity doesn't exist yet.
    """
