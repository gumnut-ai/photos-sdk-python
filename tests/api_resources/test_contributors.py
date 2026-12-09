# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from gumnut import Gumnut, AsyncGumnut
from tests.utils import assert_matches_type
from gumnut.types import ContributorResponse
from gumnut.pagination import SyncCursorPage, AsyncCursorPage

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestContributors:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_list(self, client: Gumnut) -> None:
        contributor = client.contributors.list()
        assert_matches_type(SyncCursorPage[ContributorResponse], contributor, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Gumnut) -> None:
        contributor = client.contributors.list(
            album_id="album_id",
            library_id="library_id",
            limit=1,
            starting_after_id="starting_after_id",
        )
        assert_matches_type(SyncCursorPage[ContributorResponse], contributor, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Gumnut) -> None:
        response = client.contributors.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        contributor = response.parse()
        assert_matches_type(SyncCursorPage[ContributorResponse], contributor, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Gumnut) -> None:
        with client.contributors.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            contributor = response.parse()
            assert_matches_type(SyncCursorPage[ContributorResponse], contributor, path=["response"])

        assert cast(Any, response.is_closed) is True


class TestAsyncContributors:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_list(self, async_client: AsyncGumnut) -> None:
        contributor = await async_client.contributors.list()
        assert_matches_type(AsyncCursorPage[ContributorResponse], contributor, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncGumnut) -> None:
        contributor = await async_client.contributors.list(
            album_id="album_id",
            library_id="library_id",
            limit=1,
            starting_after_id="starting_after_id",
        )
        assert_matches_type(AsyncCursorPage[ContributorResponse], contributor, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncGumnut) -> None:
        response = await async_client.contributors.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        contributor = await response.parse()
        assert_matches_type(AsyncCursorPage[ContributorResponse], contributor, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncGumnut) -> None:
        async with async_client.contributors.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            contributor = await response.parse()
            assert_matches_type(AsyncCursorPage[ContributorResponse], contributor, path=["response"])

        assert cast(Any, response.is_closed) is True
