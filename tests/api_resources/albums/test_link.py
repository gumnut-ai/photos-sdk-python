# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from gumnut import Gumnut, AsyncGumnut
from tests.utils import assert_matches_type
from gumnut._utils import parse_datetime
from gumnut.types.albums import (
    AlbumLinkResponse,
    AlbumLinkJoinResponse,
    AlbumLinkPreviewResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestLink:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Gumnut) -> None:
        link = client.albums.link.create(
            "album_id",
        )
        assert_matches_type(AlbumLinkResponse, link, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Gumnut) -> None:
        response = client.albums.link.with_raw_response.create(
            "album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        link = response.parse()
        assert_matches_type(AlbumLinkResponse, link, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Gumnut) -> None:
        with client.albums.link.with_streaming_response.create(
            "album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            link = response.parse()
            assert_matches_type(AlbumLinkResponse, link, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_create(self, client: Gumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            client.albums.link.with_raw_response.create(
                "",
            )

    @parametrize
    def test_method_retrieve(self, client: Gumnut) -> None:
        link = client.albums.link.retrieve(
            "album_id",
        )
        assert_matches_type(AlbumLinkResponse, link, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Gumnut) -> None:
        response = client.albums.link.with_raw_response.retrieve(
            "album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        link = response.parse()
        assert_matches_type(AlbumLinkResponse, link, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Gumnut) -> None:
        with client.albums.link.with_streaming_response.retrieve(
            "album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            link = response.parse()
            assert_matches_type(AlbumLinkResponse, link, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Gumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            client.albums.link.with_raw_response.retrieve(
                "",
            )

    @parametrize
    def test_method_update(self, client: Gumnut) -> None:
        link = client.albums.link.update(
            album_id="album_id",
        )
        assert_matches_type(AlbumLinkResponse, link, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Gumnut) -> None:
        link = client.albums.link.update(
            album_id="album_id",
            add_photos_enabled=True,
            expires_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            link_enabled=True,
        )
        assert_matches_type(AlbumLinkResponse, link, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Gumnut) -> None:
        response = client.albums.link.with_raw_response.update(
            album_id="album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        link = response.parse()
        assert_matches_type(AlbumLinkResponse, link, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Gumnut) -> None:
        with client.albums.link.with_streaming_response.update(
            album_id="album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            link = response.parse()
            assert_matches_type(AlbumLinkResponse, link, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Gumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            client.albums.link.with_raw_response.update(
                album_id="",
            )

    @parametrize
    def test_method_join(self, client: Gumnut) -> None:
        link = client.albums.link.join(
            album_id="album_id",
            secret="x",
        )
        assert_matches_type(AlbumLinkJoinResponse, link, path=["response"])

    @parametrize
    def test_raw_response_join(self, client: Gumnut) -> None:
        response = client.albums.link.with_raw_response.join(
            album_id="album_id",
            secret="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        link = response.parse()
        assert_matches_type(AlbumLinkJoinResponse, link, path=["response"])

    @parametrize
    def test_streaming_response_join(self, client: Gumnut) -> None:
        with client.albums.link.with_streaming_response.join(
            album_id="album_id",
            secret="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            link = response.parse()
            assert_matches_type(AlbumLinkJoinResponse, link, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_join(self, client: Gumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            client.albums.link.with_raw_response.join(
                album_id="",
                secret="x",
            )

    @parametrize
    def test_method_preview(self, client: Gumnut) -> None:
        link = client.albums.link.preview(
            album_id="album_id",
            secret="x",
        )
        assert_matches_type(AlbumLinkPreviewResponse, link, path=["response"])

    @parametrize
    def test_raw_response_preview(self, client: Gumnut) -> None:
        response = client.albums.link.with_raw_response.preview(
            album_id="album_id",
            secret="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        link = response.parse()
        assert_matches_type(AlbumLinkPreviewResponse, link, path=["response"])

    @parametrize
    def test_streaming_response_preview(self, client: Gumnut) -> None:
        with client.albums.link.with_streaming_response.preview(
            album_id="album_id",
            secret="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            link = response.parse()
            assert_matches_type(AlbumLinkPreviewResponse, link, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_preview(self, client: Gumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            client.albums.link.with_raw_response.preview(
                album_id="",
                secret="x",
            )

    @parametrize
    def test_method_reset(self, client: Gumnut) -> None:
        link = client.albums.link.reset(
            "album_id",
        )
        assert_matches_type(AlbumLinkResponse, link, path=["response"])

    @parametrize
    def test_raw_response_reset(self, client: Gumnut) -> None:
        response = client.albums.link.with_raw_response.reset(
            "album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        link = response.parse()
        assert_matches_type(AlbumLinkResponse, link, path=["response"])

    @parametrize
    def test_streaming_response_reset(self, client: Gumnut) -> None:
        with client.albums.link.with_streaming_response.reset(
            "album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            link = response.parse()
            assert_matches_type(AlbumLinkResponse, link, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_reset(self, client: Gumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            client.albums.link.with_raw_response.reset(
                "",
            )


class TestAsyncLink:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncGumnut) -> None:
        link = await async_client.albums.link.create(
            "album_id",
        )
        assert_matches_type(AlbumLinkResponse, link, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncGumnut) -> None:
        response = await async_client.albums.link.with_raw_response.create(
            "album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        link = await response.parse()
        assert_matches_type(AlbumLinkResponse, link, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncGumnut) -> None:
        async with async_client.albums.link.with_streaming_response.create(
            "album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            link = await response.parse()
            assert_matches_type(AlbumLinkResponse, link, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_create(self, async_client: AsyncGumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            await async_client.albums.link.with_raw_response.create(
                "",
            )

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncGumnut) -> None:
        link = await async_client.albums.link.retrieve(
            "album_id",
        )
        assert_matches_type(AlbumLinkResponse, link, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncGumnut) -> None:
        response = await async_client.albums.link.with_raw_response.retrieve(
            "album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        link = await response.parse()
        assert_matches_type(AlbumLinkResponse, link, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncGumnut) -> None:
        async with async_client.albums.link.with_streaming_response.retrieve(
            "album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            link = await response.parse()
            assert_matches_type(AlbumLinkResponse, link, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncGumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            await async_client.albums.link.with_raw_response.retrieve(
                "",
            )

    @parametrize
    async def test_method_update(self, async_client: AsyncGumnut) -> None:
        link = await async_client.albums.link.update(
            album_id="album_id",
        )
        assert_matches_type(AlbumLinkResponse, link, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncGumnut) -> None:
        link = await async_client.albums.link.update(
            album_id="album_id",
            add_photos_enabled=True,
            expires_at=parse_datetime("2019-12-27T18:11:19.117Z"),
            link_enabled=True,
        )
        assert_matches_type(AlbumLinkResponse, link, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncGumnut) -> None:
        response = await async_client.albums.link.with_raw_response.update(
            album_id="album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        link = await response.parse()
        assert_matches_type(AlbumLinkResponse, link, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncGumnut) -> None:
        async with async_client.albums.link.with_streaming_response.update(
            album_id="album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            link = await response.parse()
            assert_matches_type(AlbumLinkResponse, link, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncGumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            await async_client.albums.link.with_raw_response.update(
                album_id="",
            )

    @parametrize
    async def test_method_join(self, async_client: AsyncGumnut) -> None:
        link = await async_client.albums.link.join(
            album_id="album_id",
            secret="x",
        )
        assert_matches_type(AlbumLinkJoinResponse, link, path=["response"])

    @parametrize
    async def test_raw_response_join(self, async_client: AsyncGumnut) -> None:
        response = await async_client.albums.link.with_raw_response.join(
            album_id="album_id",
            secret="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        link = await response.parse()
        assert_matches_type(AlbumLinkJoinResponse, link, path=["response"])

    @parametrize
    async def test_streaming_response_join(self, async_client: AsyncGumnut) -> None:
        async with async_client.albums.link.with_streaming_response.join(
            album_id="album_id",
            secret="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            link = await response.parse()
            assert_matches_type(AlbumLinkJoinResponse, link, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_join(self, async_client: AsyncGumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            await async_client.albums.link.with_raw_response.join(
                album_id="",
                secret="x",
            )

    @parametrize
    async def test_method_preview(self, async_client: AsyncGumnut) -> None:
        link = await async_client.albums.link.preview(
            album_id="album_id",
            secret="x",
        )
        assert_matches_type(AlbumLinkPreviewResponse, link, path=["response"])

    @parametrize
    async def test_raw_response_preview(self, async_client: AsyncGumnut) -> None:
        response = await async_client.albums.link.with_raw_response.preview(
            album_id="album_id",
            secret="x",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        link = await response.parse()
        assert_matches_type(AlbumLinkPreviewResponse, link, path=["response"])

    @parametrize
    async def test_streaming_response_preview(self, async_client: AsyncGumnut) -> None:
        async with async_client.albums.link.with_streaming_response.preview(
            album_id="album_id",
            secret="x",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            link = await response.parse()
            assert_matches_type(AlbumLinkPreviewResponse, link, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_preview(self, async_client: AsyncGumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            await async_client.albums.link.with_raw_response.preview(
                album_id="",
                secret="x",
            )

    @parametrize
    async def test_method_reset(self, async_client: AsyncGumnut) -> None:
        link = await async_client.albums.link.reset(
            "album_id",
        )
        assert_matches_type(AlbumLinkResponse, link, path=["response"])

    @parametrize
    async def test_raw_response_reset(self, async_client: AsyncGumnut) -> None:
        response = await async_client.albums.link.with_raw_response.reset(
            "album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        link = await response.parse()
        assert_matches_type(AlbumLinkResponse, link, path=["response"])

    @parametrize
    async def test_streaming_response_reset(self, async_client: AsyncGumnut) -> None:
        async with async_client.albums.link.with_streaming_response.reset(
            "album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            link = await response.parse()
            assert_matches_type(AlbumLinkResponse, link, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_reset(self, async_client: AsyncGumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            await async_client.albums.link.with_raw_response.reset(
                "",
            )
