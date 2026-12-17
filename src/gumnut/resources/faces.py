# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

import httpx

from ..types import face_list_params, face_create_params, face_delete_params, face_update_params, face_retrieve_params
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
from .._constants import DEFAULT_MAX_RETRIES
from ..pagination import SyncCursorPage, AsyncCursorPage
from .._base_client import AsyncPaginator, make_request_options
from ..types.face_response import FaceResponse
from ..types.shared.deletion_response import DeletionResponse

__all__ = ["FacesResource", "AsyncFacesResource"]


class FacesResource(SyncAPIResource):
    """Detected faces and their assignment to people."""

    @cached_property
    def with_raw_response(self) -> FacesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#accessing-raw-response-data-eg-headers
        """
        return FacesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> FacesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#with_streaming_response
        """
        return FacesResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        asset_id: str,
        bounding_box: face_create_params.BoundingBox,
        library_id: Optional[str] | Omit = omit,
        person_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FaceResponse:
        """Adds a user-drawn face box to an asset, for a face the detector missed.

        To
        assign it to a brand-new identity, create the person first.

        Args:
          asset_id: ID of the asset (with `asset_` prefix) to draw the face box on. The asset must
              belong to the target library.

          bounding_box: Where the face is, as a box in display-space pixels matching the asset's
              reported `width`/`height`. The box must fit inside those dimensions.

          library_id: Library to create the face in. With all-library scope, this ID is optional for a
              single live (non-trashed) library and required for multiple live libraries. With
              a credential restricted to selected libraries, always pass an allowed ID or the
              request returns 403.

          person_id: Optional person ID (with `person_` prefix) to assign this face to at creation.
              Omit to leave it unassigned; assign it later by updating the face. Create the
              person first if the identity doesn't exist yet.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/faces",
            body=maybe_transform(
                {
                    "asset_id": asset_id,
                    "bounding_box": bounding_box,
                    "library_id": library_id,
                    "person_id": person_id,
                },
                face_create_params.FaceCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=0 if self._client.max_retries == DEFAULT_MAX_RETRIES else not_given,
            ),
            cast_to=FaceResponse,
        )

    def retrieve(
        self,
        face_id: str,
        *,
        include: Optional[SequenceNotStr[str]] | Omit = omit,
        library_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FaceResponse:
        """
        Fetches one face's details by ID (bounding box, assigned person, timestamps,
        thumbnail). Use when you already have a `face_id`.

        Args:
          face_id: Face ID (with `face_` prefix) to fetch. Carried by the entries of an asset's
              `faces` field (returned with `include=faces`).

          include: Opt-in expansion fields. Supported values: `cluster_assignment` (adds the nested
              `cluster_assignment` object). Accepts multiple `include=` query params or a
              single comma-delimited value.

          library_id: Library the face belongs to. With all-library scope, this ID is optional for a
              single live (non-trashed) library and required for multiple live libraries. With
              a credential restricted to selected libraries, always pass an allowed ID or the
              request returns 403.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not face_id:
            raise ValueError(f"Expected a non-empty value for `face_id` but received {face_id!r}")
        return self._get(
            path_template("/api/faces/{face_id}", face_id=face_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "include": include,
                        "library_id": library_id,
                    },
                    face_retrieve_params.FaceRetrieveParams,
                ),
            ),
            cast_to=FaceResponse,
        )

    def update(
        self,
        face_id: str,
        *,
        library_id: Optional[str] | Omit = omit,
        person_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FaceResponse:
        """
        Assigns a face to a specific person, or detaches it from its current person (set
        `person_id` to null). Sending the current person ID confirms the assignment as
        manual without changing the person.

        Currently only the `person_id` field is mutable. To assign a brand-new identity,
        create the person first; to remove the face detection entirely, delete the face.

        Args:
          face_id: Face ID (with `face_` prefix) of the face detection to update.

          library_id: Library the face belongs to. With all-library scope, this ID is optional for a
              single live (non-trashed) library and required for multiple live libraries. With
              a credential restricted to selected libraries, always pass an allowed ID or the
              request returns 403.

          person_id: Target person ID (with `person_` prefix) to assign this face to. Pass `null` to
              detach the face from its current person without deleting either. Create the
              person first if the target identity doesn't exist yet.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not face_id:
            raise ValueError(f"Expected a non-empty value for `face_id` but received {face_id!r}")
        return self._patch(
            path_template("/api/faces/{face_id}", face_id=face_id),
            body=maybe_transform({"person_id": person_id}, face_update_params.FaceUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"library_id": library_id}, face_update_params.FaceUpdateParams),
            ),
            cast_to=FaceResponse,
        )

    def list(
        self,
        *,
        asset_id: Optional[str] | Omit = omit,
        ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include: Optional[SequenceNotStr[str]] | Omit = omit,
        library_id: Optional[str] | Omit = omit,
        limit: int | Omit = omit,
        person_id: Optional[str] | Omit = omit,
        starting_after_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncCursorPage[FaceResponse]:
        """
        Returns a paginated list of individual face detections (with bounding boxes),
        ordered by creation time (newest first), optionally filtered by asset, person,
        or ID. Each row is a single face in a single asset — a person with many photos
        will have many face rows.

        To list grouped identities rather than individual face detections, list people;
        for people in a photo without a face, list bodies. Useful for curating
        clustering results, finding unassigned faces, or choosing a person's
        `thumbnail_face_id`.

        **Pagination** is cursor-based: when `has_more` is true, pass the `id` of the
        last face in `data` as `starting_after_id` to fetch the next page.

        Args:
          asset_id: Return only faces detected in this asset. Useful for 'show me all the faces in
              this photo'.

          ids: Look up specific faces by ID (max 200). IDs use the `face_` prefix. Accepts
              multiple `ids=` query params or a single comma-delimited value (e.g.,
              `ids=face_1,face_2`).

          include: Opt-in expansion fields. Supported values: `cluster_assignment` (adds the nested
              `cluster_assignment` object — `distance_to_person` and a top-K `candidates` list
              of nearby named Persons). Accepts multiple `include=` query params or a single
              comma-delimited value (e.g., `include=cluster_assignment`).

          library_id: Library to list from. With all-library scope, this ID is optional for a single
              live (non-trashed) library and required for multiple live libraries. With a
              credential restricted to selected libraries, always pass an allowed ID or the
              request returns 403.

          limit: Maximum number of faces per page (1–200). Defaults to 20.

          person_id: Return only faces currently assigned to this person. Useful for reviewing or
              curating a person's face cluster.

          starting_after_id: Cursor for pagination. Pass the `id` of the last face in the previous response's
              `data` to fetch the next page. Omit for the first page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/faces",
            page=SyncCursorPage[FaceResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "asset_id": asset_id,
                        "ids": ids,
                        "include": include,
                        "library_id": library_id,
                        "limit": limit,
                        "person_id": person_id,
                        "starting_after_id": starting_after_id,
                    },
                    face_list_params.FaceListParams,
                ),
            ),
            model=FaceResponse,
        )

    def delete(
        self,
        face_id: str,
        *,
        library_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeletionResponse:
        """
        Removes one face detection row; the underlying asset and the person this face
        was assigned to are both preserved.

        To disassociate the face from a person while retaining the face detection,
        update the face with `person_id=null` instead. To remove a person, delete the
        person; to remove the photo, move the asset to trash.

        Args:
          face_id: Face ID (with `face_` prefix) of the face detection to delete.

          library_id: Library the face belongs to. With all-library scope, this ID is optional for a
              single live (non-trashed) library and required for multiple live libraries. With
              a credential restricted to selected libraries, always pass an allowed ID or the
              request returns 403.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not face_id:
            raise ValueError(f"Expected a non-empty value for `face_id` but received {face_id!r}")
        return self._delete(
            path_template("/api/faces/{face_id}", face_id=face_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"library_id": library_id}, face_delete_params.FaceDeleteParams),
            ),
            cast_to=DeletionResponse,
        )


class AsyncFacesResource(AsyncAPIResource):
    """Detected faces and their assignment to people."""

    @cached_property
    def with_raw_response(self) -> AsyncFacesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncFacesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncFacesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#with_streaming_response
        """
        return AsyncFacesResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        asset_id: str,
        bounding_box: face_create_params.BoundingBox,
        library_id: Optional[str] | Omit = omit,
        person_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FaceResponse:
        """Adds a user-drawn face box to an asset, for a face the detector missed.

        To
        assign it to a brand-new identity, create the person first.

        Args:
          asset_id: ID of the asset (with `asset_` prefix) to draw the face box on. The asset must
              belong to the target library.

          bounding_box: Where the face is, as a box in display-space pixels matching the asset's
              reported `width`/`height`. The box must fit inside those dimensions.

          library_id: Library to create the face in. With all-library scope, this ID is optional for a
              single live (non-trashed) library and required for multiple live libraries. With
              a credential restricted to selected libraries, always pass an allowed ID or the
              request returns 403.

          person_id: Optional person ID (with `person_` prefix) to assign this face to at creation.
              Omit to leave it unassigned; assign it later by updating the face. Create the
              person first if the identity doesn't exist yet.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/faces",
            body=await async_maybe_transform(
                {
                    "asset_id": asset_id,
                    "bounding_box": bounding_box,
                    "library_id": library_id,
                    "person_id": person_id,
                },
                face_create_params.FaceCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                max_retries=0 if self._client.max_retries == DEFAULT_MAX_RETRIES else not_given,
            ),
            cast_to=FaceResponse,
        )

    async def retrieve(
        self,
        face_id: str,
        *,
        include: Optional[SequenceNotStr[str]] | Omit = omit,
        library_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FaceResponse:
        """
        Fetches one face's details by ID (bounding box, assigned person, timestamps,
        thumbnail). Use when you already have a `face_id`.

        Args:
          face_id: Face ID (with `face_` prefix) to fetch. Carried by the entries of an asset's
              `faces` field (returned with `include=faces`).

          include: Opt-in expansion fields. Supported values: `cluster_assignment` (adds the nested
              `cluster_assignment` object). Accepts multiple `include=` query params or a
              single comma-delimited value.

          library_id: Library the face belongs to. With all-library scope, this ID is optional for a
              single live (non-trashed) library and required for multiple live libraries. With
              a credential restricted to selected libraries, always pass an allowed ID or the
              request returns 403.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not face_id:
            raise ValueError(f"Expected a non-empty value for `face_id` but received {face_id!r}")
        return await self._get(
            path_template("/api/faces/{face_id}", face_id=face_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "include": include,
                        "library_id": library_id,
                    },
                    face_retrieve_params.FaceRetrieveParams,
                ),
            ),
            cast_to=FaceResponse,
        )

    async def update(
        self,
        face_id: str,
        *,
        library_id: Optional[str] | Omit = omit,
        person_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> FaceResponse:
        """
        Assigns a face to a specific person, or detaches it from its current person (set
        `person_id` to null). Sending the current person ID confirms the assignment as
        manual without changing the person.

        Currently only the `person_id` field is mutable. To assign a brand-new identity,
        create the person first; to remove the face detection entirely, delete the face.

        Args:
          face_id: Face ID (with `face_` prefix) of the face detection to update.

          library_id: Library the face belongs to. With all-library scope, this ID is optional for a
              single live (non-trashed) library and required for multiple live libraries. With
              a credential restricted to selected libraries, always pass an allowed ID or the
              request returns 403.

          person_id: Target person ID (with `person_` prefix) to assign this face to. Pass `null` to
              detach the face from its current person without deleting either. Create the
              person first if the target identity doesn't exist yet.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not face_id:
            raise ValueError(f"Expected a non-empty value for `face_id` but received {face_id!r}")
        return await self._patch(
            path_template("/api/faces/{face_id}", face_id=face_id),
            body=await async_maybe_transform({"person_id": person_id}, face_update_params.FaceUpdateParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"library_id": library_id}, face_update_params.FaceUpdateParams),
            ),
            cast_to=FaceResponse,
        )

    def list(
        self,
        *,
        asset_id: Optional[str] | Omit = omit,
        ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include: Optional[SequenceNotStr[str]] | Omit = omit,
        library_id: Optional[str] | Omit = omit,
        limit: int | Omit = omit,
        person_id: Optional[str] | Omit = omit,
        starting_after_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[FaceResponse, AsyncCursorPage[FaceResponse]]:
        """
        Returns a paginated list of individual face detections (with bounding boxes),
        ordered by creation time (newest first), optionally filtered by asset, person,
        or ID. Each row is a single face in a single asset — a person with many photos
        will have many face rows.

        To list grouped identities rather than individual face detections, list people;
        for people in a photo without a face, list bodies. Useful for curating
        clustering results, finding unassigned faces, or choosing a person's
        `thumbnail_face_id`.

        **Pagination** is cursor-based: when `has_more` is true, pass the `id` of the
        last face in `data` as `starting_after_id` to fetch the next page.

        Args:
          asset_id: Return only faces detected in this asset. Useful for 'show me all the faces in
              this photo'.

          ids: Look up specific faces by ID (max 200). IDs use the `face_` prefix. Accepts
              multiple `ids=` query params or a single comma-delimited value (e.g.,
              `ids=face_1,face_2`).

          include: Opt-in expansion fields. Supported values: `cluster_assignment` (adds the nested
              `cluster_assignment` object — `distance_to_person` and a top-K `candidates` list
              of nearby named Persons). Accepts multiple `include=` query params or a single
              comma-delimited value (e.g., `include=cluster_assignment`).

          library_id: Library to list from. With all-library scope, this ID is optional for a single
              live (non-trashed) library and required for multiple live libraries. With a
              credential restricted to selected libraries, always pass an allowed ID or the
              request returns 403.

          limit: Maximum number of faces per page (1–200). Defaults to 20.

          person_id: Return only faces currently assigned to this person. Useful for reviewing or
              curating a person's face cluster.

          starting_after_id: Cursor for pagination. Pass the `id` of the last face in the previous response's
              `data` to fetch the next page. Omit for the first page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/faces",
            page=AsyncCursorPage[FaceResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "asset_id": asset_id,
                        "ids": ids,
                        "include": include,
                        "library_id": library_id,
                        "limit": limit,
                        "person_id": person_id,
                        "starting_after_id": starting_after_id,
                    },
                    face_list_params.FaceListParams,
                ),
            ),
            model=FaceResponse,
        )

    async def delete(
        self,
        face_id: str,
        *,
        library_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeletionResponse:
        """
        Removes one face detection row; the underlying asset and the person this face
        was assigned to are both preserved.

        To disassociate the face from a person while retaining the face detection,
        update the face with `person_id=null` instead. To remove a person, delete the
        person; to remove the photo, move the asset to trash.

        Args:
          face_id: Face ID (with `face_` prefix) of the face detection to delete.

          library_id: Library the face belongs to. With all-library scope, this ID is optional for a
              single live (non-trashed) library and required for multiple live libraries. With
              a credential restricted to selected libraries, always pass an allowed ID or the
              request returns 403.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not face_id:
            raise ValueError(f"Expected a non-empty value for `face_id` but received {face_id!r}")
        return await self._delete(
            path_template("/api/faces/{face_id}", face_id=face_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"library_id": library_id}, face_delete_params.FaceDeleteParams),
            ),
            cast_to=DeletionResponse,
        )


class FacesResourceWithRawResponse:
    def __init__(self, faces: FacesResource) -> None:
        self._faces = faces

        self.create = to_raw_response_wrapper(
            faces.create,
        )
        self.retrieve = to_raw_response_wrapper(
            faces.retrieve,
        )
        self.update = to_raw_response_wrapper(
            faces.update,
        )
        self.list = to_raw_response_wrapper(
            faces.list,
        )
        self.delete = to_raw_response_wrapper(
            faces.delete,
        )


class AsyncFacesResourceWithRawResponse:
    def __init__(self, faces: AsyncFacesResource) -> None:
        self._faces = faces

        self.create = async_to_raw_response_wrapper(
            faces.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            faces.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            faces.update,
        )
        self.list = async_to_raw_response_wrapper(
            faces.list,
        )
        self.delete = async_to_raw_response_wrapper(
            faces.delete,
        )


class FacesResourceWithStreamingResponse:
    def __init__(self, faces: FacesResource) -> None:
        self._faces = faces

        self.create = to_streamed_response_wrapper(
            faces.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            faces.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            faces.update,
        )
        self.list = to_streamed_response_wrapper(
            faces.list,
        )
        self.delete = to_streamed_response_wrapper(
            faces.delete,
        )


class AsyncFacesResourceWithStreamingResponse:
    def __init__(self, faces: AsyncFacesResource) -> None:
        self._faces = faces

        self.create = async_to_streamed_response_wrapper(
            faces.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            faces.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            faces.update,
        )
        self.list = async_to_streamed_response_wrapper(
            faces.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            faces.delete,
        )
