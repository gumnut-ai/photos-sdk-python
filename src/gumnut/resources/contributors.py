# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional

import httpx

from ..types import contributor_list_params
from .._types import Body, Omit, Query, Headers, NotGiven, omit, not_given
from .._utils import maybe_transform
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
from ..types.contributor_response import ContributorResponse

__all__ = ["ContributorsResource", "AsyncContributorsResource"]


class ContributorsResource(SyncAPIResource):
    """The users who uploaded a library's or an album's assets."""

    @cached_property
    def with_raw_response(self) -> ContributorsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#accessing-raw-response-data-eg-headers
        """
        return ContributorsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> ContributorsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#with_streaming_response
        """
        return ContributorsResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        album_id: Optional[str] | Omit = omit,
        library_id: Optional[str] | Omit = omit,
        limit: int | Omit = omit,
        starting_after_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncCursorPage[ContributorResponse]:
        """
        Lists the users who uploaded a library's live assets, or the live assets in one
        album, each with the number of those assets and a display name. Use it to name
        an asset's `contributor_id`, and to offer a contributor filter: pass an entry's
        `id` as `contributor_id` when listing, counting, clustering or searching assets.

        Ordered by `asset_count`, highest first. Only active accounts with live uploads
        in the requested scope are listed, so a `contributor_id` with no entry here has
        no display name to show. Assets with no recorded uploader, or uploaded by a
        deactivated account, are not counted.

        **Pagination** is cursor-based: when `has_more` is true, pass the `id` of the
        last contributor in `data` as `starting_after_id` to fetch the next page.

        Args:
          album_id: List only the contributors of assets in this album — the album's `album_` ID —
              and count only those assets.

          library_id: Library whose contributors to list. With all-library scope, this ID is optional
              for a single live (non-trashed) library and required for multiple live
              libraries. With a credential restricted to selected libraries, always pass an
              allowed ID or the request returns 403.

          limit: Maximum number of contributors to return per page (1–200). Defaults to 20.

          starting_after_id: Cursor for pagination. Pass the `id` of the last contributor in the previous
              response's `data` to fetch the next page. Repeat the same `library_id` and
              `album_id`. Omit for the first page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/contributors",
            page=SyncCursorPage[ContributorResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "album_id": album_id,
                        "library_id": library_id,
                        "limit": limit,
                        "starting_after_id": starting_after_id,
                    },
                    contributor_list_params.ContributorListParams,
                ),
            ),
            model=ContributorResponse,
        )


class AsyncContributorsResource(AsyncAPIResource):
    """The users who uploaded a library's or an album's assets."""

    @cached_property
    def with_raw_response(self) -> AsyncContributorsResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncContributorsResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncContributorsResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#with_streaming_response
        """
        return AsyncContributorsResourceWithStreamingResponse(self)

    def list(
        self,
        *,
        album_id: Optional[str] | Omit = omit,
        library_id: Optional[str] | Omit = omit,
        limit: int | Omit = omit,
        starting_after_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[ContributorResponse, AsyncCursorPage[ContributorResponse]]:
        """
        Lists the users who uploaded a library's live assets, or the live assets in one
        album, each with the number of those assets and a display name. Use it to name
        an asset's `contributor_id`, and to offer a contributor filter: pass an entry's
        `id` as `contributor_id` when listing, counting, clustering or searching assets.

        Ordered by `asset_count`, highest first. Only active accounts with live uploads
        in the requested scope are listed, so a `contributor_id` with no entry here has
        no display name to show. Assets with no recorded uploader, or uploaded by a
        deactivated account, are not counted.

        **Pagination** is cursor-based: when `has_more` is true, pass the `id` of the
        last contributor in `data` as `starting_after_id` to fetch the next page.

        Args:
          album_id: List only the contributors of assets in this album — the album's `album_` ID —
              and count only those assets.

          library_id: Library whose contributors to list. With all-library scope, this ID is optional
              for a single live (non-trashed) library and required for multiple live
              libraries. With a credential restricted to selected libraries, always pass an
              allowed ID or the request returns 403.

          limit: Maximum number of contributors to return per page (1–200). Defaults to 20.

          starting_after_id: Cursor for pagination. Pass the `id` of the last contributor in the previous
              response's `data` to fetch the next page. Repeat the same `library_id` and
              `album_id`. Omit for the first page.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/api/contributors",
            page=AsyncCursorPage[ContributorResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "album_id": album_id,
                        "library_id": library_id,
                        "limit": limit,
                        "starting_after_id": starting_after_id,
                    },
                    contributor_list_params.ContributorListParams,
                ),
            ),
            model=ContributorResponse,
        )


class ContributorsResourceWithRawResponse:
    def __init__(self, contributors: ContributorsResource) -> None:
        self._contributors = contributors

        self.list = to_raw_response_wrapper(
            contributors.list,
        )


class AsyncContributorsResourceWithRawResponse:
    def __init__(self, contributors: AsyncContributorsResource) -> None:
        self._contributors = contributors

        self.list = async_to_raw_response_wrapper(
            contributors.list,
        )


class ContributorsResourceWithStreamingResponse:
    def __init__(self, contributors: ContributorsResource) -> None:
        self._contributors = contributors

        self.list = to_streamed_response_wrapper(
            contributors.list,
        )


class AsyncContributorsResourceWithStreamingResponse:
    def __init__(self, contributors: AsyncContributorsResource) -> None:
        self._contributors = contributors

        self.list = async_to_streamed_response_wrapper(
            contributors.list,
        )
