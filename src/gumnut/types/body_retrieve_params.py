# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

from .._types import SequenceNotStr

__all__ = ["BodyRetrieveParams"]


class BodyRetrieveParams(TypedDict, total=False):
    include: Optional[SequenceNotStr[str]]
    """Opt-in expansion fields.

    Supported value: `candidates` (adds each body's `candidates`, the named people
    who may be the person in it). Accepts multiple `include=` query params or a
    single comma-delimited value. Unknown values return 422.
    """

    library_id: Optional[str]
    """Library the body belongs to.

    With all-library scope, this ID is optional for a single live (non-trashed)
    library and required for multiple live libraries. With a credential restricted
    to selected libraries, always pass an allowed ID or the request returns 403.
    """
