# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import Any, cast

import pytest

from gumnut import Gumnut, AsyncGumnut
from tests.utils import assert_matches_type
from gumnut.pagination import SyncCursorPage, AsyncCursorPage
from gumnut.types.albums import (
    AlbumMemberResponse,
    AlbumMembershipResponse,
)

base_url = os.environ.get("TEST_API_BASE_URL", "http://127.0.0.1:4010")


class TestMembers:
    parametrize = pytest.mark.parametrize("client", [False, True], indirect=True, ids=["loose", "strict"])

    @parametrize
    def test_method_update(self, client: Gumnut) -> None:
        member = client.albums.members.update(
            user_id="user_id",
            album_id="album_id",
            role_source="link",
        )
        assert_matches_type(AlbumMembershipResponse, member, path=["response"])

    @parametrize
    def test_method_update_with_all_params(self, client: Gumnut) -> None:
        member = client.albums.members.update(
            user_id="user_id",
            album_id="album_id",
            role_source="link",
            role="viewer",
        )
        assert_matches_type(AlbumMembershipResponse, member, path=["response"])

    @parametrize
    def test_raw_response_update(self, client: Gumnut) -> None:
        response = client.albums.members.with_raw_response.update(
            user_id="user_id",
            album_id="album_id",
            role_source="link",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        member = response.parse()
        assert_matches_type(AlbumMembershipResponse, member, path=["response"])

    @parametrize
    def test_streaming_response_update(self, client: Gumnut) -> None:
        with client.albums.members.with_streaming_response.update(
            user_id="user_id",
            album_id="album_id",
            role_source="link",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            member = response.parse()
            assert_matches_type(AlbumMembershipResponse, member, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_update(self, client: Gumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            client.albums.members.with_raw_response.update(
                user_id="user_id",
                album_id="",
                role_source="link",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_id` but received ''"):
            client.albums.members.with_raw_response.update(
                user_id="",
                album_id="album_id",
                role_source="link",
            )

    @parametrize
    def test_method_list(self, client: Gumnut) -> None:
        member = client.albums.members.list(
            album_id="album_id",
        )
        assert_matches_type(SyncCursorPage[AlbumMemberResponse], member, path=["response"])

    @parametrize
    def test_method_list_with_all_params(self, client: Gumnut) -> None:
        member = client.albums.members.list(
            album_id="album_id",
            limit=1,
            starting_after_id="starting_after_id",
        )
        assert_matches_type(SyncCursorPage[AlbumMemberResponse], member, path=["response"])

    @parametrize
    def test_raw_response_list(self, client: Gumnut) -> None:
        response = client.albums.members.with_raw_response.list(
            album_id="album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        member = response.parse()
        assert_matches_type(SyncCursorPage[AlbumMemberResponse], member, path=["response"])

    @parametrize
    def test_streaming_response_list(self, client: Gumnut) -> None:
        with client.albums.members.with_streaming_response.list(
            album_id="album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            member = response.parse()
            assert_matches_type(SyncCursorPage[AlbumMemberResponse], member, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_list(self, client: Gumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            client.albums.members.with_raw_response.list(
                album_id="",
            )

    @parametrize
    def test_method_leave(self, client: Gumnut) -> None:
        member = client.albums.members.leave(
            "album_id",
        )
        assert member is None

    @parametrize
    def test_raw_response_leave(self, client: Gumnut) -> None:
        response = client.albums.members.with_raw_response.leave(
            "album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        member = response.parse()
        assert member is None

    @parametrize
    def test_streaming_response_leave(self, client: Gumnut) -> None:
        with client.albums.members.with_streaming_response.leave(
            "album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            member = response.parse()
            assert member is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_leave(self, client: Gumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            client.albums.members.with_raw_response.leave(
                "",
            )

    @parametrize
    def test_method_remove(self, client: Gumnut) -> None:
        member = client.albums.members.remove(
            user_id="user_id",
            album_id="album_id",
        )
        assert member is None

    @parametrize
    def test_method_remove_with_all_params(self, client: Gumnut) -> None:
        member = client.albums.members.remove(
            user_id="user_id",
            album_id="album_id",
            reset_link=True,
        )
        assert member is None

    @parametrize
    def test_raw_response_remove(self, client: Gumnut) -> None:
        response = client.albums.members.with_raw_response.remove(
            user_id="user_id",
            album_id="album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        member = response.parse()
        assert member is None

    @parametrize
    def test_streaming_response_remove(self, client: Gumnut) -> None:
        with client.albums.members.with_streaming_response.remove(
            user_id="user_id",
            album_id="album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            member = response.parse()
            assert member is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_remove(self, client: Gumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            client.albums.members.with_raw_response.remove(
                user_id="user_id",
                album_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_id` but received ''"):
            client.albums.members.with_raw_response.remove(
                user_id="",
                album_id="album_id",
            )

    @parametrize
    def test_method_stop_sharing(self, client: Gumnut) -> None:
        member = client.albums.members.stop_sharing(
            "album_id",
        )
        assert member is None

    @parametrize
    def test_raw_response_stop_sharing(self, client: Gumnut) -> None:
        response = client.albums.members.with_raw_response.stop_sharing(
            "album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        member = response.parse()
        assert member is None

    @parametrize
    def test_streaming_response_stop_sharing(self, client: Gumnut) -> None:
        with client.albums.members.with_streaming_response.stop_sharing(
            "album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            member = response.parse()
            assert member is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    def test_path_params_stop_sharing(self, client: Gumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            client.albums.members.with_raw_response.stop_sharing(
                "",
            )


class TestAsyncMembers:
    parametrize = pytest.mark.parametrize(
        "async_client", [False, True, {"http_client": "aiohttp"}], indirect=True, ids=["loose", "strict", "aiohttp"]
    )

    @parametrize
    async def test_method_update(self, async_client: AsyncGumnut) -> None:
        member = await async_client.albums.members.update(
            user_id="user_id",
            album_id="album_id",
            role_source="link",
        )
        assert_matches_type(AlbumMembershipResponse, member, path=["response"])

    @parametrize
    async def test_method_update_with_all_params(self, async_client: AsyncGumnut) -> None:
        member = await async_client.albums.members.update(
            user_id="user_id",
            album_id="album_id",
            role_source="link",
            role="viewer",
        )
        assert_matches_type(AlbumMembershipResponse, member, path=["response"])

    @parametrize
    async def test_raw_response_update(self, async_client: AsyncGumnut) -> None:
        response = await async_client.albums.members.with_raw_response.update(
            user_id="user_id",
            album_id="album_id",
            role_source="link",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        member = await response.parse()
        assert_matches_type(AlbumMembershipResponse, member, path=["response"])

    @parametrize
    async def test_streaming_response_update(self, async_client: AsyncGumnut) -> None:
        async with async_client.albums.members.with_streaming_response.update(
            user_id="user_id",
            album_id="album_id",
            role_source="link",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            member = await response.parse()
            assert_matches_type(AlbumMembershipResponse, member, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_update(self, async_client: AsyncGumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            await async_client.albums.members.with_raw_response.update(
                user_id="user_id",
                album_id="",
                role_source="link",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_id` but received ''"):
            await async_client.albums.members.with_raw_response.update(
                user_id="",
                album_id="album_id",
                role_source="link",
            )

    @parametrize
    async def test_method_list(self, async_client: AsyncGumnut) -> None:
        member = await async_client.albums.members.list(
            album_id="album_id",
        )
        assert_matches_type(AsyncCursorPage[AlbumMemberResponse], member, path=["response"])

    @parametrize
    async def test_method_list_with_all_params(self, async_client: AsyncGumnut) -> None:
        member = await async_client.albums.members.list(
            album_id="album_id",
            limit=1,
            starting_after_id="starting_after_id",
        )
        assert_matches_type(AsyncCursorPage[AlbumMemberResponse], member, path=["response"])

    @parametrize
    async def test_raw_response_list(self, async_client: AsyncGumnut) -> None:
        response = await async_client.albums.members.with_raw_response.list(
            album_id="album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        member = await response.parse()
        assert_matches_type(AsyncCursorPage[AlbumMemberResponse], member, path=["response"])

    @parametrize
    async def test_streaming_response_list(self, async_client: AsyncGumnut) -> None:
        async with async_client.albums.members.with_streaming_response.list(
            album_id="album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            member = await response.parse()
            assert_matches_type(AsyncCursorPage[AlbumMemberResponse], member, path=["response"])

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_list(self, async_client: AsyncGumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            await async_client.albums.members.with_raw_response.list(
                album_id="",
            )

    @parametrize
    async def test_method_leave(self, async_client: AsyncGumnut) -> None:
        member = await async_client.albums.members.leave(
            "album_id",
        )
        assert member is None

    @parametrize
    async def test_raw_response_leave(self, async_client: AsyncGumnut) -> None:
        response = await async_client.albums.members.with_raw_response.leave(
            "album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        member = await response.parse()
        assert member is None

    @parametrize
    async def test_streaming_response_leave(self, async_client: AsyncGumnut) -> None:
        async with async_client.albums.members.with_streaming_response.leave(
            "album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            member = await response.parse()
            assert member is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_leave(self, async_client: AsyncGumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            await async_client.albums.members.with_raw_response.leave(
                "",
            )

    @parametrize
    async def test_method_remove(self, async_client: AsyncGumnut) -> None:
        member = await async_client.albums.members.remove(
            user_id="user_id",
            album_id="album_id",
        )
        assert member is None

    @parametrize
    async def test_method_remove_with_all_params(self, async_client: AsyncGumnut) -> None:
        member = await async_client.albums.members.remove(
            user_id="user_id",
            album_id="album_id",
            reset_link=True,
        )
        assert member is None

    @parametrize
    async def test_raw_response_remove(self, async_client: AsyncGumnut) -> None:
        response = await async_client.albums.members.with_raw_response.remove(
            user_id="user_id",
            album_id="album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        member = await response.parse()
        assert member is None

    @parametrize
    async def test_streaming_response_remove(self, async_client: AsyncGumnut) -> None:
        async with async_client.albums.members.with_streaming_response.remove(
            user_id="user_id",
            album_id="album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            member = await response.parse()
            assert member is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_remove(self, async_client: AsyncGumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            await async_client.albums.members.with_raw_response.remove(
                user_id="user_id",
                album_id="",
            )

        with pytest.raises(ValueError, match=r"Expected a non-empty value for `user_id` but received ''"):
            await async_client.albums.members.with_raw_response.remove(
                user_id="",
                album_id="album_id",
            )

    @parametrize
    async def test_method_stop_sharing(self, async_client: AsyncGumnut) -> None:
        member = await async_client.albums.members.stop_sharing(
            "album_id",
        )
        assert member is None

    @parametrize
    async def test_raw_response_stop_sharing(self, async_client: AsyncGumnut) -> None:
        response = await async_client.albums.members.with_raw_response.stop_sharing(
            "album_id",
        )

        assert response.is_closed is True
        assert response.http_request.headers.get("X-Gumnut-Lang") == "python"
        member = await response.parse()
        assert member is None

    @parametrize
    async def test_streaming_response_stop_sharing(self, async_client: AsyncGumnut) -> None:
        async with async_client.albums.members.with_streaming_response.stop_sharing(
            "album_id",
        ) as response:
            assert not response.is_closed
            assert response.http_request.headers.get("X-Gumnut-Lang") == "python"

            member = await response.parse()
            assert member is None

        assert cast(Any, response.is_closed) is True

    @parametrize
    async def test_path_params_stop_sharing(self, async_client: AsyncGumnut) -> None:
        with pytest.raises(ValueError, match=r"Expected a non-empty value for `album_id` but received ''"):
            await async_client.albums.members.with_raw_response.stop_sharing(
                "",
            )
