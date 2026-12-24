# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal

import httpx

from .link import (
    LinkResource,
    AsyncLinkResource,
    LinkResourceWithRawResponse,
    AsyncLinkResourceWithRawResponse,
    LinkResourceWithStreamingResponse,
    AsyncLinkResourceWithStreamingResponse,
)
from ...types import album_list_params, album_create_params, album_update_params
from .members import (
    MembersResource,
    AsyncMembersResource,
    MembersResourceWithRawResponse,
    AsyncMembersResourceWithRawResponse,
    MembersResourceWithStreamingResponse,
    AsyncMembersResourceWithStreamingResponse,
)
from ..._types import Body, Omit, Query, Headers, NotGiven, SequenceNotStr, omit, not_given
from ..._utils import path_template, maybe_transform, async_maybe_transform
from ..._compat import cached_property
from ..._resource import SyncAPIResource, AsyncAPIResource
from ..._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from ...pagination import SyncCursorPage, AsyncCursorPage
from ..._base_client import AsyncPaginator, make_request_options
from .assets_associations import (
    AssetsAssociationsResource,
    AsyncAssetsAssociationsResource,
    AssetsAssociationsResourceWithRawResponse,
    AsyncAssetsAssociationsResourceWithRawResponse,
    AssetsAssociationsResourceWithStreamingResponse,
    AsyncAssetsAssociationsResourceWithStreamingResponse,
)
from ...types.album_response import AlbumResponse
from ...types.shared.deletion_response import DeletionResponse

__all__ = ["AlbumsResource", "AsyncAlbumsResource"]


