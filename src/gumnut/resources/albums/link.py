# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Optional
from datetime import datetime

import httpx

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
from ..._base_client import make_request_options
from ...types.albums import link_join_params, link_update_params, link_preview_params
from ...types.albums.album_link_response import AlbumLinkResponse
from ...types.albums.album_link_join_response import AlbumLinkJoinResponse
from ...types.albums.album_link_preview_response import AlbumLinkPreviewResponse

__all__ = ["LinkResource", "AsyncLinkResource"]


class LinkResource(SyncAPIResource):
    """First-party session only.

    Anyone who can read an album gets its shared link; people who manage the album's sharing create it, change its settings and reset its URL. Signed-in recipients preview and join with the secret from the link in the POST body. API keys and delegated OAuth credentials cannot call these methods.
    """

    @cached_property
    def with_raw_response(self) -> LinkResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#accessing-raw-response-data-eg-headers
        """
        return LinkResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> LinkResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#with_streaming_response
        """
        return LinkResourceWithStreamingResponse(self)

    def create(
        self,
        album_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AlbumLinkResponse:
        """
        Create the album's shared link, on, with adding photos allowed and no expiry,
        and return 201. If the album already has a link, return it unchanged with 200,
        whether it is on or off.

        Requires a first-party Gumnut app session: API keys and OAuth access tokens are
        rejected with 403.

        Args:
          album_id: Album ID (with `album_` prefix).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return self._post(
            path_template("/api/albums/{album_id}/link", album_id=album_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AlbumLinkResponse,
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
    ) -> AlbumLinkResponse:
        """Return the album's shared link.

        Anyone who can read the album gets the link
        while it is on and unexpired; people who manage the album's sharing get it in
        any state, with its settings.

        Requires a first-party Gumnut app session: API keys and OAuth access tokens are
        rejected with 403.

        Args:
          album_id: Album ID (with `album_` prefix).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return self._get(
            path_template("/api/albums/{album_id}/link", album_id=album_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AlbumLinkResponse,
        )

    def update(
        self,
        album_id: str,
        *,
        add_photos_enabled: Optional[bool] | Omit = omit,
        expires_at: Union[str, datetime, None] | Omit = omit,
        link_enabled: Optional[bool] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AlbumLinkResponse:
        """
        Change the album link's settings: turn it on or off, allow adding photos, or set
        or remove its expiry. Turning the link off and on keeps its URL.

        Requires a first-party Gumnut app session: API keys and OAuth access tokens are
        rejected with 403.

        Args:
          album_id: Album ID (with `album_` prefix).

          add_photos_enabled: Let people who joined through the link add photos. Omit to leave unchanged; null
              is rejected.

          expires_at: Absolute expiration instant with a timezone offset; must be in the future. Pass
              null to remove the expiry. Omit to leave unchanged.

          link_enabled: Turn the link on or off. Omit to leave unchanged; null is rejected.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return self._patch(
            path_template("/api/albums/{album_id}/link", album_id=album_id),
            body=maybe_transform(
                {
                    "add_photos_enabled": add_photos_enabled,
                    "expires_at": expires_at,
                    "link_enabled": link_enabled,
                },
                link_update_params.LinkUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AlbumLinkResponse,
        )

    def join(
        self,
        album_id: str,
        *,
        secret: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AlbumLinkJoinResponse:
        """
        Admit the caller to the album with the link's role, or return their unchanged
        existing access. Retrying is safe. An invalid secret, a link that is off or
        expired, and an unavailable album all return the same 404.

        Requires a first-party Gumnut app session: API keys and OAuth access tokens are
        rejected with 403.

        Args:
          album_id: Album ID (with `album_` prefix).

          secret: Opaque secret from the album link's URL fragment.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return self._post(
            path_template("/api/albums/{album_id}/link/join", album_id=album_id),
            body=maybe_transform({"secret": secret}, link_join_params.LinkJoinParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AlbumLinkJoinResponse,
        )

    def preview(
        self,
        album_id: str,
        *,
        secret: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AlbumLinkPreviewResponse:
        """
        Return the album, its library and the role joining would give, without admitting
        the caller. An invalid secret, a link that is off or expired, and an unavailable
        album all return the same 404.

        Requires a first-party Gumnut app session: API keys and OAuth access tokens are
        rejected with 403.

        Args:
          album_id: Album ID (with `album_` prefix).

          secret: Opaque secret from the album link's URL fragment.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return self._post(
            path_template("/api/albums/{album_id}/link/preview", album_id=album_id),
            body=maybe_transform({"secret": secret}, link_preview_params.LinkPreviewParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AlbumLinkPreviewResponse,
        )

    def reset(
        self,
        album_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AlbumLinkResponse:
        """Give the album link a new URL.

        The old URL stops working at once; people who
        already joined keep their access.

        Requires a first-party Gumnut app session: API keys and OAuth access tokens are
        rejected with 403.

        Args:
          album_id: Album ID (with `album_` prefix).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return self._post(
            path_template("/api/albums/{album_id}/link/reset", album_id=album_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AlbumLinkResponse,
        )


class AsyncLinkResource(AsyncAPIResource):
    """First-party session only.

    Anyone who can read an album gets its shared link; people who manage the album's sharing create it, change its settings and reset its URL. Signed-in recipients preview and join with the secret from the link in the POST body. API keys and delegated OAuth credentials cannot call these methods.
    """

    @cached_property
    def with_raw_response(self) -> AsyncLinkResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncLinkResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncLinkResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#with_streaming_response
        """
        return AsyncLinkResourceWithStreamingResponse(self)

    async def create(
        self,
        album_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AlbumLinkResponse:
        """
        Create the album's shared link, on, with adding photos allowed and no expiry,
        and return 201. If the album already has a link, return it unchanged with 200,
        whether it is on or off.

        Requires a first-party Gumnut app session: API keys and OAuth access tokens are
        rejected with 403.

        Args:
          album_id: Album ID (with `album_` prefix).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return await self._post(
            path_template("/api/albums/{album_id}/link", album_id=album_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AlbumLinkResponse,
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
    ) -> AlbumLinkResponse:
        """Return the album's shared link.

        Anyone who can read the album gets the link
        while it is on and unexpired; people who manage the album's sharing get it in
        any state, with its settings.

        Requires a first-party Gumnut app session: API keys and OAuth access tokens are
        rejected with 403.

        Args:
          album_id: Album ID (with `album_` prefix).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return await self._get(
            path_template("/api/albums/{album_id}/link", album_id=album_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AlbumLinkResponse,
        )

    async def update(
        self,
        album_id: str,
        *,
        add_photos_enabled: Optional[bool] | Omit = omit,
        expires_at: Union[str, datetime, None] | Omit = omit,
        link_enabled: Optional[bool] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AlbumLinkResponse:
        """
        Change the album link's settings: turn it on or off, allow adding photos, or set
        or remove its expiry. Turning the link off and on keeps its URL.

        Requires a first-party Gumnut app session: API keys and OAuth access tokens are
        rejected with 403.

        Args:
          album_id: Album ID (with `album_` prefix).

          add_photos_enabled: Let people who joined through the link add photos. Omit to leave unchanged; null
              is rejected.

          expires_at: Absolute expiration instant with a timezone offset; must be in the future. Pass
              null to remove the expiry. Omit to leave unchanged.

          link_enabled: Turn the link on or off. Omit to leave unchanged; null is rejected.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return await self._patch(
            path_template("/api/albums/{album_id}/link", album_id=album_id),
            body=await async_maybe_transform(
                {
                    "add_photos_enabled": add_photos_enabled,
                    "expires_at": expires_at,
                    "link_enabled": link_enabled,
                },
                link_update_params.LinkUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AlbumLinkResponse,
        )

    async def join(
        self,
        album_id: str,
        *,
        secret: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AlbumLinkJoinResponse:
        """
        Admit the caller to the album with the link's role, or return their unchanged
        existing access. Retrying is safe. An invalid secret, a link that is off or
        expired, and an unavailable album all return the same 404.

        Requires a first-party Gumnut app session: API keys and OAuth access tokens are
        rejected with 403.

        Args:
          album_id: Album ID (with `album_` prefix).

          secret: Opaque secret from the album link's URL fragment.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return await self._post(
            path_template("/api/albums/{album_id}/link/join", album_id=album_id),
            body=await async_maybe_transform({"secret": secret}, link_join_params.LinkJoinParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AlbumLinkJoinResponse,
        )

    async def preview(
        self,
        album_id: str,
        *,
        secret: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AlbumLinkPreviewResponse:
        """
        Return the album, its library and the role joining would give, without admitting
        the caller. An invalid secret, a link that is off or expired, and an unavailable
        album all return the same 404.

        Requires a first-party Gumnut app session: API keys and OAuth access tokens are
        rejected with 403.

        Args:
          album_id: Album ID (with `album_` prefix).

          secret: Opaque secret from the album link's URL fragment.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return await self._post(
            path_template("/api/albums/{album_id}/link/preview", album_id=album_id),
            body=await async_maybe_transform({"secret": secret}, link_preview_params.LinkPreviewParams),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AlbumLinkPreviewResponse,
        )

    async def reset(
        self,
        album_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AlbumLinkResponse:
        """Give the album link a new URL.

        The old URL stops working at once; people who
        already joined keep their access.

        Requires a first-party Gumnut app session: API keys and OAuth access tokens are
        rejected with 403.

        Args:
          album_id: Album ID (with `album_` prefix).

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return await self._post(
            path_template("/api/albums/{album_id}/link/reset", album_id=album_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AlbumLinkResponse,
        )


class LinkResourceWithRawResponse:
    def __init__(self, link: LinkResource) -> None:
        self._link = link

        self.create = to_raw_response_wrapper(
            link.create,
        )
        self.retrieve = to_raw_response_wrapper(
            link.retrieve,
        )
        self.update = to_raw_response_wrapper(
            link.update,
        )
        self.join = to_raw_response_wrapper(
            link.join,
        )
        self.preview = to_raw_response_wrapper(
            link.preview,
        )
        self.reset = to_raw_response_wrapper(
            link.reset,
        )


class AsyncLinkResourceWithRawResponse:
    def __init__(self, link: AsyncLinkResource) -> None:
        self._link = link

        self.create = async_to_raw_response_wrapper(
            link.create,
        )
        self.retrieve = async_to_raw_response_wrapper(
            link.retrieve,
        )
        self.update = async_to_raw_response_wrapper(
            link.update,
        )
        self.join = async_to_raw_response_wrapper(
            link.join,
        )
        self.preview = async_to_raw_response_wrapper(
            link.preview,
        )
        self.reset = async_to_raw_response_wrapper(
            link.reset,
        )


class LinkResourceWithStreamingResponse:
    def __init__(self, link: LinkResource) -> None:
        self._link = link

        self.create = to_streamed_response_wrapper(
            link.create,
        )
        self.retrieve = to_streamed_response_wrapper(
            link.retrieve,
        )
        self.update = to_streamed_response_wrapper(
            link.update,
        )
        self.join = to_streamed_response_wrapper(
            link.join,
        )
        self.preview = to_streamed_response_wrapper(
            link.preview,
        )
        self.reset = to_streamed_response_wrapper(
            link.reset,
        )


class AsyncLinkResourceWithStreamingResponse:
    def __init__(self, link: AsyncLinkResource) -> None:
        self._link = link

        self.create = async_to_streamed_response_wrapper(
            link.create,
        )
        self.retrieve = async_to_streamed_response_wrapper(
            link.retrieve,
        )
        self.update = async_to_streamed_response_wrapper(
            link.update,
        )
        self.join = async_to_streamed_response_wrapper(
            link.join,
        )
        self.preview = async_to_streamed_response_wrapper(
            link.preview,
        )
        self.reset = async_to_streamed_response_wrapper(
            link.reset,
        )
