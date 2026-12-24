# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from gumnut import Gumnut, AsyncGumnut
from tests.utils import assert_matches_type
from gumnut.types import AlbumResponse
from gumnut.pagination import SyncCursorPage, AsyncCursorPage
from gumnut.types.shared import DeletionResponse

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestAlbums:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_create(self, client: Gumnut) -> None:
        album = client.albums.create()
        assert_matches_type(AlbumResponse, album, path=["response"])

    @parametrize
    def test_method_create_with_all_params(self, client: Gumnut) -> None:
        album = client.albums.create(
            description="description",
            library_id="library_id",
            name="x",
        )
        assert_matches_type(AlbumResponse, album, path=["response"])

    @parametrize
    def test_raw_response_create(self, client: Gumnut) -> None:
        response = client.albums.with_raw_response.create()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        album = response.parse()
        assert_matches_type(AlbumResponse, album, path=["response"])

    @parametrize
    def test_streaming_response_create(self, client: Gumnut) -> None:
        with client.albums.with_streaming_response.create() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            album = response.parse()
            assert_matches_type(AlbumResponse, album, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_retrieve(self, client: Gumnut) -> None:
        album = client.albums.retrieve(
            "album_id",
        )
        assert_matches_type(AlbumResponse, album, path=["response"])

    @parametrize
    def test_raw_response_retrieve(self, client: Gumnut) -> None:
        response = client.albums.with_raw_response.retrieve(
            "album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        album = response.parse()
        assert_matches_type(AlbumResponse, album, path=["response"])

    @parametrize
    def test_streaming_response_retrieve(self, client: Gumnut) -> None:
        with client.albums.with_streaming_response.retrieve(
            "album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            album = response.parse()
            assert_matches_type(AlbumResponse, album, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_retrieve(self, client: Gumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            client.albums.with_raw_response.retrieve(
                "",
            )

    @parametrize
    def test_method_update(self, client: Gumnut) -> None:
        album = client.albums.update(
            album_id="album_id",
        )
        assert_matches_type(AlbumResponse, album, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Gumnut) -> None:
        album = client.albums.update(
            album_id="album_id",
            album_cover_asset_id="album_cover_asset_id",
            description="description",
            name="x",
        )
        assert_matches_type(AlbumResponse, album, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Gumnut) -> None:
        response = client.albums.with_raw_response.update(
            album_id="album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        album = response.parse()
        assert_matches_type(AlbumResponse, album, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Gumnut) -> None:
        with client.albums.with_streaming_response.update(
            album_id="album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            album = response.parse()
            assert_matches_type(AlbumResponse, album, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Gumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            client.albums.with_raw_response.update(
                album_id="",
            )

    @parametrize
    def test_method_list(self, client: Gumnut) -> None:
        album = client.albums.list()
        assert_matches_type(SyncCursorPage[AlbumResponse], album, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Gumnut) -> None:
        album = client.albums.list(
            asset_id="asset_id",
            ids=["string", "string"],
            library_id="library_id",
            limit=1,
            name="name",
            order="asc",
            sort="created_at",
            starting_after_id="starting_after_id",
            state="live",
        )
        assert_matches_type(SyncCursorPage[AlbumResponse], album, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Gumnut) -> None:
        response = client.albums.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        album = response.parse()
        assert_matches_type(SyncCursorPage[AlbumResponse], album, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Gumnut) -> None:
        with client.albums.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            album = response.parse()
            assert_matches_type(SyncCursorPage[AlbumResponse], album, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_method_delete(self, client: Gumnut) -> None:
        album = client.albums.delete(
            "album_id",
        )
        assert_matches_type(DeletionResponse, album, path=["response"])

    @parametrize
    def test_raw_response_delete(self, client: Gumnut) -> None:
        response = client.albums.with_raw_response.delete(
            "album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        album = response.parse()
        assert_matches_type(DeletionResponse, album, path=["response"])

    @parametrize
    def test_streaming_response_delete(self, client: Gumnut) -> None:
        with client.albums.with_streaming_response.delete(
            "album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            album = response.parse()
            assert_matches_type(DeletionResponse, album, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_delete(self, client: Gumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            client.albums.with_raw_response.delete(
                "",
            )

    @parametrize
    def test_method_restore(self, client: Gumnut) -> None:
        album = client.albums.restore(
            "album_id",
        )
        assert_matches_type(AlbumResponse, album, path=["response"])

    @parametrize
    def test_raw_response_restore(self, client: Gumnut) -> None:
        response = client.albums.with_raw_response.restore(
            "album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        album = response.parse()
        assert_matches_type(AlbumResponse, album, path=["response"])

    @parametrize
    def test_streaming_response_restore(self, client: Gumnut) -> None:
        with client.albums.with_streaming_response.restore(
            "album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            album = response.parse()
            assert_matches_type(AlbumResponse, album, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_restore(self, client: Gumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            client.albums.with_raw_response.restore(
                "",
            )

    @parametrize
    def test_method_trash(self, client: Gumnut) -> None:
        album = client.albums.trash(
            "album_id",
        )
        assert_matches_type(DeletionResponse, album, path=["response"])

    @parametrize
    def test_raw_response_trash(self, client: Gumnut) -> None:
        response = client.albums.with_raw_response.trash(
            "album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        album = response.parse()
        assert_matches_type(DeletionResponse, album, path=["response"])

    @parametrize
    def test_streaming_response_trash(self, client: Gumnut) -> None:
        with client.albums.with_streaming_response.trash(
            "album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            album = response.parse()
            assert_matches_type(DeletionResponse, album, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_trash(self, client: Gumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            client.albums.with_raw_response.trash(
                "",
            )


class TestAsyncAlbums:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_create(self, async_client: AsyncGumnut) -> None:
        album = await async_client.albums.create()
        assert_matches_type(AlbumResponse, album, path=["response"])

    @parametrize
    async def test_method_create_with_all_params(self, async_client: AsyncGumnut) -> None:
        album = await async_client.albums.create(
            description="description",
            library_id="library_id",
            name="x",
        )
        assert_matches_type(AlbumResponse, album, path=["response"])

    @parametrize
    async def test_raw_response_create(self, async_client: AsyncGumnut) -> None:
        response = await async_client.albums.with_raw_response.create()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        album = await response.parse()
        assert_matches_type(AlbumResponse, album, path=["response"])

    @parametrize
    async def test_streaming_response_create(self, async_client: AsyncGumnut) -> None:
        async with async_client.albums.with_streaming_response.create() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            album = await response.parse()
            assert_matches_type(AlbumResponse, album, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_retrieve(self, async_client: AsyncGumnut) -> None:
        album = await async_client.albums.retrieve(
            "album_id",
        )
        assert_matches_type(AlbumResponse, album, path=["response"])

    @parametrize
    async def test_raw_response_retrieve(self, async_client: AsyncGumnut) -> None:
        response = await async_client.albums.with_raw_response.retrieve(
            "album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        album = await response.parse()
        assert_matches_type(AlbumResponse, album, path=["response"])

    @parametrize
    async def test_streaming_response_retrieve(self, async_client: AsyncGumnut) -> None:
        async with async_client.albums.with_streaming_response.retrieve(
            "album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            album = await response.parse()
            assert_matches_type(AlbumResponse, album, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_retrieve(self, async_client: AsyncGumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            await async_client.albums.with_raw_response.retrieve(
                "",
            )

    @parametrize
    async def test_method_update(self, async_client: AsyncGumnut) -> None:
        album = await async_client.albums.update(
            album_id="album_id",
        )
        assert_matches_type(AlbumResponse, album, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncGumnut) -> None:
        album = await async_client.albums.update(
            album_id="album_id",
            album_cover_asset_id="album_cover_asset_id",
            description="description",
            name="x",
        )
        assert_matches_type(AlbumResponse, album, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncGumnut) -> None:
        response = await async_client.albums.with_raw_response.update(
            album_id="album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        album = await response.parse()
        assert_matches_type(AlbumResponse, album, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncGumnut) -> None:
        async with async_client.albums.with_streaming_response.update(
            album_id="album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            album = await response.parse()
            assert_matches_type(AlbumResponse, album, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncGumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            await async_client.albums.with_raw_response.update(
                album_id="",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncGumnut) -> None:
        album = await async_client.albums.list()
        assert_matches_type(AsyncCursorPage[AlbumResponse], album, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncGumnut) -> None:
        album = await async_client.albums.list(
            asset_id="asset_id",
            ids=["string", "string"],
            library_id="library_id",
            limit=1,
            name="name",
            order="asc",
            sort="created_at",
            starting_after_id="starting_after_id",
            state="live",
        )
        assert_matches_type(AsyncCursorPage[AlbumResponse], album, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncGumnut) -> None:
        response = await async_client.albums.with_raw_response.list()

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        album = await response.parse()
        assert_matches_type(AsyncCursorPage[AlbumResponse], album, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncGumnut) -> None:
        async with async_client.albums.with_streaming_response.list() as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            album = await response.parse()
            assert_matches_type(AsyncCursorPage[AlbumResponse], album, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_method_delete(self, async_client: AsyncGumnut) -> None:
        album = await async_client.albums.delete(
            "album_id",
        )
        assert_matches_type(DeletionResponse, album, path=["response"])

    @parametrize
    async def test_raw_response_delete(self, async_client: AsyncGumnut) -> None:
        response = await async_client.albums.with_raw_response.delete(
            "album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        album = await response.parse()
        assert_matches_type(DeletionResponse, album, path=["response"])

    @parametrize
    async def test_streaming_response_delete(self, async_client: AsyncGumnut) -> None:
        async with async_client.albums.with_streaming_response.delete(
            "album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            album = await response.parse()
            assert_matches_type(DeletionResponse, album, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_delete(self, async_client: AsyncGumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            await async_client.albums.with_raw_response.delete(
                "",
            )

    @parametrize
    async def test_method_restore(self, async_client: AsyncGumnut) -> None:
        album = await async_client.albums.restore(
            "album_id",
        )
        assert_matches_type(AlbumResponse, album, path=["response"])

    @parametrize
    async def test_raw_response_restore(self, async_client: AsyncGumnut) -> None:
        response = await async_client.albums.with_raw_response.restore(
            "album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        album = await response.parse()
        assert_matches_type(AlbumResponse, album, path=["response"])

    @parametrize
    async def test_streaming_response_restore(self, async_client: AsyncGumnut) -> None:
        async with async_client.albums.with_streaming_response.restore(
            "album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            album = await response.parse()
            assert_matches_type(AlbumResponse, album, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_restore(self, async_client: AsyncGumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            await async_client.albums.with_raw_response.restore(
                "",
            )

    @parametrize
    async def test_method_trash(self, async_client: AsyncGumnut) -> None:
        album = await async_client.albums.trash(
            "album_id",
        )
        assert_matches_type(DeletionResponse, album, path=["response"])

    @parametrize
    async def test_raw_response_trash(self, async_client: AsyncGumnut) -> None:
        response = await async_client.albums.with_raw_response.trash(
            "album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        album = await response.parse()
        assert_matches_type(DeletionResponse, album, path=["response"])

    @parametrize
    async def test_streaming_response_trash(self, async_client: AsyncGumnut) -> None:
        async with async_client.albums.with_streaming_response.trash(
            "album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            album = await response.parse()
            assert_matches_type(DeletionResponse, album, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_trash(self, async_client: AsyncGumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            await async_client.albums.with_raw_response.trash(
                "",
            )
