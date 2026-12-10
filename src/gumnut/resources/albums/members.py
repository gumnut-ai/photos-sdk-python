# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Literal

import httpx

from ..._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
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
from ...types.albums import member_list_params, member_remove_params, member_update_params
from ...types.albums.album_member_response import AlbumMemberResponse
from ...types.albums.album_membership_response import AlbumMembershipResponse

__all__ = ["MembersResource", "AsyncMembersResource"]


class MembersResource(SyncAPIResource):
    """First-party session only.

    People who manage an album's sharing list its members, change their roles, remove them, or stop sharing the album; members leave an album they joined. API keys and delegated OAuth credentials cannot call these methods.
    """

    @cached_property
    def with_raw_response(self) -> MembersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#accessing-raw-response-data-eg-headers
        """
        return MembersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> MembersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#with_streaming_response
        """
        return MembersResourceWithStreamingResponse(self)

    def update(
        self,
        user_id: str,
        *,
        album_id: str,
        role_source: Literal["link", "manual"],
        role: Optional[Literal["viewer", "contributor", "collaborator"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AlbumMembershipResponse:
        """Set an album member's role by hand, or set it back to following the link.

        Anyone
        who manages the album's sharing can change any member, including another
        Collaborator. Repeating the current setting changes nothing.

        Requires a first-party Gumnut app session: API keys and OAuth access tokens are
        rejected with 403.

        Args:
          album_id: Album ID (with `album_` prefix).

          user_id: Member account identifier.

          role_source: Where an album member's role comes from.

              link means the role follows the album link's settings: contributor while the
              link lets people add photos, otherwise viewer. manual means someone who manages
              the album's sharing set the role by hand.

          role: A role on one album.

              viewer reads the album. contributor also adds photos and removes their own.
              collaborator also removes anyone's photos from the album and manages its
              sharing. None of them reaches the rest of the library.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        if not user_id:
            raise ValueError(f"Expected a non-empty value for `user_id` but received {user_id!r}")
        return self._patch(
            path_template("/api/albums/{album_id}/members/{user_id}", album_id=album_id, user_id=user_id),
            body=maybe_transform(
                {
                    "role_source": role_source,
                    "role": role,
                },
                member_update_params.MemberUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AlbumMembershipResponse,
        )

    def list(
        self,
        album_id: str,
        *,
        limit: int | Omit = omit,
        starting_after_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncCursorPage[AlbumMemberResponse]:
        """
        List the people who joined the album, with their album role, where it comes
        from, their library role and how many photos they added. Only people who manage
        the album's sharing can list them.

        Requires a first-party Gumnut app session: API keys and OAuth access tokens are
        rejected with 403.

        Args:
          album_id: Album ID (with `album_` prefix).

          limit: Maximum members per page.

          starting_after_id: Continue after this membership ID from the previous page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return self._get_api_list(
            path_template("/api/albums/{album_id}/members", album_id=album_id),
            page=SyncCursorPage[AlbumMemberResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "starting_after_id": starting_after_id,
                    },
                    member_list_params.MemberListParams,
                ),
            ),
            model=AlbumMemberResponse,
        )

    def leave(
        self,
        album_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """End the caller's own album membership, even while the album is in trash.

        Photos
        they added stay in the album. Leaving again changes nothing. Library access is
        unchanged; to leave a library, leave the library.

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
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            path_template("/api/albums/{album_id}/leave", album_id=album_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    def remove(
        self,
        user_id: str,
        *,
        album_id: str,
        reset_link: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """End a member's access to the album.

        Their library access, if any, is unchanged.
        While the link is on they could rejoin with it, so `reset_link` gives the link a
        new URL in the same request. Removing someone already removed changes nothing.

        Requires a first-party Gumnut app session: API keys and OAuth access tokens are
        rejected with 403.

        Args:
          album_id: Album ID (with `album_` prefix).

          user_id: Member account identifier.

          reset_link: Also give the album link a new URL. People who already joined keep their access.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        if not user_id:
            raise ValueError(f"Expected a non-empty value for `user_id` but received {user_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template("/api/albums/{album_id}/members/{user_id}", album_id=album_id, user_id=user_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"reset_link": reset_link}, member_remove_params.MemberRemoveParams),
            ),
            cast_to=NoneType,
        )

    def stop_sharing(
        self,
        album_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Remove every album member, the caller included, turn the link off and give it a
        new URL, in one step. Library members keep their library access. Turning the
        link on again later shares a URL no removed member has seen.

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
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._post(
            path_template("/api/albums/{album_id}/stop-sharing", album_id=album_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class AsyncMembersResource(AsyncAPIResource):
    """First-party session only.

    People who manage an album's sharing list its members, change their roles, remove them, or stop sharing the album; members leave an album they joined. API keys and delegated OAuth credentials cannot call these methods.
    """

    @cached_property
    def with_raw_response(self) -> AsyncMembersResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncMembersResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncMembersResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#with_streaming_response
        """
        return AsyncMembersResourceWithStreamingResponse(self)

    async def update(
        self,
        user_id: str,
        *,
        album_id: str,
        role_source: Literal["link", "manual"],
        role: Optional[Literal["viewer", "contributor", "collaborator"]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AlbumMembershipResponse:
        """Set an album member's role by hand, or set it back to following the link.

        Anyone
        who manages the album's sharing can change any member, including another
        Collaborator. Repeating the current setting changes nothing.

        Requires a first-party Gumnut app session: API keys and OAuth access tokens are
        rejected with 403.

        Args:
          album_id: Album ID (with `album_` prefix).

          user_id: Member account identifier.

          role_source: Where an album member's role comes from.

              link means the role follows the album link's settings: contributor while the
              link lets people add photos, otherwise viewer. manual means someone who manages
              the album's sharing set the role by hand.

          role: A role on one album.

              viewer reads the album. contributor also adds photos and removes their own.
              collaborator also removes anyone's photos from the album and manages its
              sharing. None of them reaches the rest of the library.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        if not user_id:
            raise ValueError(f"Expected a non-empty value for `user_id` but received {user_id!r}")
        return await self._patch(
            path_template("/api/albums/{album_id}/members/{user_id}", album_id=album_id, user_id=user_id),
            body=await async_maybe_transform(
                {
                    "role_source": role_source,
                    "role": role,
                },
                member_update_params.MemberUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=AlbumMembershipResponse,
        )

    def list(
        self,
        album_id: str,
        *,
        limit: int | Omit = omit,
        starting_after_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[AlbumMemberResponse, AsyncCursorPage[AlbumMemberResponse]]:
        """
        List the people who joined the album, with their album role, where it comes
        from, their library role and how many photos they added. Only people who manage
        the album's sharing can list them.

        Requires a first-party Gumnut app session: API keys and OAuth access tokens are
        rejected with 403.

        Args:
          album_id: Album ID (with `album_` prefix).

          limit: Maximum members per page.

          starting_after_id: Continue after this membership ID from the previous page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        return self._get_api_list(
            path_template("/api/albums/{album_id}/members", album_id=album_id),
            page=AsyncCursorPage[AlbumMemberResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "limit": limit,
                        "starting_after_id": starting_after_id,
                    },
                    member_list_params.MemberListParams,
                ),
            ),
            model=AlbumMemberResponse,
        )

    async def leave(
        self,
        album_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """End the caller's own album membership, even while the album is in trash.

        Photos
        they added stay in the album. Leaving again changes nothing. Library access is
        unchanged; to leave a library, leave the library.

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
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            path_template("/api/albums/{album_id}/leave", album_id=album_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )

    async def remove(
        self,
        user_id: str,
        *,
        album_id: str,
        reset_link: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """End a member's access to the album.

        Their library access, if any, is unchanged.
        While the link is on they could rejoin with it, so `reset_link` gives the link a
        new URL in the same request. Removing someone already removed changes nothing.

        Requires a first-party Gumnut app session: API keys and OAuth access tokens are
        rejected with 403.

        Args:
          album_id: Album ID (with `album_` prefix).

          user_id: Member account identifier.

          reset_link: Also give the album link a new URL. People who already joined keep their access.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not album_id:
            raise ValueError(f"Expected a non-empty value for `album_id` but received {album_id!r}")
        if not user_id:
            raise ValueError(f"Expected a non-empty value for `user_id` but received {user_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template("/api/albums/{album_id}/members/{user_id}", album_id=album_id, user_id=user_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform({"reset_link": reset_link}, member_remove_params.MemberRemoveParams),
            ),
            cast_to=NoneType,
        )

    async def stop_sharing(
        self,
        album_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> None:
        """
        Remove every album member, the caller included, turn the link off and give it a
        new URL, in one step. Library members keep their library access. Turning the
        link on again later shares a URL no removed member has seen.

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
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._post(
            path_template("/api/albums/{album_id}/stop-sharing", album_id=album_id),
            options=make_request_options(
                extra_headers=extra_headers, extra_query=extra_query, extra_body=extra_body, timeout=timeout
            ),
            cast_to=NoneType,
        )


class MembersResourceWithRawResponse:
    def __init__(self, members: MembersResource) -> None:
        self._members = members

        self.update = to_raw_response_wrapper(
            members.update,
        )
        self.list = to_raw_response_wrapper(
            members.list,
        )
        self.leave = to_raw_response_wrapper(
            members.leave,
        )
        self.remove = to_raw_response_wrapper(
            members.remove,
        )
        self.stop_sharing = to_raw_response_wrapper(
            members.stop_sharing,
        )


class AsyncMembersResourceWithRawResponse:
    def __init__(self, members: AsyncMembersResource) -> None:
        self._members = members

        self.update = async_to_raw_response_wrapper(
            members.update,
        )
        self.list = async_to_raw_response_wrapper(
            members.list,
        )
        self.leave = async_to_raw_response_wrapper(
            members.leave,
        )
        self.remove = async_to_raw_response_wrapper(
            members.remove,
        )
        self.stop_sharing = async_to_raw_response_wrapper(
            members.stop_sharing,
        )


class MembersResourceWithStreamingResponse:
    def __init__(self, members: MembersResource) -> None:
        self._members = members

        self.update = to_streamed_response_wrapper(
            members.update,
        )
        self.list = to_streamed_response_wrapper(
            members.list,
        )
        self.leave = to_streamed_response_wrapper(
            members.leave,
        )
        self.remove = to_streamed_response_wrapper(
            members.remove,
        )
        self.stop_sharing = to_streamed_response_wrapper(
            members.stop_sharing,
        )


class AsyncMembersResourceWithStreamingResponse:
    def __init__(self, members: AsyncMembersResource) -> None:
        self._members = members

        self.update = async_to_streamed_response_wrapper(
            members.update,
        )
        self.list = async_to_streamed_response_wrapper(
            members.list,
        )
        self.leave = async_to_streamed_response_wrapper(
            members.leave,
        )
        self.remove = async_to_streamed_response_wrapper(
            members.remove,
        )
        self.stop_sharing = async_to_streamed_response_wrapper(
            members.stop_sharing,
        )