class AlbumsResource(SyncAPIResource):
    """User-curated collections of assets."""

    @cached_property
    def assets_associations(self) -> AssetsAssociationsResource:
        """User-curated collections of assets."""
        return AssetsAssociationsResource(self._client)

    @cached_property
    def link(self) -> LinkResource:
        """First-party session only.

        Anyone who can read an album gets its shared link; people who manage the album's sharing create it, change its settings and reset its URL. Signed-in recipients preview and join with the secret from the link in the POST body. API keys and delegated OAuth credentials cannot call these methods.
        """
        return LinkResource(self._client)

    @cached_property
    def members(self) -> MembersResource:
        """First-party session only.

        People who manage an album's sharing list its members, change their roles, remove them, or stop sharing the album; members leave an album they joined. API keys and delegated OAuth credentials cannot call these methods.
        """
        return MembersResource(self._client)

    @cached_property
    def with_raw_response(self) -> AlbumsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AlbumsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AlbumsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#with_streaming_response
        """
        return AlbumsResourceWithStreamingResponse(self)

    def create(
        self,
        *,
        description: Optional[str] | Omit = omit,
        library_id: Optional[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AlbumResponse:
        """Creates an empty album, or reuses a matching album without changing it.

        The API
        checks names within the library, ignoring case and surrounding whitespace.
        Returns 201 for a new record or 200 for an existing matching name. Only supplied
        create fields must match; omitted fields leave existing values intact. A
        different supplied value returns 409 without changing the record; repeating that
        request does not resolve the conflict. Omitting the name uses the default name
        New Album. Albums in trash are ignored: a name used only by an album in trash
        creates a new album. A new album starts empty; add assets to it to populate it.
        A reused album may already contain assets. Does not delete existing records. To
        rename an existing album, update it instead of creating a new one.

        Args:
          description: Optional free-form description shown alongside the album name.

          library_id: Library to create the album in. With all-library scope, this ID is optional for
              a single live (non-trashed) library and required for multiple live libraries.
              With a credential restricted to selected libraries, always pass an allowed ID or
              the request returns 403.

          name: Display name for the new album. Optional; callers that need to name an album can
              set it here or by updating the album after creation. If supplied, it must not be
              blank; surrounding whitespace is trimmed.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._post(
            "/api/albums",
            body=maybe_transform(
                {
                    "description": description,
                    "library_id": library_id,
                    "name": name,
                },
                album_create_params.AlbumCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AlbumResponse,
        )

    def retrieve(
        self,
        album_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AlbumResponse:
        """Fetches one album's metadata by ID (name, description, cover, counts).

        The
        response is metadata only and does not include the album's assets — to get them,
        list assets with `album_id`. Returns an album in trash too, with `trashed_at`
        set; its assets are hidden until it is restored.

        Args:
          album_id: Album ID (with `album_` prefix) to fetch.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return self._get(
            path_template("/api/albums/{album_id}", album_id=album_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AlbumResponse,
        )

    def update(
        self,
        album_id: str,
        *,
        album_cover_asset_id: Optional[str] | Omit = omit,
        description: Optional[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AlbumResponse:
        """Updates album metadata (name, description, and/or cover).

        Changes overwrite
        current metadata; there is no automatic undo. Omitted fields and a null name are
        unchanged; a null description or cover clears that field. Does not delete the
        album or its assets. Renaming to another live album's name in the same library
        returns 409. Names ignore case and surrounding whitespace; retrying the same
        collision does not resolve it. An album in trash returns 404 until it is
        restored. Does not change which assets are in the album; add or remove the
        album's assets for that.

        Args:
          album_id: Album ID (with `album_` prefix) of the album to rename or re-describe.

          album_cover_asset_id: Asset ID (with `asset_` prefix) to use as the album cover. Must be a live asset
              already in the album. Pass `null` to clear the explicit cover. Omit to leave
              unchanged.

          description: New free-form description for the album. Pass `null` to clear the description.
              Omit to leave unchanged.

          name: New display name for the album; must not be blank. Surrounding whitespace is
              trimmed. Omit or pass `null` to leave unchanged.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return self._patch(
            path_template("/api/albums/{album_id}", album_id=album_id),
            body=maybe_transform(
                {
                    "album_cover_asset_id": album_cover_asset_id,
                    "description": description,
                    "name": name,
                },
                album_update_params.AlbumUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AlbumResponse,
        )

    def list(
        self,
        *,
        asset_id: Optional[str] | Omit = omit,
        ids: Optional[SequenceNotStr[str]] | Omit = omit,
        library_id: Optional[str] | Omit = omit,
        limit: int | Omit = omit,
        name: Optional[str] | Omit = omit,
        order: Optional[Literal["asc", "desc"]] | Omit = omit,
        sort: Optional[Literal["created_at", "last_modified", "end_date", "name"]] | Omit = omit,
        starting_after_id: Optional[str] | Omit = omit,
        state: Literal["live", "trashed", "all"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncCursorPage[AlbumResponse]:
        """
        Returns a paginated list of albums, optionally filtered by name, asset
        membership or ID, newest-created first unless `sort` or `order` is set. Use this
        to enumerate a user's albums or to find which albums contain a specific asset
        (via `asset_id`).

        By default albums in trash are excluded. Pass `state=trashed` to list them, most
        recently trashed first by default, or `state=all` for both.

        Returns album metadata only — to list the assets inside an album, list assets
        with `album_id`.

        In the Gumnut app, for a `guest` library from the library list, only the live
        albums the user joined are listed, so `state=trashed` lists none.

        **Pagination** is cursor-based: when `has_more` is true, pass the `id` of the
        last album in `data` as `starting_after_id`, with the same `sort`, `order` and
        filters, to fetch the next page. An album that changes between requests can move
        in the order, so skip any `id` already received.

        Args:
          asset_id: Return only albums that contain this asset. Useful for answering 'which albums
              is this photo in?'.

          ids: Look up specific albums by ID (max 200; each ID has the `album_` prefix).
              Accepts multiple `ids=` query params or a single comma-delimited value (e.g.,
              `ids=album_1,album_2`).

          library_id: Library to list albums from. With all-library scope, this ID is optional for a
              single live (non-trashed) library and required for multiple live libraries. With
              a credential restricted to selected libraries, always pass an allowed ID or the
              request returns 403.

          limit: Maximum number of albums to return per page (1–200). Defaults to 20.

          name: Filter by name using case-insensitive substring matching. Surrounding whitespace
              is trimmed; blank values apply no name filter. Characters such as `%` and `_`
              are matched literally.

          order: Sort direction. Defaults to `asc` when `sort=name`, otherwise to `desc` (most
              recent first). The album ID tie-breaker uses the same direction.

          sort: What to sort by: `created_at`, `last_modified` (when assets were last added or
              removed, or the name, description or cover changed), `end_date` (the album's
              newest asset date, or its creation date if it has none), or `name`
              (alphabetical, locale-aware). Defaults to `created_at`, or to trash time with
              `state=trashed`.

          starting_after_id: Cursor for pagination. Pass the `id` of the last album in the previous
              response's `data` to fetch the next page. Omit for the first page.

          state: Which albums to return: `live` (default; excludes albums in trash), `trashed`
              (only albums in trash, most recently trashed first by default), or `all` (both).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/albums",
            page=SyncCursorPage[AlbumResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "asset_id": asset_id,
                        "ids": ids,
                        "library_id": library_id,
                        "limit": limit,
                        "name": name,
                        "order": order,
                        "sort": sort,
                        "starting_after_id": starting_after_id,
                        "state": state,
                    },
                    album_list_params.AlbumListParams,
                ),
            ),
            model=AlbumResponse,
        )

    def delete(
        self,
        album_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeletionResponse:
        """Permanently deletes an album that is in trash, with its asset links.

        The assets
        stay in the library. Only the library owner can do this, and it cannot be
        undone. Returns 409 if the album is not in trash — move it to trash first.
        Succeeds without a change if the album is already gone. Albums in trash are also
        deleted after 90 days.

        Args:
          album_id: Album ID (with `album_` prefix) of the album in trash to delete.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return self._delete(
            path_template("/api/albums/{album_id}", album_id=album_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeletionResponse,
        )

    def restore(
        self,
        album_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AlbumResponse:
        """
        Restores an album from trash with the same ID, name, description, cover and
        assets. Assets permanently deleted while the album was in trash are gone from
        it; assets in trash stay hidden until they are restored. Succeeds on an album
        that is not in trash, so repeating it or racing another member's restore is
        harmless. Returns the album. If a live album now has the same name, ignoring
        case and surrounding whitespace, returns 409 and the album stays in trash;
        rename the live album, then restore. Reverses moving an album to trash; list
        albums with `state=trashed` to find them. To restore photos, restore the assets.

        Args:
          album_id: Album ID (with `album_` prefix) of the album to restore.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return self._post(
            path_template("/api/albums/{album_id}/restore", album_id=album_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AlbumResponse,
        )

    def trash(
        self,
        album_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeletionResponse:
        """Moves the album to trash.

        It disappears from album lists, album filters and
        search for every member of the library, but keeps its name, description, cover
        and assets. The assets themselves stay in the library. Idempotent: trashing an
        album already in trash changes nothing. An album in trash is permanently deleted
        after 90 days. While in trash, fetching it by ID returns it with `trashed_at`
        set, its name is free for another album, and it cannot be updated or have assets
        added or removed. Restore the album to undo it. The library owner can
        permanently delete an album in trash before the retention period ends. To trash
        its photos as well, move the assets to trash.

        Args:
          album_id: Album ID (with `album_` prefix) of the album to trash.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return self._post(
            path_template("/api/albums/{album_id}/trash", album_id=album_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeletionResponse,
        )


class AsyncAlbumsResource(AsyncAPIResource):
    """User-curated collections of assets."""

    @cached_property
    def assets_associations(self) -> AsyncAssetsAssociationsResource:
        """User-curated collections of assets."""
        return AsyncAssetsAssociationsResource(self._client)

    @cached_property
    def link(self) -> AsyncLinkResource:
        """First-party session only.

        Anyone who can read an album gets its shared link; people who manage the album's sharing create it, change its settings and reset its URL. Signed-in recipients preview and join with the secret from the link in the POST body. API keys and delegated OAuth credentials cannot call these methods.
        """
        return AsyncLinkResource(self._client)

    @cached_property
    def members(self) -> AsyncMembersResource:
        """First-party session only.

        People who manage an album's sharing list its members, change their roles, remove them, or stop sharing the album; members leave an album they joined. API keys and delegated OAuth credentials cannot call these methods.
        """
        return AsyncMembersResource(self._client)

    @cached_property
    def with_raw_response(self) -> AsyncAlbumsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncAlbumsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncAlbumsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#with_streaming_response
        """
        return AsyncAlbumsResourceWithStreamingResponse(self)

    async def create(
        self,
        *,
        description: Optional[str] | Omit = omit,
        library_id: Optional[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AlbumResponse:
        """Creates an empty album, or reuses a matching album without changing it.

        The API
        checks names within the library, ignoring case and surrounding whitespace.
        Returns 201 for a new record or 200 for an existing matching name. Only supplied
        create fields must match; omitted fields leave existing values intact. A
        different supplied value returns 409 without changing the record; repeating that
        request does not resolve the conflict. Omitting the name uses the default name
        New Album. Albums in trash are ignored: a name used only by an album in trash
        creates a new album. A new album starts empty; add assets to it to populate it.
        A reused album may already contain assets. Does not delete existing records. To
        rename an existing album, update it instead of creating a new one.

        Args:
          description: Optional free-form description shown alongside the album name.

          library_id: Library to create the album in. With all-library scope, this ID is optional for
              a single live (non-trashed) library and required for multiple live libraries.
              With a credential restricted to selected libraries, always pass an allowed ID or
              the request returns 403.

          name: Display name for the new album. Optional; callers that need to name an album can
              set it here or by updating the album after creation. If supplied, it must not be
              blank; surrounding whitespace is trimmed.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._post(
            "/api/albums",
            body=await async_maybe_transform(
                {
                    "description": description,
                    "library_id": library_id,
                    "name": name,
                },
                album_create_params.AlbumCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AlbumResponse,
        )

    async def retrieve(
        self,
        album_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AlbumResponse:
        """Fetches one album's metadata by ID (name, description, cover, counts).

        The
        response is metadata only and does not include the album's assets — to get them,
        list assets with `album_id`. Returns an album in trash too, with `trashed_at`
        set; its assets are hidden until it is restored.

        Args:
          album_id: Album ID (with `album_` prefix) to fetch.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return await self._get(
            path_template("/api/albums/{album_id}", album_id=album_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AlbumResponse,
        )

    async def update(
        self,
        album_id: str,
        *,
        album_cover_asset_id: Optional[str] | Omit = omit,
        description: Optional[str] | Omit = omit,
        name: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AlbumResponse:
        """Updates album metadata (name, description, and/or cover).

        Changes overwrite
        current metadata; there is no automatic undo. Omitted fields and a null name are
        unchanged; a null description or cover clears that field. Does not delete the
        album or its assets. Renaming to another live album's name in the same library
        returns 409. Names ignore case and surrounding whitespace; retrying the same
        collision does not resolve it. An album in trash returns 404 until it is
        restored. Does not change which assets are in the album; add or remove the
        album's assets for that.

        Args:
          album_id: Album ID (with `album_` prefix) of the album to rename or re-describe.

          album_cover_asset_id: Asset ID (with `asset_` prefix) to use as the album cover. Must be a live asset
              already in the album. Pass `null` to clear the explicit cover. Omit to leave
              unchanged.

          description: New free-form description for the album. Pass `null` to clear the description.
              Omit to leave unchanged.

          name: New display name for the album; must not be blank. Surrounding whitespace is
              trimmed. Omit or pass `null` to leave unchanged.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return await self._patch(
            path_template("/api/albums/{album_id}", album_id=album_id),
            body=await async_maybe_transform(
                {
                    "album_cover_asset_id": album_cover_asset_id,
                    "description": description,
                    "name": name,
                },
                album_update_params.AlbumUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AlbumResponse,
        )

    def list(
        self,
        *,
        asset_id: Optional[str] | Omit = omit,
        ids: Optional[SequenceNotStr[str]] | Omit = omit,
        library_id: Optional[str] | Omit = omit,
        limit: int | Omit = omit,
        name: Optional[str] | Omit = omit,
        order: Optional[Literal["asc", "desc"]] | Omit = omit,
        sort: Optional[Literal["created_at", "last_modified", "end_date", "name"]] | Omit = omit,
        starting_after_id: Optional[str] | Omit = omit,
        state: Literal["live", "trashed", "all"] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[AlbumResponse, AsyncCursorPage[AlbumResponse]]:
        """
        Returns a paginated list of albums, optionally filtered by name, asset
        membership or ID, newest-created first unless `sort` or `order` is set. Use this
        to enumerate a user's albums or to find which albums contain a specific asset
        (via `asset_id`).

        By default albums in trash are excluded. Pass `state=trashed` to list them, most
        recently trashed first by default, or `state=all` for both.

        Returns album metadata only — to list the assets inside an album, list assets
        with `album_id`.

        In the Gumnut app, for a `guest` library from the library list, only the live
        albums the user joined are listed, so `state=trashed` lists none.

        **Pagination** is cursor-based: when `has_more` is true, pass the `id` of the
        last album in `data` as `starting_after_id`, with the same `sort`, `order` and
        filters, to fetch the next page. An album that changes between requests can move
        in the order, so skip any `id` already received.

        Args:
          asset_id: Return only albums that contain this asset. Useful for answering 'which albums
              is this photo in?'.

          ids: Look up specific albums by ID (max 200; each ID has the `album_` prefix).
              Accepts multiple `ids=` query params or a single comma-delimited value (e.g.,
              `ids=album_1,album_2`).

          library_id: Library to list albums from. With all-library scope, this ID is optional for a
              single live (non-trashed) library and required for multiple live libraries. With
              a credential restricted to selected libraries, always pass an allowed ID or the
              request returns 403.

          limit: Maximum number of albums to return per page (1–200). Defaults to 20.

          name: Filter by name using case-insensitive substring matching. Surrounding whitespace
              is trimmed; blank values apply no name filter. Characters such as `%` and `_`
              are matched literally.

          order: Sort direction. Defaults to `asc` when `sort=name`, otherwise to `desc` (most
              recent first). The album ID tie-breaker uses the same direction.

          sort: What to sort by: `created_at`, `last_modified` (when assets were last added or
              removed, or the name, description or cover changed), `end_date` (the album's
              newest asset date, or its creation date if it has none), or `name`
              (alphabetical, locale-aware). Defaults to `created_at`, or to trash time with
              `state=trashed`.

          starting_after_id: Cursor for pagination. Pass the `id` of the last album in the previous
              response's `data` to fetch the next page. Omit for the first page.

          state: Which albums to return: `live` (default; excludes albums in trash), `trashed`
              (only albums in trash, most recently trashed first by default), or `all` (both).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/albums",
            page=AsyncCursorPage[AlbumResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "asset_id": asset_id,
                        "ids": ids,
                        "library_id": library_id,
                        "limit": limit,
                        "name": name,
                        "order": order,
                        "sort": sort,
                        "starting_after_id": starting_after_id,
                        "state": state,
                    },
                    album_list_params.AlbumListParams,
                ),
            ),
            model=AlbumResponse,
        )

    async def delete(
        self,
        album_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeletionResponse:
        """Permanently deletes an album that is in trash, with its asset links.

        The assets
        stay in the library. Only the library owner can do this, and it cannot be
        undone. Returns 409 if the album is not in trash — move it to trash first.
        Succeeds without a change if the album is already gone. Albums in trash are also
        deleted after 90 days.

        Args:
          album_id: Album ID (with `album_` prefix) of the album in trash to delete.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return await self._delete(
            path_template("/api/albums/{album_id}", album_id=album_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeletionResponse,
        )

    async def restore(
        self,
        album_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AlbumResponse:
        """
        Restores an album from trash with the same ID, name, description, cover and
        assets. Assets permanently deleted while the album was in trash are gone from
        it; assets in trash stay hidden until they are restored. Succeeds on an album
        that is not in trash, so repeating it or racing another member's restore is
        harmless. Returns the album. If a live album now has the same name, ignoring
        case and surrounding whitespace, returns 409 and the album stays in trash;
        rename the live album, then restore. Reverses moving an album to trash; list
        albums with `state=trashed` to find them. To restore photos, restore the assets.

        Args:
          album_id: Album ID (with `album_` prefix) of the album to restore.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return await self._post(
            path_template("/api/albums/{album_id}/restore", album_id=album_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AlbumResponse,
        )

    async def trash(
        self,
        album_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> DeletionResponse:
        """Moves the album to trash.

        It disappears from album lists, album filters and
        search for every member of the library, but keeps its name, description, cover
        and assets. The assets themselves stay in the library. Idempotent: trashing an
        album already in trash changes nothing. An album in trash is permanently deleted
        after 90 days. While in trash, fetching it by ID returns it with `trashed_at`
        set, its name is free for another album, and it cannot be updated or have assets
        added or removed. Restore the album to undo it. The library owner can
        permanently delete an album in trash before the retention period ends. To trash
        its photos as well, move the assets to trash.

        Args:
          album_id: Album ID (with `album_` prefix) of the album to trash.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return await self._post(
            path_template("/api/albums/{album_id}/trash", album_id=album_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=DeletionResponse,
        )


class AlbumsResourceWithRawResponse:
    def __init__(self, albums: AlbumsResource) -> None:
        self._albums = albums

        self.create = to_raw_response_wrapper(
            albums.create,
        )
        self.retrieve = to_raw_response_wrapper(
            albums.retrieve,
        )
        self.update = to_raw_response_wrapper(
            albums.update,
        )
        self.list = to_raw_response_wrapper(
            albums.list,
        )
        self.delete = to_raw_response_wrapper(
            albums.delete,
        )
        self.restore = to_raw_response_wrapper(
            albums.restore,
        )
        self.trash = to_raw_response_wrapper(
            albums.trash,
        )

    @cached_property
    def assets_associations(self) -> AssetsAssociationsResourceWithRawResponse:
        """User-curated collections of assets."""
        return AssetsAssociationsResourceWithRawResponse(self._albums.assets_associations)

    @cached_property
    def link(self) -> LinkResourceWithRawResponse:
        """First-party session only.

        Anyone who can read an album gets its shared link; people who manage the album's sharing create it, change its settings and reset its URL. Signed-in recipients preview and join with the secret from the link in the POST body. API keys and delegated OAuth credentials cannot call these methods.
        """
        return LinkResourceWithRawResponse(self._albums.link)

    @cached_property
    def members(self) -> MembersResourceWithRawResponse:
        """First-party session only.

        People who manage an album's sharing list its members, change their roles, remove them, or stop sharing the album; members leave an album they joined. API keys and delegated OAuth credentials cannot call these methods.
        """
        return MembersResourceWithRawResponse(self._albums.members)


class AsyncAlbumsResourceWithRawResponse:
    def __init__(self, albums: AsyncAlbumsResource) -> None:
        self._albums = albums

        self.create = async_to_raw_response_wrapper(
            albums.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            albums.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            albums.update,
        )
        self.list = async_to_raw_response_wrapper(
            albums.list,
        )
        self.delete = async_to_raw_response_wrapper(
            albums.delete,
        )
        self.restore = async_to_raw_response_wrapper(
            albums.restore,
        )
        self.trash = async_to_raw_response_wrapper(
            albums.trash,
        )

    @cached_property
    def assets_associations(self) -> AsyncAssetsAssociationsResourceWithRawResponse:
        """User-curated collections of assets."""
        return AsyncAssetsAssociationsResourceWithRawResponse(self._albums.assets_associations)

    @cached_property
    def link(self) -> AsyncLinkResourceWithRawResponse:
        """First-party session only.

        Anyone who can read an album gets its shared link; people who manage the album's sharing create it, change its settings and reset its URL. Signed-in recipients preview and join with the secret from the link in the POST body. API keys and delegated OAuth credentials cannot call these methods.
        """
        return AsyncLinkResourceWithRawResponse(self._albums.link)

    @cached_property
    def members(self) -> AsyncMembersResourceWithRawResponse:
        """First-party session only.

        People who manage an album's sharing list its members, change their roles, remove them, or stop sharing the album; members leave an album they joined. API keys and delegated OAuth credentials cannot call these methods.
        """
        return AsyncMembersResourceWithRawResponse(self._albums.members)


class AlbumsResourceWithStreamingResponse:
    def __init__(self, albums: AlbumsResource) -> None:
        self._albums = albums

        self.create = to_streamed_response_wrapper(
            albums.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            albums.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            albums.update,
        )
        self.list = to_streamed_response_wrapper(
            albums.list,
        )
        self.delete = to_streamed_response_wrapper(
            albums.delete,
        )
        self.restore = to_streamed_response_wrapper(
            albums.restore,
        )
        self.trash = to_streamed_response_wrapper(
            albums.trash,
        )

    @cached_property
    def assets_associations(self) -> AssetsAssociationsResourceWithStreamingResponse:
        """User-curated collections of assets."""
        return AssetsAssociationsResourceWithStreamingResponse(self._albums.assets_associations)

    @cached_property
    def link(self) -> LinkResourceWithStreamingResponse:
        """First-party session only.

        Anyone who can read an album gets its shared link; people who manage the album's sharing create it, change its settings and reset its URL. Signed-in recipients preview and join with the secret from the link in the POST body. API keys and delegated OAuth credentials cannot call these methods.
        """
        return LinkResourceWithStreamingResponse(self._albums.link)

    @cached_property
    def members(self) -> MembersResourceWithStreamingResponse:
        """First-party session only.

        People who manage an album's sharing list its members, change their roles, remove them, or stop sharing the album; members leave an album they joined. API keys and delegated OAuth credentials cannot call these methods.
        """
        return MembersResourceWithStreamingResponse(self._albums.members)


class AsyncAlbumsResourceWithStreamingResponse:
    def __init__(self, albums: AsyncAlbumsResource) -> None:
        self._albums = albums

        self.create = async_to_streamed_response_wrapper(
            albums.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            albums.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            albums.update,
        )
        self.list = async_to_streamed_response_wrapper(
            albums.list,
        )
        self.delete = async_to_streamed_response_wrapper(
            albums.delete,
        )
        self.restore = async_to_streamed_response_wrapper(
            albums.restore,
        )
        self.trash = async_to_streamed_response_wrapper(
            albums.trash,
        )

    @cached_property
    def assets_associations(self) -> AsyncAssetsAssociationsResourceWithStreamingResponse:
        """User-curated collections of assets."""
        return AsyncAssetsAssociationsResourceWithStreamingResponse(self._albums.assets_associations)

    @cached_property
    def link(self) -> AsyncLinkResourceWithStreamingResponse:
        """First-party session only.

        Anyone who can read an album gets its shared link; people who manage the album's sharing create it, change its settings and reset its URL. Signed-in recipients preview and join with the secret from the link in the POST body. API keys and delegated OAuth credentials cannot call these methods.
        """
        return AsyncLinkResourceWithStreamingResponse(self._albums.link)

    @cached_property
    def members(self) -> AsyncMembersResourceWithStreamingResponse:
        """First-party session only.

        People who manage an album's sharing list its members, change their roles, remove them, or stop sharing the album; members leave an album they joined. API keys and delegated OAuth credentials cannot call these methods.
        """
        return AsyncMembersResourceWithStreamingResponse(self._albums.members)
