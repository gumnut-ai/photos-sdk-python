# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable, Optional
from datetime import date
from typing_extensions import Literal

import httpx

from ..types import (
    person_list_params,
    person_merge_params,
    person_create_params,
    person_update_params,
    person_retrieve_params,
    person_bulk_update_people_params,
)
from .._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ..pagination import SyncCursorPage, AsyncCursorPage
from .._base_client import AsyncPaginator, make_request_options
from ..types.person_response import PersonResponse
from ..types.shared.deletion_response import DeletionResponse
from ..types.person_bulk_update_people_response import PersonBulkUpdatePeopleResponse

__all__ = ["PeopleResource", "AsyncPeopleResource"]


class PeopleResource(SyncAPIResource):
    """Named people, each built from clustered faces."""

    @cached_property
    def with_raw_response(self) -> PeopleResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#accessing-raw-response-data-eg-headers
        """
        return PeopleResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> PeopleResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#with_streaming_response
        """
        return PeopleResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        birth_date: Union[str, date, None] | Omit = omit,
        is_favorite: Optional[bool] | Omit = omit,
        is_hidden: Optional[bool] | Omit = omit,
        library_id: Optional[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        thumbnail_face_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PersonResponse:
        """
        Creates a person record to group faces, or reuses a matching named person
        without changing it. Does not delete existing records or move faces. The API
        checks names within the library, including hidden people, ignoring case and
        surrounding whitespace. Returns 201 for a new record or 200 for an existing
        matching name. Only supplied create fields must match; omitted fields leave
        existing values intact. A different supplied value returns 409 without changing
        the record; repeating that request does not resolve the conflict. Unnamed
        creates always make a new person. A new person record groups faces. The record
        may initially have no name and no faces.

        To assign an existing face to an existing person, update the face's `person_id`.

        Args:
          birth_date: Optional birth date (ISO 8601 date, YYYY-MM-DD) for this person.

          is_favorite: If true, the person is marked as a favorite. Defaults to false.

          is_hidden: If true, the person is hidden from default listings. Defaults to false.

          library_id: Library to create the person in. With all-library scope, this ID is optional for
              a single live (non-trashed) library and required for multiple live libraries.
              With a credential restricted to selected libraries, always pass an allowed ID or
              the request returns 403.

          name: Display name for the new person (e.g., 'Alice'). Optional — unnamed people can
              be named later by updating the person. If supplied, it must not be blank;
              surrounding whitespace is trimmed.

          thumbnail_face_id: ID of the face to use as this person's thumbnail (with `face_` prefix). Carried
              by the entries of an asset's `faces` field (returned with `include=faces`). The
              face need not already be assigned to a person.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/people",
            body=maybe_transform(
                {
                    "birth_date": birth_date,
                    "is_favorite": is_favorite,
                    "is_hidden": is_hidden,
                    "library_id": library_id,
                    "name": name,
                    "thumbnail_face_id": thumbnail_face_id,
                },
                person_create_params.PersonCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PersonResponse,
        )

    def retrieve(
        self,
        person_id: str,
        *,
        include: Optional[SequenceNotStr[str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PersonResponse:
        """Fetches one person's metadata by ID (name, asset count, thumbnail, etc.).

        The
        response is metadata only; to get the photos that contain this person, list or
        search assets with `person_ids`.

        Args:
          person_id: Person ID (with `person_` prefix) to fetch. Carried by the `person_id` field on
              a face and by the entries of an asset's `people` field (returned with
              `include=people`).

          include: Opt-in expansion fields. Supported values: `cluster_metrics` (adds the nested
              `cluster_metrics` object when the person has a populated centroid). Accepts
              multiple `include=` query params or a single comma-delimited value.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not person_id:
            raise ValueError(f"Expected a non-empty value for `person_id` but received {person_id!r}")
        return self._get(
            path_template("/api/people/{person_id}", person_id=person_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"include": include}, person_retrieve_params.PersonRetrieveParams),
            ),
            cast_to=PersonResponse,
        )

    def update(
        self,
        person_id: str,
        *,
        birth_date: Union[str, date, None] | Omit = omit,
        is_favorite: bool | Omit = omit,
        is_hidden: bool | Omit = omit,
        name: Optional[str] | Omit = omit,
        thumbnail_face_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PersonResponse:
        """
        Updates a person's name, birth date, visibility, favorite status, or thumbnail.
        Supplied values overwrite current metadata; there is no automatic undo. Omitted
        fields are unchanged. Does not delete the person or face detections. Renaming to
        another record's name in the same library, including hidden people returns 409.
        Names ignore case and surrounding whitespace; retrying the same collision does
        not resolve it. Typical use: assigning a name ('name this face cluster "Alice"')
        or choosing a better thumbnail.

        Does not move faces between people; update a face's `person_id` for that. To
        change several people in one request, update multiple people instead.

        Args:
          person_id: Person ID (with `person_` prefix) of the person to update.

          birth_date: New birth date (ISO 8601 date). Omit to leave unchanged.

          is_favorite: Mark or unmark this person as a favorite. Omit to leave unchanged.

          is_hidden: Hide or unhide this person. Omit to leave unchanged.

          name: New display name; must not be blank. Surrounding whitespace is trimmed. Omit to
              leave unchanged; pass `null` to clear the name.

          thumbnail_face_id: New thumbnail face ID for this person. Omit to leave unchanged. List faces with
              `person_id` to enumerate a person's faces.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not person_id:
            raise ValueError(f"Expected a non-empty value for `person_id` but received {person_id!r}")
        return self._patch(
            path_template("/api/people/{person_id}", person_id=person_id),
            body=maybe_transform(
                {
                    "birth_date": birth_date,
                    "is_favorite": is_favorite,
                    "is_hidden": is_hidden,
                    "name": name,
                    "thumbnail_face_id": thumbnail_face_id,
                },
                person_update_params.PersonUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PersonResponse,
        )

    def list(
        self,
        *,
        album_id: Optional[str] | Omit = omit,
        asset_id: Optional[str] | Omit = omit,
        ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include: Optional[SequenceNotStr[str]] | Omit = omit,
        include_hidden: Optional[bool] | Omit = omit,
        library_id: Optional[str] | Omit = omit,
        limit: int | Omit = omit,
        name: Optional[str] | Omit = omit,
        name_filter: Optional[Literal["named", "unnamed", "all"]] | Omit = omit,
        sort: Literal[
            "created_at_desc", "created_at_asc", "name_asc", "name_desc", "asset_count_desc", "asset_count_asc"
        ]
        | Omit = omit,
        starting_after_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncCursorPage[PersonResponse]:
        """
        Returns a paginated list of person records, which may be named or unnamed and
        may have zero or more faces, ordered according to `sort` (newest first by
        default), optionally filtered by asset, album, name, or ID.

        By default only named people who are not hidden are returned; pass
        `name_filter=all` to include unnamed people (or `name_filter=unnamed` for only
        those), and `include_hidden=true` to include hidden people.

        To list the faces of a specific person, list faces with `person_id`.

        **Pagination** is cursor-based: when `has_more` is true, pass the `id` of the
        last person in `data` as `starting_after_id` to fetch the next page.

        Args:
          album_id: Return only people who appear in at least one asset of this album, by a face or
              a body linked to them. Useful for 'who is in this album?'. Each person's
              `asset_count`, and the `asset_count_*` sorts, then count only the album's
              photos.

          asset_id: Return only people in this asset, by a face or a body linked to them. Useful for
              'who is in this photo?'.

          ids: Look up specific people by ID (max 200; each ID has the `person_` prefix).
              Accepts multiple `ids=` query params or a single comma-delimited value (e.g.,
              `ids=person_1,person_2`). When set, `name_filter` defaults to `all` and
              `include_hidden` defaults to `true` so unnamed and hidden people are included in
              the lookup.

          include: Opt-in expansion fields. Supported values: `cluster_metrics` (adds the nested
              `cluster_metrics` object — `pairwise_p90`, `pairwise_mean`, `face_count` — for
              each Person with a populated centroid). Accepts multiple `include=` query params
              or a single comma-delimited value. Unknown values return 422.

          include_hidden: Include people marked hidden (`is_hidden`). Defaults to `false`, or to `true`
              when `ids` is provided, so lookups by ID still return hidden people.

          library_id: Library to list from. With all-library scope, this ID is optional for a single
              live (non-trashed) library and required for multiple live libraries. With a
              credential restricted to selected libraries, always pass an allowed ID or the
              request returns 403.

          limit: Maximum number of people to return per page (1–200). Defaults to 20.

          name: Filter by name using case-insensitive substring matching. Use this to resolve a
              user-supplied name like 'Alice' into a `person_id` for the `person_ids` filter
              of an asset list or search.

          name_filter: Filter by name nullness. Defaults to `named` (non-null names), or `all` when
              `ids` is provided.

          sort: Sort order for results: `created_at_desc` (newest people first; default) /
              `created_at_asc`, `name_asc` / `name_desc` (alphabetical by name, locale-aware;
              unnamed people always sort last), or `asset_count_desc` / `asset_count_asc` (by
              number of photos the person appears in). Name sorts cannot be combined with
              `name_filter=unnamed`.

          starting_after_id: Cursor for pagination. Pass the `id` of the last person in the previous
              response's `data` to fetch the next page. Omit for the first page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/people",
            page=SyncCursorPage[PersonResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "album_id": album_id,
                        "asset_id": asset_id,
                        "ids": ids,
                        "include": include,
                        "include_hidden": include_hidden,
                        "library_id": library_id,
                        "limit": limit,
                        "name": name,
                        "name_filter": name_filter,
                        "sort": sort,
                        "starting_after_id": starting_after_id,
                    },
                    person_list_params.PersonListParams,
                ),
            ),
            model=PersonResponse,
        )

    def delete(
        self,
        person_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeletionResponse:
        """
        Deletes the person record; the faces that were attached to this person are not
        deleted — they become unassigned and will be re-clustered on the next clustering
        pass. Its bodies stay, with no person.

        To detach a specific face without deleting the whole person, update the face
        with `person_id=null`. To remove a face detection entirely, delete the face.

        If a concurrent change to the person's faces collides with the deletion, it
        returns 409 and nothing is deleted; retry the request unchanged.

        Args:
          person_id: Person ID (with `person_` prefix) of the person to delete.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not person_id:
            raise ValueError(f"Expected a non-empty value for `person_id` but received {person_id!r}")
        return self._delete(
            path_template("/api/people/{person_id}", person_id=person_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeletionResponse,
        )

    def bulk_update_people(
        self,
        *,
        updates: Iterable[person_bulk_update_people_params.Update],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PersonBulkUpdatePeopleResponse:
        """
        Updates name, birth date, visibility, favorite status, or thumbnail on multiple
        people in one transactional call. Each item carries the target person id and the
        per-person change — different fields can be changed on different people in the
        same request. Atomic: a duplicate id, an unknown or inaccessible id, or any
        per-item failure rejects the whole batch and writes nothing.

        Items apply in request order, and each rename is checked against the names left
        by earlier items: swapping two people's names, or giving two people the same
        name, returns 409. Renaming to another record's name in the same library,
        including hidden people, also returns 409. Names ignore case and surrounding
        whitespace; retrying the same collision does not resolve it.

        Each change has the same fields and semantics as a single-person update.

        Args:
          updates: List of per-person updates. Each item carries the target person id and the
              change to apply to it; different fields can be changed on different people in
              the same request. Up to 200 items per request.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/people/bulk-update",
            body=maybe_transform({"updates": updates}, person_bulk_update_people_params.PersonBulkUpdatePeopleParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PersonBulkUpdatePeopleResponse,
        )

    def merge(
        self,
        person_id: str,
        *,
        source_person_ids: SequenceNotStr[str],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PersonResponse:
        """
        Merges one or more source people into the primary person identified by the URL.
        All faces and bodies from source people are reassigned to the primary person.
        Source people are permanently deleted (this cannot be undone).

        In the degenerate case where the primary and all sources are unnamed and have
        zero faces, the primary is deleted too, its bodies are left with no person, and
        the response is `204 No Content`.

        If a concurrent change to the people's faces collides with the merge, it returns
        409 and nothing is merged; retry the request unchanged.

        Args:
          person_id: Person ID (with `person_` prefix) of the primary person that absorbs the source
              people. Person IDs are carried by the `id` field of person responses and by
              person references on faces and assets.

          source_person_ids: IDs of the people to merge into the primary person. These people will be deleted
              after their faces are moved.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not person_id:
            raise ValueError(f"Expected a non-empty value for `person_id` but received {person_id!r}")
        return self._post(
            path_template("/api/people/{person_id}/merge", person_id=person_id),
            body=maybe_transform({"source_person_ids": source_person_ids}, person_merge_params.PersonMergeParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PersonResponse,
        )


class AsyncPeopleResource(AsyncAPIResource):
    """Named people, each built from clustered faces."""

    @cached_property
    def with_raw_response(self) -> AsyncPeopleResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncPeopleResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncPeopleResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#with_streaming_response
        """
        return AsyncPeopleResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        birth_date: Union[str, date, None] | Omit = omit,
        is_favorite: Optional[bool] | Omit = omit,
        is_hidden: Optional[bool] | Omit = omit,
        library_id: Optional[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        thumbnail_face_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PersonResponse:
        """
        Creates a person record to group faces, or reuses a matching named person
        without changing it. Does not delete existing records or move faces. The API
        checks names within the library, including hidden people, ignoring case and
        surrounding whitespace. Returns 201 for a new record or 200 for an existing
        matching name. Only supplied create fields must match; omitted fields leave
        existing values intact. A different supplied value returns 409 without changing
        the record; repeating that request does not resolve the conflict. Unnamed
        creates always make a new person. A new person record groups faces. The record
        may initially have no name and no faces.

        To assign an existing face to an existing person, update the face's `person_id`.

        Args:
          birth_date: Optional birth date (ISO 8601 date, YYYY-MM-DD) for this person.

          is_favorite: If true, the person is marked as a favorite. Defaults to false.

          is_hidden: If true, the person is hidden from default listings. Defaults to false.

          library_id: Library to create the person in. With all-library scope, this ID is optional for
              a single live (non-trashed) library and required for multiple live libraries.
              With a credential restricted to selected libraries, always pass an allowed ID or
              the request returns 403.

          name: Display name for the new person (e.g., 'Alice'). Optional — unnamed people can
              be named later by updating the person. If supplied, it must not be blank;
              surrounding whitespace is trimmed.

          thumbnail_face_id: ID of the face to use as this person's thumbnail (with `face_` prefix). Carried
              by the entries of an asset's `faces` field (returned with `include=faces`). The
              face need not already be assigned to a person.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/people",
            body=await async_maybe_transform(
                {
                    "birth_date": birth_date,
                    "is_favorite": is_favorite,
                    "is_hidden": is_hidden,
                    "library_id": library_id,
                    "name": name,
                    "thumbnail_face_id": thumbnail_face_id,
                },
                person_create_params.PersonCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PersonResponse,
        )

    async def retrieve(
        self,
        person_id: str,
        *,
        include: Optional[SequenceNotStr[str]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PersonResponse:
        """Fetches one person's metadata by ID (name, asset count, thumbnail, etc.).

        The
        response is metadata only; to get the photos that contain this person, list or
        search assets with `person_ids`.

        Args:
          person_id: Person ID (with `person_` prefix) to fetch. Carried by the `person_id` field on
              a face and by the entries of an asset's `people` field (returned with
              `include=people`).

          include: Opt-in expansion fields. Supported values: `cluster_metrics` (adds the nested
              `cluster_metrics` object when the person has a populated centroid). Accepts
              multiple `include=` query params or a single comma-delimited value.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not person_id:
            raise ValueError(f"Expected a non-empty value for `person_id` but received {person_id!r}")
        return await self._get(
            path_template("/api/people/{person_id}", person_id=person_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"include": include}, person_retrieve_params.PersonRetrieveParams),
            ),
            cast_to=PersonResponse,
        )

    async def update(
        self,
        person_id: str,
        *,
        birth_date: Union[str, date, None] | Omit = omit,
        is_favorite: bool | Omit = omit,
        is_hidden: bool | Omit = omit,
        name: Optional[str] | Omit = omit,
        thumbnail_face_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PersonResponse:
        """
        Updates a person's name, birth date, visibility, favorite status, or thumbnail.
        Supplied values overwrite current metadata; there is no automatic undo. Omitted
        fields are unchanged. Does not delete the person or face detections. Renaming to
        another record's name in the same library, including hidden people returns 409.
        Names ignore case and surrounding whitespace; retrying the same collision does
        not resolve it. Typical use: assigning a name ('name this face cluster "Alice"')
        or choosing a better thumbnail.

        Does not move faces between people; update a face's `person_id` for that. To
        change several people in one request, update multiple people instead.

        Args:
          person_id: Person ID (with `person_` prefix) of the person to update.

          birth_date: New birth date (ISO 8601 date). Omit to leave unchanged.

          is_favorite: Mark or unmark this person as a favorite. Omit to leave unchanged.

          is_hidden: Hide or unhide this person. Omit to leave unchanged.

          name: New display name; must not be blank. Surrounding whitespace is trimmed. Omit to
              leave unchanged; pass `null` to clear the name.

          thumbnail_face_id: New thumbnail face ID for this person. Omit to leave unchanged. List faces with
              `person_id` to enumerate a person's faces.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not person_id:
            raise ValueError(f"Expected a non-empty value for `person_id` but received {person_id!r}")
        return await self._patch(
            path_template("/api/people/{person_id}", person_id=person_id),
            body=await async_maybe_transform(
                {
                    "birth_date": birth_date,
                    "is_favorite": is_favorite,
                    "is_hidden": is_hidden,
                    "name": name,
                    "thumbnail_face_id": thumbnail_face_id,
                },
                person_update_params.PersonUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PersonResponse,
        )

    def list(
        self,
        *,
        album_id: Optional[str] | Omit = omit,
        asset_id: Optional[str] | Omit = omit,
        ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include: Optional[SequenceNotStr[str]] | Omit = omit,
        include_hidden: Optional[bool] | Omit = omit,
        library_id: Optional[str] | Omit = omit,
        limit: int | Omit = omit,
        name: Optional[str] | Omit = omit,
        name_filter: Optional[Literal["named", "unnamed", "all"]] | Omit = omit,
        sort: Literal[
            "created_at_desc", "created_at_asc", "name_asc", "name_desc", "asset_count_desc", "asset_count_asc"
        ]
        | Omit = omit,
        starting_after_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[PersonResponse, AsyncCursorPage[PersonResponse]]:
        """
        Returns a paginated list of person records, which may be named or unnamed and
        may have zero or more faces, ordered according to `sort` (newest first by
        default), optionally filtered by asset, album, name, or ID.

        By default only named people who are not hidden are returned; pass
        `name_filter=all` to include unnamed people (or `name_filter=unnamed` for only
        those), and `include_hidden=true` to include hidden people.

        To list the faces of a specific person, list faces with `person_id`.

        **Pagination** is cursor-based: when `has_more` is true, pass the `id` of the
        last person in `data` as `starting_after_id` to fetch the next page.

        Args:
          album_id: Return only people who appear in at least one asset of this album, by a face or
              a body linked to them. Useful for 'who is in this album?'. Each person's
              `asset_count`, and the `asset_count_*` sorts, then count only the album's
              photos.

          asset_id: Return only people in this asset, by a face or a body linked to them. Useful for
              'who is in this photo?'.

          ids: Look up specific people by ID (max 200; each ID has the `person_` prefix).
              Accepts multiple `ids=` query params or a single comma-delimited value (e.g.,
              `ids=person_1,person_2`). When set, `name_filter` defaults to `all` and
              `include_hidden` defaults to `true` so unnamed and hidden people are included in
              the lookup.

          include: Opt-in expansion fields. Supported values: `cluster_metrics` (adds the nested
              `cluster_metrics` object — `pairwise_p90`, `pairwise_mean`, `face_count` — for
              each Person with a populated centroid). Accepts multiple `include=` query params
              or a single comma-delimited value. Unknown values return 422.

          include_hidden: Include people marked hidden (`is_hidden`). Defaults to `false`, or to `true`
              when `ids` is provided, so lookups by ID still return hidden people.

          library_id: Library to list from. With all-library scope, this ID is optional for a single
              live (non-trashed) library and required for multiple live libraries. With a
              credential restricted to selected libraries, always pass an allowed ID or the
              request returns 403.

          limit: Maximum number of people to return per page (1–200). Defaults to 20.

          name: Filter by name using case-insensitive substring matching. Use this to resolve a
              user-supplied name like 'Alice' into a `person_id` for the `person_ids` filter
              of an asset list or search.

          name_filter: Filter by name nullness. Defaults to `named` (non-null names), or `all` when
              `ids` is provided.

          sort: Sort order for results: `created_at_desc` (newest people first; default) /
              `created_at_asc`, `name_asc` / `name_desc` (alphabetical by name, locale-aware;
              unnamed people always sort last), or `asset_count_desc` / `asset_count_asc` (by
              number of photos the person appears in). Name sorts cannot be combined with
              `name_filter=unnamed`.

          starting_after_id: Cursor for pagination. Pass the `id` of the last person in the previous
              response's `data` to fetch the next page. Omit for the first page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/people",
            page=AsyncCursorPage[PersonResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "album_id": album_id,
                        "asset_id": asset_id,
                        "ids": ids,
                        "include": include,
                        "include_hidden": include_hidden,
                        "library_id": library_id,
                        "limit": limit,
                        "name": name,
                        "name_filter": name_filter,
                        "sort": sort,
                        "starting_after_id": starting_after_id,
                    },
                    person_list_params.PersonListParams,
                ),
            ),
            model=PersonResponse,
        )

    async def delete(
        self,
        person_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeletionResponse:
        """
        Deletes the person record; the faces that were attached to this person are not
        deleted — they become unassigned and will be re-clustered on the next clustering
        pass. Its bodies stay, with no person.

        To detach a specific face without deleting the whole person, update the face
        with `person_id=null`. To remove a face detection entirely, delete the face.

        If a concurrent change to the person's faces collides with the deletion, it
        returns 409 and nothing is deleted; retry the request unchanged.

        Args:
          person_id: Person ID (with `person_` prefix) of the person to delete.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not person_id:
            raise ValueError(f"Expected a non-empty value for `person_id` but received {person_id!r}")
        return await self._delete(
            path_template("/api/people/{person_id}", person_id=person_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeletionResponse,
        )

    async def bulk_update_people(
        self,
        *,
        updates: Iterable[person_bulk_update_people_params.Update],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PersonBulkUpdatePeopleResponse:
        """
        Updates name, birth date, visibility, favorite status, or thumbnail on multiple
        people in one transactional call. Each item carries the target person id and the
        per-person change — different fields can be changed on different people in the
        same request. Atomic: a duplicate id, an unknown or inaccessible id, or any
        per-item failure rejects the whole batch and writes nothing.

        Items apply in request order, and each rename is checked against the names left
        by earlier items: swapping two people's names, or giving two people the same
        name, returns 409. Renaming to another record's name in the same library,
        including hidden people, also returns 409. Names ignore case and surrounding
        whitespace; retrying the same collision does not resolve it.

        Each change has the same fields and semantics as a single-person update.

        Args:
          updates: List of per-person updates. Each item carries the target person id and the
              change to apply to it; different fields can be changed on different people in
              the same request. Up to 200 items per request.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/people/bulk-update",
            body=await async_maybe_transform(
                {"updates": updates}, person_bulk_update_people_params.PersonBulkUpdatePeopleParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PersonBulkUpdatePeopleResponse,
        )

    async def merge(
        self,
        person_id: str,
        *,
        source_person_ids: SequenceNotStr[str],
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> PersonResponse:
        """
        Merges one or more source people into the primary person identified by the URL.
        All faces and bodies from source people are reassigned to the primary person.
        Source people are permanently deleted (this cannot be undone).

        In the degenerate case where the primary and all sources are unnamed and have
        zero faces, the primary is deleted too, its bodies are left with no person, and
        the response is `204 No Content`.

        If a concurrent change to the people's faces collides with the merge, it returns
        409 and nothing is merged; retry the request unchanged.

        Args:
          person_id: Person ID (with `person_` prefix) of the primary person that absorbs the source
              people. Person IDs are carried by the `id` field of person responses and by
              person references on faces and assets.

          source_person_ids: IDs of the people to merge into the primary person. These people will be deleted
              after their faces are moved.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not person_id:
            raise ValueError(f"Expected a non-empty value for `person_id` but received {person_id!r}")
        return await self._post(
            path_template("/api/people/{person_id}/merge", person_id=person_id),
            body=await async_maybe_transform(
                {"source_person_ids": source_person_ids}, person_merge_params.PersonMergeParams
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=PersonResponse,
        )


class PeopleResourceWithRawResponse:
    def __init__(self, people: PeopleResource) -> None:
        self._people = people

        self.create = to_raw_response_wrapper(
            people.create,
        )
        self.retrieve = to_raw_response_wrapper(
            people.retrieve,
        )
        self.update = to_raw_response_wrapper(
            people.update,
        )
        self.list = to_raw_response_wrapper(
            people.list,
        )
        self.delete = to_raw_response_wrapper(
            people.delete,
        )
        self.bulk_update_people = to_raw_response_wrapper(
            people.bulk_update_people,
        )
        self.merge = to_raw_response_wrapper(
            people.merge,
        )


class AsyncPeopleResourceWithRawResponse:
    def __init__(self, people: AsyncPeopleResource) -> None:
        self._people = people

        self.create = async_to_raw_response_wrapper(
            people.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            people.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            people.update,
        )
        self.list = async_to_raw_response_wrapper(
            people.list,
        )
        self.delete = async_to_raw_response_wrapper(
            people.delete,
        )
        self.bulk_update_people = async_to_raw_response_wrapper(
            people.bulk_update_people,
        )
        self.merge = async_to_raw_response_wrapper(
            people.merge,
        )


class PeopleResourceWithStreamingResponse:
    def __init__(self, people: PeopleResource) -> None:
        self._people = people

        self.create = to_streamed_response_wrapper(
            people.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            people.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            people.update,
        )
        self.list = to_streamed_response_wrapper(
            people.list,
        )
        self.delete = to_streamed_response_wrapper(
            people.delete,
        )
        self.bulk_update_people = to_streamed_response_wrapper(
            people.bulk_update_people,
        )
        self.merge = to_streamed_response_wrapper(
            people.merge,
        )


class AsyncPeopleResourceWithStreamingResponse:
    def __init__(self, people: AsyncPeopleResource) -> None:
        self._people = people

        self.create = async_to_streamed_response_wrapper(
            people.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            people.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            people.update,
        )
        self.list = async_to_streamed_response_wrapper(
            people.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            people.delete,
        )
        self.bulk_update_people = async_to_streamed_response_wrapper(
            people.bulk_update_people,
        )
        self.merge = async_to_streamed_response_wrapper(
            people.merge,
        )
