# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal

import httpx

from ...types import library_list_params, library_create_params, library_update_params
from .members import (
    MembersResource,
    AsyncMembersResource,
    MembersResourceWithRawResponse,
    AsyncMembersResourceWithRawResponse,
    MembersResourceWithStreamingResponse,
    AsyncMembersResourceWithStreamingResponse,
)
from ..._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .invitations import (
    InvitationsResource,
    AsyncInvitationsResource,
    InvitationsResourceWithRawResponse,
    AsyncInvitationsResourceWithRawResponse,
    InvitationsResourceWithStreamingResponse,
    AsyncInvitationsResourceWithStreamingResponse,
)
from ..._base_client import make_request_options
from ...types.library_response import LibraryResponse
from ...types.library_list_response import LibraryListResponse
from ...types.shared.deletion_response import DeletionResponse

__all__ = ["LibrariesResource", "AsyncLibrariesResource"]


class LibrariesResource(SyncAPIResource):
    """Top-level containers that own assets, albums, people, and everything else."""

    @cached_property
    def members(self) -> MembersResource:
        """First-party session only.

        Manage membership in a library owned by the signed-in account, or leave a joined library. API keys and delegated OAuth credentials cannot call these methods.
        """
        return MembersResource(self._client)

    @cached_property
    def invitations(self) -> InvitationsResource:
        """First-party session only.

        Owners manage links; signed-in recipients preview and join with the secret in the POST body. API keys and delegated OAuth credentials cannot call these methods.
        """
        return InvitationsResource(self._client)

    @cached_property
    def with_raw_response(self) -> LibrariesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#accessing-raw-response-data-eg-headers
        """
        return LibrariesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> LibrariesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#with_streaming_response
        """
        return LibrariesResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        name: str,
        description: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LibraryResponse:
        """
        Creates an empty library, or reuses a matching live library without changing it.
        The API checks names within the owning user's account, including trashed
        libraries, ignoring case and surrounding whitespace. Returns 201 for a new
        record or 200 for an existing matching name. Only supplied create fields must
        match; omitted fields leave existing values intact. A different supplied value
        returns 409 without changing the record; repeating that request does not resolve
        the conflict. Trashed names are reserved and return 409 until their library is
        purged. A new library starts empty. A library is the top-level container for
        assets, albums, people, and faces — most users have exactly one. Does not delete
        existing records. Only create a new library when the user explicitly asks for a
        separate container.

        Credentials restricted to selected libraries receive 403. Use a credential
        scoped to all libraries for this operation.

        Args:
          name: Display name for the new library. Required; must not be blank. Surrounding
              whitespace is trimmed.

          description: Optional free-form description shown alongside the library name.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/libraries",
            body=maybe_transform(
                {
                    "name": name,
                    "description": description,
                },
                library_create_params.LibraryCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=LibraryResponse,
        )

    def retrieve(
        self,
        library_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LibraryResponse:
        """Fetches one library's metadata by ID.

        Returns the library regardless of trash
        state for owners; members can only access live libraries.

        Args:
          library_id: Library ID (with `lib_` prefix) to fetch.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not library_id:
            raise ValueError(f"Expected a non-empty value for `library_id` but received {library_id!r}")
        return self._get(
            path_template("/api/libraries/{library_id}", library_id=library_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=LibraryResponse,
        )

    def update(
        self,
        library_id: str,
        *,
        description: Optional[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LibraryResponse:
        """Renames a library or changes its description.

        Non-null supplied values overwrite
        current metadata; there is no automatic undo. Omitted or null fields are
        unchanged. Library contents (assets, albums, people, faces) are not affected.
        Renaming to another record's name in the same owning user, including trashed
        libraries returns 409. Names ignore case and surrounding whitespace; retrying
        the same collision does not resolve it.

        Args:
          library_id: Library ID (with `lib_` prefix) of the library to update.

          description: New free-form description for the library. Omit to leave unchanged.

          name: New display name for the library; must not be blank. Surrounding whitespace is
              trimmed. Omit or send `null` to leave unchanged.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not library_id:
            raise ValueError(f"Expected a non-empty value for `library_id` but received {library_id!r}")
        return self._patch(
            path_template("/api/libraries/{library_id}", library_id=library_id),
            body=maybe_transform(
                {
                    "description": description,
                    "name": name,
                },
                library_update_params.LibraryUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=LibraryResponse,
        )

    def list(
        self,
        *,
        state: Literal["live", "trashed", "all"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LibraryListResponse:
        """
        Returns owned and joined libraries accessible to the authenticated user (no
        pagination — users typically have one or a handful). A single-library user can
        usually omit `library_id` on other operations.

        By default trashed libraries are excluded. Pass `state=trashed` to list the
        trash drawer (ordered by most recently trashed) or `state=all` for both.

        In the Gumnut app, the list also has a `guest` entry, after the others, for each
        library the user reaches only through albums they joined. API keys, OAuth tokens
        and MCP never get guest entries, and `state=trashed` never includes them.

        Credentials restricted to selected libraries receive 403. Use a credential
        scoped to all libraries for this operation.

        Args:
          state: Which set of libraries to return: `live` (default — excludes trashed), `trashed`
              (only trashed, ordered by most recently trashed), or `all` (both).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/libraries",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"state": state}, library_list_params.LibraryListParams),
            ),
            cast_to=LibraryListResponse,
        )

    def delete(
        self,
        library_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeletionResponse:
        """
        Expedites the background purge on a **trashed** library: the 90-day undo window
        is waived and the drain begins claiming this library on the next scheduled tick.
        Returns immediately; the drain proceeds asynchronously in bounded batches and
        does not block on completion. Restoring the library still works until the drain
        finishes purging all assets, but past this point it recovers only the assets the
        drain hasn't gotten to yet. Returns 409 if the library has not been trashed yet
        — move it to trash first.

        Args:
          library_id: Library ID (with `lib_` prefix) of the trashed library to expedite.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not library_id:
            raise ValueError(f"Expected a non-empty value for `library_id` but received {library_id!r}")
        return self._delete(
            path_template("/api/libraries/{library_id}", library_id=library_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeletionResponse,
        )

    def restore(
        self,
        library_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LibraryResponse:
        """
        Restores a previously-trashed library so it reappears in default list/search
        results. Works as long as the library row still exists — once fetching the
        library returns 404 the row is gone and restore is no longer possible. If the
        background drain has already started purging assets, restore succeeds but
        recovers only the assets the drain hasn't gotten to yet.

        Reverses moving a library to trash. To restore individual trashed assets within
        an untrashed library, restore the assets instead.

        Args:
          library_id: Library ID (with `lib_` prefix) of the trashed library to restore.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not library_id:
            raise ValueError(f"Expected a non-empty value for `library_id` but received {library_id!r}")
        return self._post(
            path_template("/api/libraries/{library_id}/restore", library_id=library_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=LibraryResponse,
        )

    def trash(
        self,
        library_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeletionResponse:
        """Moves the library and all its contents into the trash.

        The library becomes
        inaccessible by default and can be fully restored within 90 days by restoring
        the library. After 90 days the library's assets are gradually purged in the
        background; until the library row itself is removed, restore still works but
        recovers only the assets not yet purged.

        Idempotent — a second call on an already-trashed library no-ops. To trash
        individual assets without trashing the whole library, move the assets to trash
        instead.

        Returns 409 if this is the user's last live library — every user keeps at least
        one. Retrying does not clear it; create another library first.

        Args:
          library_id: Library ID (with `lib_` prefix) of the library to trash.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not library_id:
            raise ValueError(f"Expected a non-empty value for `library_id` but received {library_id!r}")
        return self._post(
            path_template("/api/libraries/{library_id}/trash", library_id=library_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeletionResponse,
        )


class AsyncLibrariesResource(AsyncAPIResource):
    """Top-level containers that own assets, albums, people, and everything else."""

    @cached_property
    def members(self) -> AsyncMembersResource:
        """First-party session only.

        Manage membership in a library owned by the signed-in account, or leave a joined library. API keys and delegated OAuth credentials cannot call these methods.
        """
        return AsyncMembersResource(self._client)

    @cached_property
    def invitations(self) -> AsyncInvitationsResource:
        """First-party session only.

        Owners manage links; signed-in recipients preview and join with the secret in the POST body. API keys and delegated OAuth credentials cannot call these methods.
        """
        return AsyncInvitationsResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncLibrariesResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncLibrariesResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncLibrariesResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#with_streaming_response
        """
        return AsyncLibrariesResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        name: str,
        description: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LibraryResponse:
        """
        Creates an empty library, or reuses a matching live library without changing it.
        The API checks names within the owning user's account, including trashed
        libraries, ignoring case and surrounding whitespace. Returns 201 for a new
        record or 200 for an existing matching name. Only supplied create fields must
        match; omitted fields leave existing values intact. A different supplied value
        returns 409 without changing the record; repeating that request does not resolve
        the conflict. Trashed names are reserved and return 409 until their library is
        purged. A new library starts empty. A library is the top-level container for
        assets, albums, people, and faces — most users have exactly one. Does not delete
        existing records. Only create a new library when the user explicitly asks for a
        separate container.

        Credentials restricted to selected libraries receive 403. Use a credential
        scoped to all libraries for this operation.

        Args:
          name: Display name for the new library. Required; must not be blank. Surrounding
              whitespace is trimmed.

          description: Optional free-form description shown alongside the library name.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/libraries",
            body=await async_maybe_transform(
                {
                    "name": name,
                    "description": description,
                },
                library_create_params.LibraryCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=LibraryResponse,
        )

    async def retrieve(
        self,
        library_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LibraryResponse:
        """Fetches one library's metadata by ID.

        Returns the library regardless of trash
        state for owners; members can only access live libraries.

        Args:
          library_id: Library ID (with `lib_` prefix) to fetch.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not library_id:
            raise ValueError(f"Expected a non-empty value for `library_id` but received {library_id!r}")
        return await self._get(
            path_template("/api/libraries/{library_id}", library_id=library_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=LibraryResponse,
        )

    async def update(
        self,
        library_id: str,
        *,
        description: Optional[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LibraryResponse:
        """Renames a library or changes its description.

        Non-null supplied values overwrite
        current metadata; there is no automatic undo. Omitted or null fields are
        unchanged. Library contents (assets, albums, people, faces) are not affected.
        Renaming to another record's name in the same owning user, including trashed
        libraries returns 409. Names ignore case and surrounding whitespace; retrying
        the same collision does not resolve it.

        Args:
          library_id: Library ID (with `lib_` prefix) of the library to update.

          description: New free-form description for the library. Omit to leave unchanged.

          name: New display name for the library; must not be blank. Surrounding whitespace is
              trimmed. Omit or send `null` to leave unchanged.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not library_id:
            raise ValueError(f"Expected a non-empty value for `library_id` but received {library_id!r}")
        return await self._patch(
            path_template("/api/libraries/{library_id}", library_id=library_id),
            body=await async_maybe_transform(
                {
                    "description": description,
                    "name": name,
                },
                library_update_params.LibraryUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=LibraryResponse,
        )

    async def list(
        self,
        *,
        state: Literal["live", "trashed", "all"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LibraryListResponse:
        """
        Returns owned and joined libraries accessible to the authenticated user (no
        pagination — users typically have one or a handful). A single-library user can
        usually omit `library_id` on other operations.

        By default trashed libraries are excluded. Pass `state=trashed` to list the
        trash drawer (ordered by most recently trashed) or `state=all` for both.

        In the Gumnut app, the list also has a `guest` entry, after the others, for each
        library the user reaches only through albums they joined. API keys, OAuth tokens
        and MCP never get guest entries, and `state=trashed` never includes them.

        Credentials restricted to selected libraries receive 403. Use a credential
        scoped to all libraries for this operation.

        Args:
          state: Which set of libraries to return: `live` (default — excludes trashed), `trashed`
              (only trashed, ordered by most recently trashed), or `all` (both).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/libraries",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"state": state}, library_list_params.LibraryListParams),
            ),
            cast_to=LibraryListResponse,
        )

    async def delete(
        self,
        library_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeletionResponse:
        """
        Expedites the background purge on a **trashed** library: the 90-day undo window
        is waived and the drain begins claiming this library on the next scheduled tick.
        Returns immediately; the drain proceeds asynchronously in bounded batches and
        does not block on completion. Restoring the library still works until the drain
        finishes purging all assets, but past this point it recovers only the assets the
        drain hasn't gotten to yet. Returns 409 if the library has not been trashed yet
        — move it to trash first.

        Args:
          library_id: Library ID (with `lib_` prefix) of the trashed library to expedite.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not library_id:
            raise ValueError(f"Expected a non-empty value for `library_id` but received {library_id!r}")
        return await self._delete(
            path_template("/api/libraries/{library_id}", library_id=library_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeletionResponse,
        )

    async def restore(
        self,
        library_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> LibraryResponse:
        """
        Restores a previously-trashed library so it reappears in default list/search
        results. Works as long as the library row still exists — once fetching the
        library returns 404 the row is gone and restore is no longer possible. If the
        background drain has already started purging assets, restore succeeds but
        recovers only the assets the drain hasn't gotten to yet.

        Reverses moving a library to trash. To restore individual trashed assets within
        an untrashed library, restore the assets instead.

        Args:
          library_id: Library ID (with `lib_` prefix) of the trashed library to restore.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not library_id:
            raise ValueError(f"Expected a non-empty value for `library_id` but received {library_id!r}")
        return await self._post(
            path_template("/api/libraries/{library_id}/restore", library_id=library_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=LibraryResponse,
        )

    async def trash(
        self,
        library_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeletionResponse:
        """Moves the library and all its contents into the trash.

        The library becomes
        inaccessible by default and can be fully restored within 90 days by restoring
        the library. After 90 days the library's assets are gradually purged in the
        background; until the library row itself is removed, restore still works but
        recovers only the assets not yet purged.

        Idempotent — a second call on an already-trashed library no-ops. To trash
        individual assets without trashing the whole library, move the assets to trash
        instead.

        Returns 409 if this is the user's last live library — every user keeps at least
        one. Retrying does not clear it; create another library first.

        Args:
          library_id: Library ID (with `lib_` prefix) of the library to trash.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not library_id:
            raise ValueError(f"Expected a non-empty value for `library_id` but received {library_id!r}")
        return await self._post(
            path_template("/api/libraries/{library_id}/trash", library_id=library_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeletionResponse,
        )


class LibrariesResourceWithRawResponse:
    def __init__(self, libraries: LibrariesResource) -> None:
        self._libraries = libraries

        self.create = to_raw_response_wrapper(
            libraries.create,
        )
        self.retrieve = to_raw_response_wrapper(
            libraries.retrieve,
        )
        self.update = to_raw_response_wrapper(
            libraries.update,
        )
        self.list = to_raw_response_wrapper(
            libraries.list,
        )
        self.delete = to_raw_response_wrapper(
            libraries.delete,
        )
        self.restore = to_raw_response_wrapper(
            libraries.restore,
        )
        self.trash = to_raw_response_wrapper(
            libraries.trash,
        )

    @cached_property
    def members(self) -> MembersResourceWithRawResponse:
        """First-party session only.

        Manage membership in a library owned by the signed-in account, or leave a joined library. API keys and delegated OAuth credentials cannot call these methods.
        """
        return MembersResourceWithRawResponse(self._libraries.members)

    @cached_property
    def invitations(self) -> InvitationsResourceWithRawResponse:
        """First-party session only.

        Owners manage links; signed-in recipients preview and join with the secret in the POST body. API keys and delegated OAuth credentials cannot call these methods.
        """
        return InvitationsResourceWithRawResponse(self._libraries.invitations)


class AsyncLibrariesResourceWithRawResponse:
    def __init__(self, libraries: AsyncLibrariesResource) -> None:
        self._libraries = libraries

        self.create = async_to_raw_response_wrapper(
            libraries.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            libraries.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            libraries.update,
        )
        self.list = async_to_raw_response_wrapper(
            libraries.list,
        )
        self.delete = async_to_raw_response_wrapper(
            libraries.delete,
        )
        self.restore = async_to_raw_response_wrapper(
            libraries.restore,
        )
        self.trash = async_to_raw_response_wrapper(
            libraries.trash,
        )

    @cached_property
    def members(self) -> AsyncMembersResourceWithRawResponse:
        """First-party session only.

        Manage membership in a library owned by the signed-in account, or leave a joined library. API keys and delegated OAuth credentials cannot call these methods.
        """
        return AsyncMembersResourceWithRawResponse(self._libraries.members)

    @cached_property
    def invitations(self) -> AsyncInvitationsResourceWithRawResponse:
        """First-party session only.

        Owners manage links; signed-in recipients preview and join with the secret in the POST body. API keys and delegated OAuth credentials cannot call these methods.
        """
        return AsyncInvitationsResourceWithRawResponse(self._libraries.invitations)


class LibrariesResourceWithStreamingResponse:
    def __init__(self, libraries: LibrariesResource) -> None:
        self._libraries = libraries

        self.create = to_streamed_response_wrapper(
            libraries.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            libraries.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            libraries.update,
        )
        self.list = to_streamed_response_wrapper(
            libraries.list,
        )
        self.delete = to_streamed_response_wrapper(
            libraries.delete,
        )
        self.restore = to_streamed_response_wrapper(
            libraries.restore,
        )
        self.trash = to_streamed_response_wrapper(
            libraries.trash,
        )

    @cached_property
    def members(self) -> MembersResourceWithStreamingResponse:
        """First-party session only.

        Manage membership in a library owned by the signed-in account, or leave a joined library. API keys and delegated OAuth credentials cannot call these methods.
        """
        return MembersResourceWithStreamingResponse(self._libraries.members)

    @cached_property
    def invitations(self) -> InvitationsResourceWithStreamingResponse:
        """First-party session only.

        Owners manage links; signed-in recipients preview and join with the secret in the POST body. API keys and delegated OAuth credentials cannot call these methods.
        """
        return InvitationsResourceWithStreamingResponse(self._libraries.invitations)


class AsyncLibrariesResourceWithStreamingResponse:
    def __init__(self, libraries: AsyncLibrariesResource) -> None:
        self._libraries = libraries

        self.create = async_to_streamed_response_wrapper(
            libraries.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            libraries.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            libraries.update,
        )
        self.list = async_to_streamed_response_wrapper(
            libraries.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            libraries.delete,
        )
        self.restore = async_to_streamed_response_wrapper(
            libraries.restore,
        )
        self.trash = async_to_streamed_response_wrapper(
            libraries.trash,
        )

    @cached_property
    def members(self) -> AsyncMembersResourceWithStreamingResponse:
        """First-party session only.

        Manage membership in a library owned by the signed-in account, or leave a joined library. API keys and delegated OAuth credentials cannot call these methods.
        """
        return AsyncMembersResourceWithStreamingResponse(self._libraries.members)

    @cached_property
    def invitations(self) -> AsyncInvitationsResourceWithStreamingResponse:
        """First-party session only.

        Owners manage links; signed-in recipients preview and join with the secret in the POST body. API keys and delegated OAuth credentials cannot call these methods.
        """
        return AsyncInvitationsResourceWithStreamingResponse(self._libraries.invitations)
