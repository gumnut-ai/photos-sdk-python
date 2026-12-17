# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["BodyUpdateParams"]


class BodyUpdateParams(TypedDict, total=False):
    person_id: Required[Optional[str]]
    """
    Person ID (with `person_` prefix) to link this body to, or `null` to remove its
    person; the body stays, with no person.
    """

    library_id: Optional[str]
    """Library the body belongs to.

    With all-library scope, this ID is optional for a single live (non-trashed)
    library and required for multiple live libraries. With a credential restricted
    to selected libraries, always pass an allowed ID or the request returns 403.
    """
