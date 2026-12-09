# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Mapping, Iterable, Optional, cast
from datetime import datetime
from typing_extensions import Literal

import httpx

from ..types import search_search_params, search_search_assets_params
from .._files import deepcopy_with_paths
from .._types import Body, Omit, Query, Headers, NotGiven, FileTypes, SequenceNotStr, omit, not_given
from .._utils import extract_files, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import (
    to_raw_response_wrapper,
    to_streamed_response_wrapper,
    async_to_raw_response_wrapper,
    async_to_streamed_response_wrapper,
)
from .._base_client import make_request_options
from ..types.search_response import SearchResponse

__all__ = ["SearchResource", "AsyncSearchResource"]


class SearchResource(SyncAPIResource):
    """
    Content-based search over a library's assets, with album, person, date, and location filters.
    """

    @cached_property
    def with_raw_response(self) -> SearchResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#accessing-raw-response-data-eg-headers
        """
        return SearchResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> SearchResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#with_streaming_response
        """
        return SearchResourceWithStreamingResponse(self)

    def search(
        self,
        *,
        album_id: Optional[str] | Omit = omit,
        asset_id: Optional[str] | Omit = omit,
        bbox: Optional[str] | Omit = omit,
        center: Optional[str] | Omit = omit,
        contributor_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include: Optional[SequenceNotStr[str]] | Omit = omit,
        library_id: Optional[str] | Omit = omit,
        limit: int | Omit = omit,
        local_datetime_after: Union[str, datetime, None] | Omit = omit,
        local_datetime_before: Union[str, datetime, None] | Omit = omit,
        media_type: Optional[Literal["image", "video"]] | Omit = omit,
        page: int | Omit = omit,
        person_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        person_link: Literal["any", "face", "body"] | Omit = omit,
        query: Optional[str] | Omit = omit,
        radius: Optional[float] | Omit = omit,
        ratings: Optional[Iterable[int]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SearchResponse:
        """
        Searches for assets by content, ranked by relevance and optionally narrowed by
        structured filters. To browse by structured filters without search text or an
        image, list assets instead.

        Typed filters narrow results by album, person, contributor, rating, media type,
        date, or location. There is no typed camera or place-name filter — those terms
        go in the free-text `query`, which matches metadata text as well as what's
        visible in the photo. Indexed videos can match visible content in their stored
        display frame, as well as text (file name, metadata, and person or album names).
        Search does not analyze audio, motion, or the full clip.

        **Location filtering is by coordinate,** in two mutually-exclusive modes: a
        radius (`center` + `radius`) or a bounding box (`bbox`).

        **To find photos that look like one in the library,** pass its ID as `asset_id`
        instead of a `query`.

        Returns 422 unless a nonblank `query`, an `asset_id`, or both are provided.
        Structured filters only narrow content matches; list assets for filter-only
        browsing.

        Args:
          album_id: Return only assets in this album — the album's `album_` ID, not its name.

          asset_id: ID of an asset in this library to search by; finds assets that look like it, as
              an uploaded image would. Must be a photo: returns 422 for a video, 404 if the
              asset is not in the library or is trashed, and 409 if it has not been indexed
              for search yet. The asset itself is usually the first result.

          bbox: Bounding-box (map viewport) location filter: four comma-separated decimal-degree
              numbers `min_longitude,min_latitude,max_longitude,max_latitude`
              (west,south,east,north), e.g. `-77.1,38.9,-77.0,39.0`. A box whose
              `min_longitude` exceeds `max_longitude` crosses the antimeridian: it selects the
              band running east from `min_longitude` over ±180° to `max_longitude`, so there
              is no need to split it client-side. Longitude order is therefore significant —
              transposed corners read as a crossing viewport, not as an error. A viewport 360°
              or wider must be sent as the full range `-180,...,180,...`, which the wrapped
              form cannot express.

          center: Center point of a radius location filter: two comma-separated decimal-degree
              numbers `longitude,latitude`, e.g. `-77.05,38.95`. Supply with `radius`.
              Mutually exclusive with `bbox`.

          contributor_ids: Return only assets uploaded by any of these users (a union: each asset has one
              uploader). Pass an asset's `contributor_id`, or the `id` of an entry in the
              library's contributor list; an ID that matches no contributor adds no assets.
              Accepts up to 200 IDs, as repeated `contributor_ids` values or comma-delimited
              in one value.

          include: Opt-in expansion fields. Supported values: `metadata` (camera/EXIF/GPS and
              location names), `faces`, `bodies` (people found without a face record),
              `people`, `file_data` (a group token populating the nested `file_data` object
              with the file/provenance scalars `device_asset_id`, `device_id`,
              `file_created_at`, `file_modified_at`, `checksum`, `checksum_sha1`,
              `file_size_bytes`), and `variants` (every `asset_urls` rung beyond the lean one.
              Without it `asset_urls` carries only its lean rung — `thumbnail` for an image,
              or `thumbnail_image` for a video — so callers that render non-thumbnail variants
              or download the current rendering must pass it). Accepts multiple `include=`
              query params or a single comma-delimited value (e.g. `include=faces,people`).
              Unknown values return 422. When omitted, only the lean core is returned (`id`,
              `mime_type`, `local_datetime`, dimensions, `file_size_bytes`, `description`,
              `quality_score`, `thumbhash`, `asset_urls`, `kind`, `current_version_id`) and
              each data field above is null/absent until you request it.

          library_id: Library to search. Optional if the user has a single live (non-trashed) library;
              required when they have multiple.

          limit: Maximum number of results per page (1–200). Defaults to 20.

          local_datetime_after: Only include assets captured strictly after this instant (ISO 8601; exclusive).
              Convert a relative or natural-language date phrase ('in 2023') into an explicit
              bound before sending. `local_datetime` is the photo's wall-clock time in the
              device's own timezone. Naive values compare directly against `local_datetime`.
              Timezone-aware values: assets with a known offset are compared in UTC
              (`local_datetime - offset`); assets without an offset fall back to wall-clock
              comparison against `local_datetime`.

          local_datetime_before: Only include assets captured strictly before this instant (ISO 8601; exclusive).
              Same conversion requirement and awareness/offset semantics as
              `local_datetime_after`.

          media_type: Filter to one media class (`image` or `video`). Omit to include both images and
              videos.

          page: 1-indexed page number; increment it to fetch subsequent pages. Stop when
              `has_more` is false, even if the current page is full. Search pages by number
              rather than by cursor. A search returns only a limited number of the most
              relevant matches, not every match in the library.

          person_ids: Filter to assets where ALL of these people appear (intersection, not union), by
              a face or a body linked to them unless `person_link` says otherwise. Accepts
              multiple `person_ids=` query params or a single comma-delimited value (e.g.,
              `person_123,person_abc`). Person IDs are carried by the entries of an asset's
              `people` field (returned with `include=people`). A body match may not show their
              face, so when choosing photos of someone, prefer `person_link=face`.

          person_link: How every person in `person_ids` must appear: `any` (a face or a linked body),
              `face` (photos where their face was detected), or `body` (a linked body only).
              Requires `person_ids`. Defaults to `any`.

          query: Nonblank natural-language search text; required unless `asset_id` is provided.
              Describe what's visible in the photo — subjects, scenes, objects, activities;
              metadata text such as captions, camera names, places, and file names also
              matches.

              Resolve album and people names to IDs and pass them as `album_id` and
              `person_ids`; convert date phrases like 'in 2023' into ISO 8601 bounds on
              `local_datetime_after`/`local_datetime_before` (here, `2023-01-01` and
              `2024-01-01`). None of those belong in `query`. To filter by who uploaded the
              asset, resolve contributor names to IDs and pass them as `contributor_ids`.

          radius: Radius of the `center` location filter, in meters (greater than 0, at most
              50,000). Supply with `center`. Mutually exclusive with `bbox`.

          ratings: Return assets whose effective rating is one of these exact values. Values must
              be integers from `0` through `5`; `5` is a favorite. `0` matches every unrated
              form: an explicit zero, a null or legacy out-of-range effective rating, or an
              asset with no metadata. Accepts repeated `ratings=` parameters or one
              comma-delimited value. Omit the parameter for no rating filter.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/api/search",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "album_id": album_id,
                        "asset_id": asset_id,
                        "bbox": bbox,
                        "center": center,
                        "contributor_ids": contributor_ids,
                        "include": include,
                        "library_id": library_id,
                        "limit": limit,
                        "local_datetime_after": local_datetime_after,
                        "local_datetime_before": local_datetime_before,
                        "media_type": media_type,
                        "page": page,
                        "person_ids": person_ids,
                        "person_link": person_link,
                        "query": query,
                        "radius": radius,
                        "ratings": ratings,
                    },
                    search_search_params.SearchSearchParams,
                ),
            ),
            cast_to=SearchResponse,
        )

    def search_assets(
        self,
        *,
        include: Optional[SequenceNotStr[str]] | Omit = omit,
        album_id: Optional[str] | Omit = omit,
        asset_id: Optional[str] | Omit = omit,
        bbox: Optional[str] | Omit = omit,
        center: Optional[str] | Omit = omit,
        contributor_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        image: Optional[FileTypes] | Omit = omit,
        library_id: Optional[str] | Omit = omit,
        limit: int | Omit = omit,
        local_datetime_after: Union[str, datetime, None] | Omit = omit,
        local_datetime_before: Union[str, datetime, None] | Omit = omit,
        media_type: Optional[Literal["image", "video"]] | Omit = omit,
        page: int | Omit = omit,
        person_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        person_link: Literal["any", "face", "body"] | Omit = omit,
        query: Optional[str] | Omit = omit,
        radius: Optional[float] | Omit = omit,
        ratings: Optional[Iterable[int]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SearchResponse:
        """
        Searches for assets by content, ranked by relevance and optionally narrowed by
        structured filters. To browse by structured filters without search text or an
        image, list assets instead. An uploaded `image`, or the `asset_id` of an asset
        in the library, finds visually similar photos; when `query` is also provided,
        both count toward relevance.

        Returns 422 unless a nonblank `query`, an image (`image` or `asset_id`, not
        both), or both are provided. Structured filters only narrow content matches;
        list assets for filter-only browsing. Location filtering is by coordinate in two
        mutually-exclusive modes: a radius (`center` + `radius`) or a bounding box
        (`bbox`); it narrows results and is not a search criterion on its own.

        Args:
          include: Opt-in expansion fields. Supported values: `metadata` (camera/EXIF/GPS and
              location names), `faces`, `bodies` (people found without a face record),
              `people`, `file_data` (a group token populating the nested `file_data` object
              with the file/provenance scalars `device_asset_id`, `device_id`,
              `file_created_at`, `file_modified_at`, `checksum`, `checksum_sha1`,
              `file_size_bytes`), and `variants` (every `asset_urls` rung beyond the lean one.
              Without it `asset_urls` carries only its lean rung — `thumbnail` for an image,
              or `thumbnail_image` for a video — so callers that render non-thumbnail variants
              or download the current rendering must pass it). Accepts multiple `include=`
              query params or a single comma-delimited value (e.g. `include=faces,people`).
              Unknown values return 422. When omitted, only the lean core is returned (`id`,
              `mime_type`, `local_datetime`, dimensions, `file_size_bytes`, `description`,
              `quality_score`, `thumbhash`, `asset_urls`, `kind`, `current_version_id`) and
              each data field above is null/absent until you request it.

          album_id: Return only assets in this album — the album's `album_` ID, not its name.

          asset_id: ID of an asset in this library to search by; finds assets that look like it, as
              an uploaded image would. Must be a photo: returns 422 for a video, 404 if the
              asset is not in the library or is trashed, and 409 if it has not been indexed
              for search yet. The asset itself is usually the first result.

          bbox: Bounding-box (map viewport) location filter: four comma-separated decimal-degree
              numbers `min_longitude,min_latitude,max_longitude,max_latitude`
              (west,south,east,north), e.g. `-77.1,38.9,-77.0,39.0`. A box whose
              `min_longitude` exceeds `max_longitude` crosses the antimeridian: it selects the
              band running east from `min_longitude` over ±180° to `max_longitude`, so there
              is no need to split it client-side. Longitude order is therefore significant —
              transposed corners read as a crossing viewport, not as an error. A viewport 360°
              or wider must be sent as the full range `-180,...,180,...`, which the wrapped
              form cannot express.

          center: Center point of a radius location filter: two comma-separated decimal-degree
              numbers `longitude,latitude`, e.g. `-77.05,38.95`. Supply with `radius`.
              Mutually exclusive with `bbox`.

          contributor_ids: Return only assets uploaded by any of these users (a union: each asset has one
              uploader). Pass an asset's `contributor_id`, or the `id` of an entry in the
              library's contributor list; an ID that matches no contributor adds no assets.
              Accepts up to 200 IDs, as repeated `contributor_ids` values or comma-delimited
              in one value.

          image: Image to search by; finds visually similar photos. When `query` is also
              provided, both the text and the image count toward relevance. At most 25 MiB.
              Not with `asset_id`.

          library_id: Library to search. Optional if the user has a single live (non-trashed) library;
              required when they have multiple.

          limit: Maximum number of results per page (1–200). Defaults to 20.

          local_datetime_after: Only include assets captured strictly after this instant (ISO 8601; exclusive).
              Convert a relative or natural-language date phrase ('in 2023') into an explicit
              bound before sending. `local_datetime` is the photo's wall-clock time in the
              device's own timezone. Naive values compare directly against `local_datetime`.
              Timezone-aware values: assets with a known offset are compared in UTC
              (`local_datetime - offset`); assets without an offset fall back to wall-clock
              comparison against `local_datetime`.

          local_datetime_before: Only include assets captured strictly before this instant (ISO 8601; exclusive).
              Same conversion requirement and awareness/offset semantics as
              `local_datetime_after`.

          media_type: Which media class an asset belongs to.

              Every image format is `image` and every video format is `video`. An asset's
              class is fixed by the file originally uploaded, so an edited photo is still
              `image`.

          page: 1-indexed page number; increment it to fetch subsequent pages. Stop when
              `has_more` is false, even if the current page is full. Search pages by number
              rather than by cursor. A search returns only a limited number of the most
              relevant matches, not every match in the library.

          person_ids: Filter to assets where ALL of these people appear (intersection, not union), by
              a face or a body linked to them unless `person_link` says otherwise. Accepts
              multiple `person_ids=` form fields or a single comma-delimited value (e.g.,
              `person_123,person_abc`). Person IDs are carried by the entries of an asset's
              `people` field (returned with `include=people`). A body match may not show their
              face, so when choosing photos of someone, prefer `person_link=face`.

          person_link: How every person in `person_ids` must appear: `any` (a face or a linked body),
              `face` (photos where their face was detected), or `body` (a linked body only).
              Requires `person_ids`. Defaults to `any`.

          query: Natural-language search text; required and nonblank unless `image` or `asset_id`
              is provided. Matched against what's visible in the photo and metadata text such
              as captions, camera names, places, and file names. Album and people names belong
              in `album_id` and `person_ids`, and date ranges in
              `local_datetime_before`/`local_datetime_after`, not here.

          radius: Radius of the `center` location filter, in meters (greater than 0, at most
              50,000). Supply with `center`. Mutually exclusive with `bbox`.

          ratings: Return assets whose effective rating is one of these exact values. Values must
              be integers from `0` through `5`; `5` is a favorite. `0` matches every unrated
              form: an explicit zero, a null or legacy out-of-range effective rating, or an
              asset with no metadata. Accepts repeated `ratings=` parameters or one
              comma-delimited value. Omit the parameter for no rating filter.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        body = deepcopy_with_paths(
            {
                "album_id": album_id,
                "asset_id": asset_id,
                "bbox": bbox,
                "center": center,
                "contributor_ids": contributor_ids,
                "image": image,
                "library_id": library_id,
                "limit": limit,
                "local_datetime_after": local_datetime_after,
                "local_datetime_before": local_datetime_before,
                "media_type": media_type,
                "page": page,
                "person_ids": person_ids,
                "person_link": person_link,
                "query": query,
                "radius": radius,
                "ratings": ratings,
            },
            [["image"]],
        )
        files = extract_files(cast(Mapping[str, object], body), paths=[["image"]])
        # It should be noted that the actual Content-Type header that will be
        # sent to the server will contain a `boundary` parameter, e.g.
        # multipart/form-data; boundary=---abc--
        extra_headers = {"Content-Type": "multipart/form-data", **(extra_headers or {})}
        return self._post(
            "/api/search",
            body=maybe_transform(body, search_search_assets_params.SearchSearchAssetsParams),
            files=files,
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform({"include": include}, search_search_assets_params.SearchSearchAssetsParams),
            ),
            cast_to=SearchResponse,
        )


class AsyncSearchResource(AsyncAPIResource):
    """
    Content-based search over a library's assets, with album, person, date, and location filters.
    """

    @cached_property
    def with_raw_response(self) -> AsyncSearchResourceWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#accessing-raw-response-data-eg-headers
        """
        return AsyncSearchResourceWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncSearchResourceWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/gumnut-ai/photos-sdk-python#with_streaming_response
        """
        return AsyncSearchResourceWithStreamingResponse(self)

    async def search(
        self,
        *,
        album_id: Optional[str] | Omit = omit,
        asset_id: Optional[str] | Omit = omit,
        bbox: Optional[str] | Omit = omit,
        center: Optional[str] | Omit = omit,
        contributor_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        include: Optional[SequenceNotStr[str]] | Omit = omit,
        library_id: Optional[str] | Omit = omit,
        limit: int | Omit = omit,
        local_datetime_after: Union[str, datetime, None] | Omit = omit,
        local_datetime_before: Union[str, datetime, None] | Omit = omit,
        media_type: Optional[Literal["image", "video"]] | Omit = omit,
        page: int | Omit = omit,
        person_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        person_link: Literal["any", "face", "body"] | Omit = omit,
        query: Optional[str] | Omit = omit,
        radius: Optional[float] | Omit = omit,
        ratings: Optional[Iterable[int]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SearchResponse:
        """
        Searches for assets by content, ranked by relevance and optionally narrowed by
        structured filters. To browse by structured filters without search text or an
        image, list assets instead.

        Typed filters narrow results by album, person, contributor, rating, media type,
        date, or location. There is no typed camera or place-name filter — those terms
        go in the free-text `query`, which matches metadata text as well as what's
        visible in the photo. Indexed videos can match visible content in their stored
        display frame, as well as text (file name, metadata, and person or album names).
        Search does not analyze audio, motion, or the full clip.

        **Location filtering is by coordinate,** in two mutually-exclusive modes: a
        radius (`center` + `radius`) or a bounding box (`bbox`).

        **To find photos that look like one in the library,** pass its ID as `asset_id`
        instead of a `query`.

        Returns 422 unless a nonblank `query`, an `asset_id`, or both are provided.
        Structured filters only narrow content matches; list assets for filter-only
        browsing.

        Args:
          album_id: Return only assets in this album — the album's `album_` ID, not its name.

          asset_id: ID of an asset in this library to search by; finds assets that look like it, as
              an uploaded image would. Must be a photo: returns 422 for a video, 404 if the
              asset is not in the library or is trashed, and 409 if it has not been indexed
              for search yet. The asset itself is usually the first result.

          bbox: Bounding-box (map viewport) location filter: four comma-separated decimal-degree
              numbers `min_longitude,min_latitude,max_longitude,max_latitude`
              (west,south,east,north), e.g. `-77.1,38.9,-77.0,39.0`. A box whose
              `min_longitude` exceeds `max_longitude` crosses the antimeridian: it selects the
              band running east from `min_longitude` over ±180° to `max_longitude`, so there
              is no need to split it client-side. Longitude order is therefore significant —
              transposed corners read as a crossing viewport, not as an error. A viewport 360°
              or wider must be sent as the full range `-180,...,180,...`, which the wrapped
              form cannot express.

          center: Center point of a radius location filter: two comma-separated decimal-degree
              numbers `longitude,latitude`, e.g. `-77.05,38.95`. Supply with `radius`.
              Mutually exclusive with `bbox`.

          contributor_ids: Return only assets uploaded by any of these users (a union: each asset has one
              uploader). Pass an asset's `contributor_id`, or the `id` of an entry in the
              library's contributor list; an ID that matches no contributor adds no assets.
              Accepts up to 200 IDs, as repeated `contributor_ids` values or comma-delimited
              in one value.

          include: Opt-in expansion fields. Supported values: `metadata` (camera/EXIF/GPS and
              location names), `faces`, `bodies` (people found without a face record),
              `people`, `file_data` (a group token populating the nested `file_data` object
              with the file/provenance scalars `device_asset_id`, `device_id`,
              `file_created_at`, `file_modified_at`, `checksum`, `checksum_sha1`,
              `file_size_bytes`), and `variants` (every `asset_urls` rung beyond the lean one.
              Without it `asset_urls` carries only its lean rung — `thumbnail` for an image,
              or `thumbnail_image` for a video — so callers that render non-thumbnail variants
              or download the current rendering must pass it). Accepts multiple `include=`
              query params or a single comma-delimited value (e.g. `include=faces,people`).
              Unknown values return 422. When omitted, only the lean core is returned (`id`,
              `mime_type`, `local_datetime`, dimensions, `file_size_bytes`, `description`,
              `quality_score`, `thumbhash`, `asset_urls`, `kind`, `current_version_id`) and
              each data field above is null/absent until you request it.

          library_id: Library to search. Optional if the user has a single live (non-trashed) library;
              required when they have multiple.

          limit: Maximum number of results per page (1–200). Defaults to 20.

          local_datetime_after: Only include assets captured strictly after this instant (ISO 8601; exclusive).
              Convert a relative or natural-language date phrase ('in 2023') into an explicit
              bound before sending. `local_datetime` is the photo's wall-clock time in the
              device's own timezone. Naive values compare directly against `local_datetime`.
              Timezone-aware values: assets with a known offset are compared in UTC
              (`local_datetime - offset`); assets without an offset fall back to wall-clock
              comparison against `local_datetime`.

          local_datetime_before: Only include assets captured strictly before this instant (ISO 8601; exclusive).
              Same conversion requirement and awareness/offset semantics as
              `local_datetime_after`.

          media_type: Filter to one media class (`image` or `video`). Omit to include both images and
              videos.

          page: 1-indexed page number; increment it to fetch subsequent pages. Stop when
              `has_more` is false, even if the current page is full. Search pages by number
              rather than by cursor. A search returns only a limited number of the most
              relevant matches, not every match in the library.

          person_ids: Filter to assets where ALL of these people appear (intersection, not union), by
              a face or a body linked to them unless `person_link` says otherwise. Accepts
              multiple `person_ids=` query params or a single comma-delimited value (e.g.,
              `person_123,person_abc`). Person IDs are carried by the entries of an asset's
              `people` field (returned with `include=people`). A body match may not show their
              face, so when choosing photos of someone, prefer `person_link=face`.

          person_link: How every person in `person_ids` must appear: `any` (a face or a linked body),
              `face` (photos where their face was detected), or `body` (a linked body only).
              Requires `person_ids`. Defaults to `any`.

          query: Nonblank natural-language search text; required unless `asset_id` is provided.
              Describe what's visible in the photo — subjects, scenes, objects, activities;
              metadata text such as captions, camera names, places, and file names also
              matches.

              Resolve album and people names to IDs and pass them as `album_id` and
              `person_ids`; convert date phrases like 'in 2023' into ISO 8601 bounds on
              `local_datetime_after`/`local_datetime_before` (here, `2023-01-01` and
              `2024-01-01`). None of those belong in `query`. To filter by who uploaded the
              asset, resolve contributor names to IDs and pass them as `contributor_ids`.

          radius: Radius of the `center` location filter, in meters (greater than 0, at most
              50,000). Supply with `center`. Mutually exclusive with `bbox`.

          ratings: Return assets whose effective rating is one of these exact values. Values must
              be integers from `0` through `5`; `5` is a favorite. `0` matches every unrated
              form: an explicit zero, a null or legacy out-of-range effective rating, or an
              asset with no metadata. Accepts repeated `ratings=` parameters or one
              comma-delimited value. Omit the parameter for no rating filter.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/api/search",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "album_id": album_id,
                        "asset_id": asset_id,
                        "bbox": bbox,
                        "center": center,
                        "contributor_ids": contributor_ids,
                        "include": include,
                        "library_id": library_id,
                        "limit": limit,
                        "local_datetime_after": local_datetime_after,
                        "local_datetime_before": local_datetime_before,
                        "media_type": media_type,
                        "page": page,
                        "person_ids": person_ids,
                        "person_link": person_link,
                        "query": query,
                        "radius": radius,
                        "ratings": ratings,
                    },
                    search_search_params.SearchSearchParams,
                ),
            ),
            cast_to=SearchResponse,
        )

    async def search_assets(
        self,
        *,
        include: Optional[SequenceNotStr[str]] | Omit = omit,
        album_id: Optional[str] | Omit = omit,
        asset_id: Optional[str] | Omit = omit,
        bbox: Optional[str] | Omit = omit,
        center: Optional[str] | Omit = omit,
        contributor_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        image: Optional[FileTypes] | Omit = omit,
        library_id: Optional[str] | Omit = omit,
        limit: int | Omit = omit,
        local_datetime_after: Union[str, datetime, None] | Omit = omit,
        local_datetime_before: Union[str, datetime, None] | Omit = omit,
        media_type: Optional[Literal["image", "video"]] | Omit = omit,
        page: int | Omit = omit,
        person_ids: Optional[SequenceNotStr[str]] | Omit = omit,
        person_link: Literal["any", "face", "body"] | Omit = omit,
        query: Optional[str] | Omit = omit,
        radius: Optional[float] | Omit = omit,
        ratings: Optional[Iterable[int]] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SearchResponse:
        """
        Searches for assets by content, ranked by relevance and optionally narrowed by
        structured filters. To browse by structured filters without search text or an
        image, list assets instead. An uploaded `image`, or the `asset_id` of an asset
        in the library, finds visually similar photos; when `query` is also provided,
        both count toward relevance.

        Returns 422 unless a nonblank `query`, an image (`image` or `asset_id`, not
        both), or both are provided. Structured filters only narrow content matches;
        list assets for filter-only browsing. Location filtering is by coordinate in two
        mutually-exclusive modes: a radius (`center` + `radius`) or a bounding box
        (`bbox`); it narrows results and is not a search criterion on its own.

        Args:
          include: Opt-in expansion fields. Supported values: `metadata` (camera/EXIF/GPS and
              location names), `faces`, `bodies` (people found without a face record),
              `people`, `file_data` (a group token populating the nested `file_data` object
              with the file/provenance scalars `device_asset_id`, `device_id`,
              `file_created_at`, `file_modified_at`, `checksum`, `checksum_sha1`,
              `file_size_bytes`), and `variants` (every `asset_urls` rung beyond the lean one.
              Without it `asset_urls` carries only its lean rung — `thumbnail` for an image,
              or `thumbnail_image` for a video — so callers that render non-thumbnail variants
              or download the current rendering must pass it). Accepts multiple `include=`
              query params or a single comma-delimited value (e.g. `include=faces,people`).
              Unknown values return 422. When omitted, only the lean core is returned (`id`,
              `mime_type`, `local_datetime`, dimensions, `file_size_bytes`, `description`,
              `quality_score`, `thumbhash`, `asset_urls`, `kind`, `current_version_id`) and
              each data field above is null/absent until you request it.

          album_id: Return only assets in this album — the album's `album_` ID, not its name.

          asset_id: ID of an asset in this library to search by; finds assets that look like it, as
              an uploaded image would. Must be a photo: returns 422 for a video, 404 if the
              asset is not in the library or is trashed, and 409 if it has not been indexed
              for search yet. The asset itself is usually the first result.

          bbox: Bounding-box (map viewport) location filter: four comma-separated decimal-degree
              numbers `min_longitude,min_latitude,max_longitude,max_latitude`
              (west,south,east,north), e.g. `-77.1,38.9,-77.0,39.0`. A box whose
              `min_longitude` exceeds `max_longitude` crosses the antimeridian: it selects the
              band running east from `min_longitude` over ±180° to `max_longitude`, so there
              is no need to split it client-side. Longitude order is therefore significant —
              transposed corners read as a crossing viewport, not as an error. A viewport 360°
              or wider must be sent as the full range `-180,...,180,...`, which the wrapped
              form cannot express.

          center: Center point of a radius location filter: two comma-separated decimal-degree
              numbers `longitude,latitude`, e.g. `-77.05,38.95`. Supply with `radius`.
              Mutually exclusive with `bbox`.

          contributor_ids: Return only assets uploaded by any of these users (a union: each asset has one
              uploader). Pass an asset's `contributor_id`, or the `id` of an entry in the
              library's contributor list; an ID that matches no contributor adds no assets.
              Accepts up to 200 IDs, as repeated `contributor_ids` values or comma-delimited
              in one value.

          image: Image to search by; finds visually similar photos. When `query` is also
              provided, both the text and the image count toward relevance. At most 25 MiB.
              Not with `asset_id`.

          library_id: Library to search. Optional if the user has a single live (non-trashed) library;
              required when they have multiple.

          limit: Maximum number of results per page (1–200). Defaults to 20.

          local_datetime_after: Only include assets captured strictly after this instant (ISO 8601; exclusive).
              Convert a relative or natural-language date phrase ('in 2023') into an explicit
              bound before sending. `local_datetime` is the photo's wall-clock time in the
              device's own timezone. Naive values compare directly against `local_datetime`.
              Timezone-aware values: assets with a known offset are compared in UTC
              (`local_datetime - offset`); assets without an offset fall back to wall-clock
              comparison against `local_datetime`.

          local_datetime_before: Only include assets captured strictly before this instant (ISO 8601; exclusive).
              Same conversion requirement and awareness/offset semantics as
              `local_datetime_after`.

          media_type: Which media class an asset belongs to.

              Every image format is `image` and every video format is `video`. An asset's
              class is fixed by the file originally uploaded, so an edited photo is still
              `image`.

          page: 1-indexed page number; increment it to fetch subsequent pages. Stop when
              `has_more` is false, even if the current page is full. Search pages by number
              rather than by cursor. A search returns only a limited number of the most
              relevant matches, not every match in the library.

          person_ids: Filter to assets where ALL of these people appear (intersection, not union), by
              a face or a body linked to them unless `person_link` says otherwise. Accepts
              multiple `person_ids=` form fields or a single comma-delimited value (e.g.,
              `person_123,person_abc`). Person IDs are carried by the entries of an asset's
              `people` field (returned with `include=people`). A body match may not show their
              face, so when choosing photos of someone, prefer `person_link=face`.

          person_link: How every person in `person_ids` must appear: `any` (a face or a linked body),
              `face` (photos where their face was detected), or `body` (a linked body only).
              Requires `person_ids`. Defaults to `any`.

          query: Natural-language search text; required and nonblank unless `image` or `asset_id`
              is provided. Matched against what's visible in the photo and metadata text such
              as captions, camera names, places, and file names. Album and people names belong
              in `album_id` and `person_ids`, and date ranges in
              `local_datetime_before`/`local_datetime_after`, not here.

          radius: Radius of the `center` location filter, in meters (greater than 0, at most
              50,000). Supply with `center`. Mutually exclusive with `bbox`.

          ratings: Return assets whose effective rating is one of these exact values. Values must
              be integers from `0` through `5`; `5` is a favorite. `0` matches every unrated
              form: an explicit zero, a null or legacy out-of-range effective rating, or an
              asset with no metadata. Accepts repeated `ratings=` parameters or one
              comma-delimited value. Omit the parameter for no rating filter.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        body = deepcopy_with_paths(
            {
                "album_id": album_id,
                "asset_id": asset_id,
                "bbox": bbox,
                "center": center,
                "contributor_ids": contributor_ids,
                "image": image,
                "library_id": library_id,
                "limit": limit,
                "local_datetime_after": local_datetime_after,
                "local_datetime_before": local_datetime_before,
                "media_type": media_type,
                "page": page,
                "person_ids": person_ids,
                "person_link": person_link,
                "query": query,
                "radius": radius,
                "ratings": ratings,
            },
            [["image"]],
        )
        files = extract_files(cast(Mapping[str, object], body), paths=[["image"]])
        # It should be noted that the actual Content-Type header that will be
        # sent to the server will contain a `boundary` parameter, e.g.
        # multipart/form-data; boundary=---abc--
        extra_headers = {"Content-Type": "multipart/form-data", **(extra_headers or {})}
        return await self._post(
            "/api/search",
            body=await async_maybe_transform(body, search_search_assets_params.SearchSearchAssetsParams),
            files=files,
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"include": include}, search_search_assets_params.SearchSearchAssetsParams
                ),
            ),
            cast_to=SearchResponse,
        )


class SearchResourceWithRawResponse:
    def __init__(self, search: SearchResource) -> None:
        self._search = search

        self.search = to_raw_response_wrapper(
            search.search,
        )
        self.search_assets = to_raw_response_wrapper(
            search.search_assets,
        )


class AsyncSearchResourceWithRawResponse:
    def __init__(self, search: AsyncSearchResource) -> None:
        self._search = search

        self.search = async_to_raw_response_wrapper(
            search.search,
        )
        self.search_assets = async_to_raw_response_wrapper(
            search.search_assets,
        )


class SearchResourceWithStreamingResponse:
    def __init__(self, search: SearchResource) -> None:
        self._search = search

        self.search = to_streamed_response_wrapper(
            search.search,
        )
        self.search_assets = to_streamed_response_wrapper(
            search.search_assets,
        )


class AsyncSearchResourceWithStreamingResponse:
    def __init__(self, search: AsyncSearchResource) -> None:
        self._search = search

        self.search = async_to_streamed_response_wrapper(
            search.search,
        )
        self.search_assets = async_to_streamed_response_wrapper(
            search.search_assets,
        )
