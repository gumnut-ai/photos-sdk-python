# File generated from our OpenAPI spec. See CONTRIBUTING.md for details.

from __future__ import annotations

import os
from typing import TYPE_CHECKING, Any, Mapping
from typing_extensions import Self, override

import httpx

from . import _exceptions
from ._qs import Querystring
from ._types import (
    Omit,
    Headers,
    Timeout,
    NotGiven,
    Transport,
    ProxiesTypes,
    RequestOptions,
    not_given,
)
from ._utils import (
    is_given,
    is_mapping_t,
    get_async_library,
)
from ._compat import cached_property
from ._version import __version__
from ._streaming import Stream as Stream, AsyncStream as AsyncStream
from ._exceptions import APIStatusError
from ._base_client import (
    DEFAULT_MAX_RETRIES,
    SyncAPIClient,
    AsyncAPIClient,
)

if TYPE_CHECKING:
    from .resources import (
        ping as ping_resources,
        faces as faces_resources,
        oauth as oauth_resources,
        tasks as tasks_resources,
        users as users_resources,
        albums as albums_resources,
        assets as assets_resources,
        bodies as bodies_resources,
        events as events_resources,
        people as people_resources,
        search as search_resources,
        stacks as stacks_resources,
        api_keys as api_keys_resources,
        feedback as feedback_resources,
        libraries as libraries_resources,
        album_assets as album_assets_resources,
        contributors as contributors_resources,
    )
    from .resources.ping import PingResource, AsyncPingResource
    from .resources.faces import FacesResource, AsyncFacesResource
    from .resources.oauth import OAuthResource, AsyncOAuthResource
    from .resources.tasks import TasksResource, AsyncTasksResource
    from .resources.users import UsersResource, AsyncUsersResource
    from .resources.bodies import BodiesResource, AsyncBodiesResource
    from .resources.events import EventsResource, AsyncEventsResource
    from .resources.people import PeopleResource, AsyncPeopleResource
    from .resources.search import SearchResource, AsyncSearchResource
    from .resources.stacks import StacksResource, AsyncStacksResource
    from .resources.api_keys import APIKeysResource, AsyncAPIKeysResource
    from .resources.feedback import FeedbackResource, AsyncFeedbackResource
    from .resources.album_assets import AlbumAssetsResource, AsyncAlbumAssetsResource
    from .resources.contributors import ContributorsResource, AsyncContributorsResource
    from .resources.albums.albums import AlbumsResource, AsyncAlbumsResource
    from .resources.assets.assets import AssetsResource, AsyncAssetsResource
    from .resources.libraries.libraries import LibrariesResource, AsyncLibrariesResource

__all__ = ["Timeout", "Transport", "ProxiesTypes", "RequestOptions", "Gumnut", "AsyncGumnut", "Client", "AsyncClient"]


class Gumnut(SyncAPIClient):
    # client options
    api_key: str | None

    def __init__(
        self,
        *,
        api_key: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        # Configure a custom httpx client.
        # We provide a `DefaultHttpxClient` class that you can pass to retain the default values we use for `limits`, `timeout` & `follow_redirects`.
        # See the [httpx documentation](https://www.python-httpx.org/api/#client) for more details.
        http_client: httpx.Client | None = None,
        # Enable or disable schema validation for data returned by the API.
        # When enabled an error APIResponseValidationError is raised
        # if the API responds with invalid data for the expected schema.
        #
        # This parameter may be removed or changed in the future.
        # If you rely on this feature, please open a GitHub issue
        # outlining your use-case to help us decide if it should be
        # part of our public interface in the future.
        _strict_response_validation: bool = False,
    ) -> None:
        """Construct a new synchronous Gumnut client instance.

        This automatically infers the `api_key` argument from the `GUMNUT_API_KEY` environment variable if it is not provided.
        """
        if api_key is None:
            api_key = os.environ.get("GUMNUT_API_KEY")
        self.api_key = api_key

        if base_url is None:
            base_url = os.environ.get("GUMNUT_BASE_URL")
        if base_url is None:
            base_url = f"https://api.gumnut.ai"

        custom_headers_env = os.environ.get("GUMNUT_CUSTOM_HEADERS")
        if custom_headers_env is not None:
            parsed: dict[str, str] = {}
            for line in custom_headers_env.split("\n"):
                colon = line.find(":")
                if colon >= 0:
                    parsed[line[:colon].strip()] = line[colon + 1 :].strip()
            default_headers = {**parsed, **(default_headers if is_mapping_t(default_headers) else {})}

        super().__init__(
            version=__version__,
            base_url=base_url,
            max_retries=max_retries,
            timeout=timeout,
            http_client=http_client,
            custom_headers=default_headers,
            custom_query=default_query,
            _strict_response_validation=_strict_response_validation,
        )

    @cached_property
    def feedback(self) -> FeedbackResource:
        """Reports of friction using Gumnut."""
        from .resources.feedback import FeedbackResource

        return FeedbackResource(self)

    @cached_property
    def api_keys(self) -> APIKeysResource:
        """Create and manage Gumnut API keys.

        Requires a first-party Gumnut app session — API keys and OAuth tokens cannot manage credentials.
        """
        from .resources.api_keys import APIKeysResource

        return APIKeysResource(self)

    @cached_property
    def assets(self) -> AssetsResource:
        """
        Photos and videos in a library: upload, list and filter, update metadata, trash and restore.
        """
        from .resources.assets import AssetsResource

        return AssetsResource(self)

    @cached_property
    def albums(self) -> AlbumsResource:
        """User-curated collections of assets."""
        from .resources.albums import AlbumsResource

        return AlbumsResource(self)

    @cached_property
    def album_assets(self) -> AlbumAssetsResource:
        """Link records connecting albums to their member assets."""
        from .resources.album_assets import AlbumAssetsResource

        return AlbumAssetsResource(self)

    @cached_property
    def events(self) -> EventsResource:
        """
        Change events (create/update/delete) for entities in a library, for synchronising a local copy or auditing recent activity. Events reference entities by type and ID; fetch full data with the corresponding resource.
        """
        from .resources.events import EventsResource

        return EventsResource(self)

    @cached_property
    def faces(self) -> FacesResource:
        """Detected faces and their assignment to people."""
        from .resources.faces import FacesResource

        return FacesResource(self)

    @cached_property
    def bodies(self) -> BodiesResource:
        """People found in photos without a face record."""
        from .resources.bodies import BodiesResource

        return BodiesResource(self)

    @cached_property
    def libraries(self) -> LibrariesResource:
        """Top-level containers that own assets, albums, people, and everything else."""
        from .resources.libraries import LibrariesResource

        return LibrariesResource(self)

    @cached_property
    def oauth(self) -> OAuthResource:
        """OAuth flow endpoints for obtaining and refreshing access tokens."""
        from .resources.oauth import OAuthResource

        return OAuthResource(self)

    @cached_property
    def people(self) -> PeopleResource:
        """Named people, each built from clustered faces."""
        from .resources.people import PeopleResource

        return PeopleResource(self)

    @cached_property
    def contributors(self) -> ContributorsResource:
        """The users who uploaded a library's or an album's assets."""
        from .resources.contributors import ContributorsResource

        return ContributorsResource(self)

    @cached_property
    def ping(self) -> PingResource:
        """Service health."""
        from .resources.ping import PingResource

        return PingResource(self)

    @cached_property
    def search(self) -> SearchResource:
        """
        Content-based search over a library's assets, with album, person, date, and location filters.
        """
        from .resources.search import SearchResource

        return SearchResource(self)

    @cached_property
    def stacks(self) -> StacksResource:
        """
        Groups of related shots of the same moment, presented as a single unit with a cover asset.
        """
        from .resources.stacks import StacksResource

        return StacksResource(self)

    @cached_property
    def tasks(self) -> TasksResource:
        """Status of background processing tasks."""
        from .resources.tasks import TasksResource

        return TasksResource(self)

    @cached_property
    def users(self) -> UsersResource:
        """The authenticated user's profile."""
        from .resources.users import UsersResource

        return UsersResource(self)

    @cached_property
    def with_raw_response(self) -> GumnutWithRawResponse:
        return GumnutWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> GumnutWithStreamedResponse:
        return GumnutWithStreamedResponse(self)

    @property
    @override
    def qs(self) -> Querystring:
        return Querystring(array_format="repeat")

    @property
    @override
    def auth_headers(self) -> dict[str, str]:
        api_key = self.api_key
        if api_key is None:
            return {}
        return {"Authorization": f"Bearer {api_key}"}

    @property
    @override
    def default_headers(self) -> dict[str, str | Omit]:
        return {
            **super().default_headers,
            "X-Gumnut-Async": "false",
            **self._custom_headers,
        }

    @override
    def _validate_headers(self, headers: Headers, custom_headers: Headers) -> None:
        if headers.get("Authorization") or isinstance(custom_headers.get("Authorization"), Omit):
            return

        raise TypeError(
            "Could not resolve authentication method. Expected the api_key to be set. Or for the `Authorization` headers to be explicitly omitted"
        )

    def copy(
        self,
        *,
        api_key: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        http_client: httpx.Client | None = None,
        max_retries: int | NotGiven = not_given,
        default_headers: Mapping[str, str] | None = None,
        set_default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        set_default_query: Mapping[str, object] | None = None,
        _extra_kwargs: Mapping[str, Any] = {},
    ) -> Self:
        """
        Create a new client instance re-using the same options given to the current client with optional overriding.
        """
        if default_headers is not None and set_default_headers is not None:
            raise ValueError("The `default_headers` and `set_default_headers` arguments are mutually exclusive")

        if default_query is not None and set_default_query is not None:
            raise ValueError("The `default_query` and `set_default_query` arguments are mutually exclusive")

        headers = self._custom_headers
        if default_headers is not None:
            headers = {**headers, **default_headers}
        elif set_default_headers is not None:
            headers = set_default_headers

        params = self._custom_query
        if default_query is not None:
            params = {**params, **default_query}
        elif set_default_query is not None:
            params = set_default_query

        http_client = http_client or self._client
        client = self.__class__(
            api_key=api_key or self.api_key,
            base_url=base_url or self.base_url,
            timeout=self.timeout if isinstance(timeout, NotGiven) else timeout,
            http_client=http_client,
            max_retries=max_retries if is_given(max_retries) else self.max_retries,
            default_headers=headers,
            default_query=params,
            **_extra_kwargs,
        )
        # The constructor reads the environment for unset options and merges GUMNUT_CUSTOM_HEADERS
        # into the headers; keep the copy's own values instead.
        client.api_key = api_key or self.api_key
        client._custom_headers = headers
        return client

    # Alias for `copy` for nicer inline usage, e.g.
    # client.with_options(timeout=10).foo.create(...)
    with_options = copy

    @override
    def _make_status_error(
        self,
        err_msg: str,
        *,
        body: object,
        response: httpx.Response,
    ) -> APIStatusError:
        if response.status_code == 400:
            return _exceptions.BadRequestError(err_msg, response=response, body=body)

        if response.status_code == 401:
            return _exceptions.AuthenticationError(err_msg, response=response, body=body)

        if response.status_code == 403:
            return _exceptions.PermissionDeniedError(err_msg, response=response, body=body)

        if response.status_code == 404:
            return _exceptions.NotFoundError(err_msg, response=response, body=body)

        if response.status_code == 409:
            return _exceptions.ConflictError(err_msg, response=response, body=body)

        if response.status_code == 422:
            return _exceptions.UnprocessableEntityError(err_msg, response=response, body=body)

        if response.status_code == 429:
            return _exceptions.RateLimitError(err_msg, response=response, body=body)

        if response.status_code >= 500:
            return _exceptions.InternalServerError(err_msg, response=response, body=body)
        return APIStatusError(err_msg, response=response, body=body)


class AsyncGumnut(AsyncAPIClient):
    # client options
    api_key: str | None

    def __init__(
        self,
        *,
        api_key: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        max_retries: int = DEFAULT_MAX_RETRIES,
        default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        # Configure a custom httpx client.
        # We provide a `DefaultAsyncHttpxClient` class that you can pass to retain the default values we use for `limits`, `timeout` & `follow_redirects`.
        # See the [httpx documentation](https://www.python-httpx.org/api/#asyncclient) for more details.
        http_client: httpx.AsyncClient | None = None,
        # Enable or disable schema validation for data returned by the API.
        # When enabled an error APIResponseValidationError is raised
        # if the API responds with invalid data for the expected schema.
        #
        # This parameter may be removed or changed in the future.
        # If you rely on this feature, please open a GitHub issue
        # outlining your use-case to help us decide if it should be
        # part of our public interface in the future.
        _strict_response_validation: bool = False,
    ) -> None:
        """Construct a new async AsyncGumnut client instance.

        This automatically infers the `api_key` argument from the `GUMNUT_API_KEY` environment variable if it is not provided.
        """
        if api_key is None:
            api_key = os.environ.get("GUMNUT_API_KEY")
        self.api_key = api_key

        if base_url is None:
            base_url = os.environ.get("GUMNUT_BASE_URL")
        if base_url is None:
            base_url = f"https://api.gumnut.ai"

        custom_headers_env = os.environ.get("GUMNUT_CUSTOM_HEADERS")
        if custom_headers_env is not None:
            parsed: dict[str, str] = {}
            for line in custom_headers_env.split("\n"):
                colon = line.find(":")
                if colon >= 0:
                    parsed[line[:colon].strip()] = line[colon + 1 :].strip()
            default_headers = {**parsed, **(default_headers if is_mapping_t(default_headers) else {})}

        super().__init__(
            version=__version__,
            base_url=base_url,
            max_retries=max_retries,
            timeout=timeout,
            http_client=http_client,
            custom_headers=default_headers,
            custom_query=default_query,
            _strict_response_validation=_strict_response_validation,
        )

    @cached_property
    def feedback(self) -> AsyncFeedbackResource:
        """Reports of friction using Gumnut."""
        from .resources.feedback import AsyncFeedbackResource

        return AsyncFeedbackResource(self)

    @cached_property
    def api_keys(self) -> AsyncAPIKeysResource:
        """Create and manage Gumnut API keys.

        Requires a first-party Gumnut app session — API keys and OAuth tokens cannot manage credentials.
        """
        from .resources.api_keys import AsyncAPIKeysResource

        return AsyncAPIKeysResource(self)

    @cached_property
    def assets(self) -> AsyncAssetsResource:
        """
        Photos and videos in a library: upload, list and filter, update metadata, trash and restore.
        """
        from .resources.assets import AsyncAssetsResource

        return AsyncAssetsResource(self)

    @cached_property
    def albums(self) -> AsyncAlbumsResource:
        """User-curated collections of assets."""
        from .resources.albums import AsyncAlbumsResource

        return AsyncAlbumsResource(self)

    @cached_property
    def album_assets(self) -> AsyncAlbumAssetsResource:
        """Link records connecting albums to their member assets."""
        from .resources.album_assets import AsyncAlbumAssetsResource

        return AsyncAlbumAssetsResource(self)

    @cached_property
    def events(self) -> AsyncEventsResource:
        """
        Change events (create/update/delete) for entities in a library, for synchronising a local copy or auditing recent activity. Events reference entities by type and ID; fetch full data with the corresponding resource.
        """
        from .resources.events import AsyncEventsResource

        return AsyncEventsResource(self)

    @cached_property
    def faces(self) -> AsyncFacesResource:
        """Detected faces and their assignment to people."""
        from .resources.faces import AsyncFacesResource

        return AsyncFacesResource(self)

    @cached_property
    def bodies(self) -> AsyncBodiesResource:
        """People found in photos without a face record."""
        from .resources.bodies import AsyncBodiesResource

        return AsyncBodiesResource(self)

    @cached_property
    def libraries(self) -> AsyncLibrariesResource:
        """Top-level containers that own assets, albums, people, and everything else."""
        from .resources.libraries import AsyncLibrariesResource

        return AsyncLibrariesResource(self)

    @cached_property
    def oauth(self) -> AsyncOAuthResource:
        """OAuth flow endpoints for obtaining and refreshing access tokens."""
        from .resources.oauth import AsyncOAuthResource

        return AsyncOAuthResource(self)

    @cached_property
    def people(self) -> AsyncPeopleResource:
        """Named people, each built from clustered faces."""
        from .resources.people import AsyncPeopleResource

        return AsyncPeopleResource(self)

    @cached_property
    def contributors(self) -> AsyncContributorsResource:
        """The users who uploaded a library's or an album's assets."""
        from .resources.contributors import AsyncContributorsResource

        return AsyncContributorsResource(self)

    @cached_property
    def ping(self) -> AsyncPingResource:
        """Service health."""
        from .resources.ping import AsyncPingResource

        return AsyncPingResource(self)

    @cached_property
    def search(self) -> AsyncSearchResource:
        """
        Content-based search over a library's assets, with album, person, date, and location filters.
        """
        from .resources.search import AsyncSearchResource

        return AsyncSearchResource(self)

    @cached_property
    def stacks(self) -> AsyncStacksResource:
        """
        Groups of related shots of the same moment, presented as a single unit with a cover asset.
        """
        from .resources.stacks import AsyncStacksResource

        return AsyncStacksResource(self)

    @cached_property
    def tasks(self) -> AsyncTasksResource:
        """Status of background processing tasks."""
        from .resources.tasks import AsyncTasksResource

        return AsyncTasksResource(self)

    @cached_property
    def users(self) -> AsyncUsersResource:
        """The authenticated user's profile."""
        from .resources.users import AsyncUsersResource

        return AsyncUsersResource(self)

    @cached_property
    def with_raw_response(self) -> AsyncGumnutWithRawResponse:
        return AsyncGumnutWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncGumnutWithStreamedResponse:
        return AsyncGumnutWithStreamedResponse(self)

    @property
    @override
    def qs(self) -> Querystring:
        return Querystring(array_format="repeat")

    @property
    @override
    def auth_headers(self) -> dict[str, str]:
        api_key = self.api_key
        if api_key is None:
            return {}
        return {"Authorization": f"Bearer {api_key}"}

    @property
    @override
    def default_headers(self) -> dict[str, str | Omit]:
        return {
            **super().default_headers,
            "X-Gumnut-Async": f"async:{get_async_library()}",
            **self._custom_headers,
        }

    @override
    def _validate_headers(self, headers: Headers, custom_headers: Headers) -> None:
        if headers.get("Authorization") or isinstance(custom_headers.get("Authorization"), Omit):
            return

        raise TypeError(
            "Could not resolve authentication method. Expected the api_key to be set. Or for the `Authorization` headers to be explicitly omitted"
        )

    def copy(
        self,
        *,
        api_key: str | None = None,
        base_url: str | httpx.URL | None = None,
        timeout: float | Timeout | None | NotGiven = not_given,
        http_client: httpx.AsyncClient | None = None,
        max_retries: int | NotGiven = not_given,
        default_headers: Mapping[str, str] | None = None,
        set_default_headers: Mapping[str, str] | None = None,
        default_query: Mapping[str, object] | None = None,
        set_default_query: Mapping[str, object] | None = None,
        _extra_kwargs: Mapping[str, Any] = {},
    ) -> Self:
        """
        Create a new client instance re-using the same options given to the current client with optional overriding.
        """
        if default_headers is not None and set_default_headers is not None:
            raise ValueError("The `default_headers` and `set_default_headers` arguments are mutually exclusive")

        if default_query is not None and set_default_query is not None:
            raise ValueError("The `default_query` and `set_default_query` arguments are mutually exclusive")

        headers = self._custom_headers
        if default_headers is not None:
            headers = {**headers, **default_headers}
        elif set_default_headers is not None:
            headers = set_default_headers

        params = self._custom_query
        if default_query is not None:
            params = {**params, **default_query}
        elif set_default_query is not None:
            params = set_default_query

        http_client = http_client or self._client
        client = self.__class__(
            api_key=api_key or self.api_key,
            base_url=base_url or self.base_url,
            timeout=self.timeout if isinstance(timeout, NotGiven) else timeout,
            http_client=http_client,
            max_retries=max_retries if is_given(max_retries) else self.max_retries,
            default_headers=headers,
            default_query=params,
            **_extra_kwargs,
        )
        # The constructor reads the environment for unset options and merges GUMNUT_CUSTOM_HEADERS
        # into the headers; keep the copy's own values instead.
        client.api_key = api_key or self.api_key
        client._custom_headers = headers
        return client

    # Alias for `copy` for nicer inline usage, e.g.
    # client.with_options(timeout=10).foo.create(...)
    with_options = copy

    @override
    def _make_status_error(
        self,
        err_msg: str,
        *,
        body: object,
        response: httpx.Response,
    ) -> APIStatusError:
        if response.status_code == 400:
            return _exceptions.BadRequestError(err_msg, response=response, body=body)

        if response.status_code == 401:
            return _exceptions.AuthenticationError(err_msg, response=response, body=body)

        if response.status_code == 403:
            return _exceptions.PermissionDeniedError(err_msg, response=response, body=body)

        if response.status_code == 404:
            return _exceptions.NotFoundError(err_msg, response=response, body=body)

        if response.status_code == 409:
            return _exceptions.ConflictError(err_msg, response=response, body=body)

        if response.status_code == 422:
            return _exceptions.UnprocessableEntityError(err_msg, response=response, body=body)

        if response.status_code == 429:
            return _exceptions.RateLimitError(err_msg, response=response, body=body)

        if response.status_code >= 500:
            return _exceptions.InternalServerError(err_msg, response=response, body=body)
        return APIStatusError(err_msg, response=response, body=body)


class GumnutWithRawResponse:
    _client: Gumnut

    def __init__(self, client: Gumnut) -> None:
        self._client = client

    @cached_property
    def feedback(self) -> feedback_resources.FeedbackResourceWithRawResponse:
        """Reports of friction using Gumnut."""
        from .resources.feedback import FeedbackResourceWithRawResponse

        return FeedbackResourceWithRawResponse(self._client.feedback)

    @cached_property
    def api_keys(self) -> api_keys_resources.APIKeysResourceWithRawResponse:
        """Create and manage Gumnut API keys.

        Requires a first-party Gumnut app session — API keys and OAuth tokens cannot manage credentials.
        """
        from .resources.api_keys import APIKeysResourceWithRawResponse

        return APIKeysResourceWithRawResponse(self._client.api_keys)

    @cached_property
    def assets(self) -> assets_resources.AssetsResourceWithRawResponse:
        """
        Photos and videos in a library: upload, list and filter, update metadata, trash and restore.
        """
        from .resources.assets import AssetsResourceWithRawResponse

        return AssetsResourceWithRawResponse(self._client.assets)

    @cached_property
    def albums(self) -> albums_resources.AlbumsResourceWithRawResponse:
        """User-curated collections of assets."""
        from .resources.albums import AlbumsResourceWithRawResponse

        return AlbumsResourceWithRawResponse(self._client.albums)

    @cached_property
    def album_assets(self) -> album_assets_resources.AlbumAssetsResourceWithRawResponse:
        """Link records connecting albums to their member assets."""
        from .resources.album_assets import AlbumAssetsResourceWithRawResponse

        return AlbumAssetsResourceWithRawResponse(self._client.album_assets)

    @cached_property
    def events(self) -> events_resources.EventsResourceWithRawResponse:
        """
        Change events (create/update/delete) for entities in a library, for synchronising a local copy or auditing recent activity. Events reference entities by type and ID; fetch full data with the corresponding resource.
        """
        from .resources.events import EventsResourceWithRawResponse

        return EventsResourceWithRawResponse(self._client.events)

    @cached_property
    def faces(self) -> faces_resources.FacesResourceWithRawResponse:
        """Detected faces and their assignment to people."""
        from .resources.faces import FacesResourceWithRawResponse

        return FacesResourceWithRawResponse(self._client.faces)

    @cached_property
    def bodies(self) -> bodies_resources.BodiesResourceWithRawResponse:
        """People found in photos without a face record."""
        from .resources.bodies import BodiesResourceWithRawResponse

        return BodiesResourceWithRawResponse(self._client.bodies)

    @cached_property
    def libraries(self) -> libraries_resources.LibrariesResourceWithRawResponse:
        """Top-level containers that own assets, albums, people, and everything else."""
        from .resources.libraries import LibrariesResourceWithRawResponse

        return LibrariesResourceWithRawResponse(self._client.libraries)

    @cached_property
    def oauth(self) -> oauth_resources.OAuthResourceWithRawResponse:
        """OAuth flow endpoints for obtaining and refreshing access tokens."""
        from .resources.oauth import OAuthResourceWithRawResponse

        return OAuthResourceWithRawResponse(self._client.oauth)

    @cached_property
    def people(self) -> people_resources.PeopleResourceWithRawResponse:
        """Named people, each built from clustered faces."""
        from .resources.people import PeopleResourceWithRawResponse

        return PeopleResourceWithRawResponse(self._client.people)

    @cached_property
    def contributors(self) -> contributors_resources.ContributorsResourceWithRawResponse:
        """The users who uploaded a library's or an album's assets."""
        from .resources.contributors import ContributorsResourceWithRawResponse

        return ContributorsResourceWithRawResponse(self._client.contributors)

    @cached_property
    def ping(self) -> ping_resources.PingResourceWithRawResponse:
        """Service health."""
        from .resources.ping import PingResourceWithRawResponse

        return PingResourceWithRawResponse(self._client.ping)

    @cached_property
    def search(self) -> search_resources.SearchResourceWithRawResponse:
        """
        Content-based search over a library's assets, with album, person, date, and location filters.
        """
        from .resources.search import SearchResourceWithRawResponse

        return SearchResourceWithRawResponse(self._client.search)

    @cached_property
    def stacks(self) -> stacks_resources.StacksResourceWithRawResponse:
        """
        Groups of related shots of the same moment, presented as a single unit with a cover asset.
        """
        from .resources.stacks import StacksResourceWithRawResponse

        return StacksResourceWithRawResponse(self._client.stacks)

    @cached_property
    def tasks(self) -> tasks_resources.TasksResourceWithRawResponse:
        """Status of background processing tasks."""
        from .resources.tasks import TasksResourceWithRawResponse

        return TasksResourceWithRawResponse(self._client.tasks)

    @cached_property
    def users(self) -> users_resources.UsersResourceWithRawResponse:
        """The authenticated user's profile."""
        from .resources.users import UsersResourceWithRawResponse

        return UsersResourceWithRawResponse(self._client.users)


class AsyncGumnutWithRawResponse:
    _client: AsyncGumnut

    def __init__(self, client: AsyncGumnut) -> None:
        self._client = client

    @cached_property
    def feedback(self) -> feedback_resources.AsyncFeedbackResourceWithRawResponse:
        """Reports of friction using Gumnut."""
        from .resources.feedback import AsyncFeedbackResourceWithRawResponse

        return AsyncFeedbackResourceWithRawResponse(self._client.feedback)

    @cached_property
    def api_keys(self) -> api_keys_resources.AsyncAPIKeysResourceWithRawResponse:
        """Create and manage Gumnut API keys.

        Requires a first-party Gumnut app session — API keys and OAuth tokens cannot manage credentials.
        """
        from .resources.api_keys import AsyncAPIKeysResourceWithRawResponse

        return AsyncAPIKeysResourceWithRawResponse(self._client.api_keys)

    @cached_property
    def assets(self) -> assets_resources.AsyncAssetsResourceWithRawResponse:
        """
        Photos and videos in a library: upload, list and filter, update metadata, trash and restore.
        """
        from .resources.assets import AsyncAssetsResourceWithRawResponse

        return AsyncAssetsResourceWithRawResponse(self._client.assets)

    @cached_property
    def albums(self) -> albums_resources.AsyncAlbumsResourceWithRawResponse:
        """User-curated collections of assets."""
        from .resources.albums import AsyncAlbumsResourceWithRawResponse

        return AsyncAlbumsResourceWithRawResponse(self._client.albums)

    @cached_property
    def album_assets(self) -> album_assets_resources.AsyncAlbumAssetsResourceWithRawResponse:
        """Link records connecting albums to their member assets."""
        from .resources.album_assets import AsyncAlbumAssetsResourceWithRawResponse

        return AsyncAlbumAssetsResourceWithRawResponse(self._client.album_assets)

    @cached_property
    def events(self) -> events_resources.AsyncEventsResourceWithRawResponse:
        """
        Change events (create/update/delete) for entities in a library, for synchronising a local copy or auditing recent activity. Events reference entities by type and ID; fetch full data with the corresponding resource.
        """
        from .resources.events import AsyncEventsResourceWithRawResponse

        return AsyncEventsResourceWithRawResponse(self._client.events)

    @cached_property
    def faces(self) -> faces_resources.AsyncFacesResourceWithRawResponse:
        """Detected faces and their assignment to people."""
        from .resources.faces import AsyncFacesResourceWithRawResponse

        return AsyncFacesResourceWithRawResponse(self._client.faces)

    @cached_property
    def bodies(self) -> bodies_resources.AsyncBodiesResourceWithRawResponse:
        """People found in photos without a face record."""
        from .resources.bodies import AsyncBodiesResourceWithRawResponse

        return AsyncBodiesResourceWithRawResponse(self._client.bodies)

    @cached_property
    def libraries(self) -> libraries_resources.AsyncLibrariesResourceWithRawResponse:
        """Top-level containers that own assets, albums, people, and everything else."""
        from .resources.libraries import AsyncLibrariesResourceWithRawResponse

        return AsyncLibrariesResourceWithRawResponse(self._client.libraries)

    @cached_property
    def oauth(self) -> oauth_resources.AsyncOAuthResourceWithRawResponse:
        """OAuth flow endpoints for obtaining and refreshing access tokens."""
        from .resources.oauth import AsyncOAuthResourceWithRawResponse

        return AsyncOAuthResourceWithRawResponse(self._client.oauth)

    @cached_property
    def people(self) -> people_resources.AsyncPeopleResourceWithRawResponse:
        """Named people, each built from clustered faces."""
        from .resources.people import AsyncPeopleResourceWithRawResponse

        return AsyncPeopleResourceWithRawResponse(self._client.people)

    @cached_property
    def contributors(self) -> contributors_resources.AsyncContributorsResourceWithRawResponse:
        """The users who uploaded a library's or an album's assets."""
        from .resources.contributors import AsyncContributorsResourceWithRawResponse

        return AsyncContributorsResourceWithRawResponse(self._client.contributors)

    @cached_property
    def ping(self) -> ping_resources.AsyncPingResourceWithRawResponse:
        """Service health."""
        from .resources.ping import AsyncPingResourceWithRawResponse

        return AsyncPingResourceWithRawResponse(self._client.ping)

    @cached_property
    def search(self) -> search_resources.AsyncSearchResourceWithRawResponse:
        """
        Content-based search over a library's assets, with album, person, date, and location filters.
        """
        from .resources.search import AsyncSearchResourceWithRawResponse

        return AsyncSearchResourceWithRawResponse(self._client.search)

    @cached_property
    def stacks(self) -> stacks_resources.AsyncStacksResourceWithRawResponse:
        """
        Groups of related shots of the same moment, presented as a single unit with a cover asset.
        """
        from .resources.stacks import AsyncStacksResourceWithRawResponse

        return AsyncStacksResourceWithRawResponse(self._client.stacks)

    @cached_property
    def tasks(self) -> tasks_resources.AsyncTasksResourceWithRawResponse:
        """Status of background processing tasks."""
        from .resources.tasks import AsyncTasksResourceWithRawResponse

        return AsyncTasksResourceWithRawResponse(self._client.tasks)

    @cached_property
    def users(self) -> users_resources.AsyncUsersResourceWithRawResponse:
        """The authenticated user's profile."""
        from .resources.users import AsyncUsersResourceWithRawResponse

        return AsyncUsersResourceWithRawResponse(self._client.users)


class GumnutWithStreamedResponse:
    _client: Gumnut

    def __init__(self, client: Gumnut) -> None:
        self._client = client

    @cached_property
    def feedback(self) -> feedback_resources.FeedbackResourceWithStreamingResponse:
        """Reports of friction using Gumnut."""
        from .resources.feedback import FeedbackResourceWithStreamingResponse

        return FeedbackResourceWithStreamingResponse(self._client.feedback)

    @cached_property
    def api_keys(self) -> api_keys_resources.APIKeysResourceWithStreamingResponse:
        """Create and manage Gumnut API keys.

        Requires a first-party Gumnut app session — API keys and OAuth tokens cannot manage credentials.
        """
        from .resources.api_keys import APIKeysResourceWithStreamingResponse

        return APIKeysResourceWithStreamingResponse(self._client.api_keys)

    @cached_property
    def assets(self) -> assets_resources.AssetsResourceWithStreamingResponse:
        """
        Photos and videos in a library: upload, list and filter, update metadata, trash and restore.
        """
        from .resources.assets import AssetsResourceWithStreamingResponse

        return AssetsResourceWithStreamingResponse(self._client.assets)

    @cached_property
    def albums(self) -> albums_resources.AlbumsResourceWithStreamingResponse:
        """User-curated collections of assets."""
        from .resources.albums import AlbumsResourceWithStreamingResponse

        return AlbumsResourceWithStreamingResponse(self._client.albums)

    @cached_property
    def album_assets(self) -> album_assets_resources.AlbumAssetsResourceWithStreamingResponse:
        """Link records connecting albums to their member assets."""
        from .resources.album_assets import AlbumAssetsResourceWithStreamingResponse

        return AlbumAssetsResourceWithStreamingResponse(self._client.album_assets)

    @cached_property
    def events(self) -> events_resources.EventsResourceWithStreamingResponse:
        """
        Change events (create/update/delete) for entities in a library, for synchronising a local copy or auditing recent activity. Events reference entities by type and ID; fetch full data with the corresponding resource.
        """
        from .resources.events import EventsResourceWithStreamingResponse

        return EventsResourceWithStreamingResponse(self._client.events)

    @cached_property
    def faces(self) -> faces_resources.FacesResourceWithStreamingResponse:
        """Detected faces and their assignment to people."""
        from .resources.faces import FacesResourceWithStreamingResponse

        return FacesResourceWithStreamingResponse(self._client.faces)

    @cached_property
    def bodies(self) -> bodies_resources.BodiesResourceWithStreamingResponse:
        """People found in photos without a face record."""
        from .resources.bodies import BodiesResourceWithStreamingResponse

        return BodiesResourceWithStreamingResponse(self._client.bodies)

    @cached_property
    def libraries(self) -> libraries_resources.LibrariesResourceWithStreamingResponse:
        """Top-level containers that own assets, albums, people, and everything else."""
        from .resources.libraries import LibrariesResourceWithStreamingResponse

        return LibrariesResourceWithStreamingResponse(self._client.libraries)

    @cached_property
    def oauth(self) -> oauth_resources.OAuthResourceWithStreamingResponse:
        """OAuth flow endpoints for obtaining and refreshing access tokens."""
        from .resources.oauth import OAuthResourceWithStreamingResponse

        return OAuthResourceWithStreamingResponse(self._client.oauth)

    @cached_property
    def people(self) -> people_resources.PeopleResourceWithStreamingResponse:
        """Named people, each built from clustered faces."""
        from .resources.people import PeopleResourceWithStreamingResponse

        return PeopleResourceWithStreamingResponse(self._client.people)

    @cached_property
    def contributors(self) -> contributors_resources.ContributorsResourceWithStreamingResponse:
        """The users who uploaded a library's or an album's assets."""
        from .resources.contributors import ContributorsResourceWithStreamingResponse

        return ContributorsResourceWithStreamingResponse(self._client.contributors)

    @cached_property
    def ping(self) -> ping_resources.PingResourceWithStreamingResponse:
        """Service health."""
        from .resources.ping import PingResourceWithStreamingResponse

        return PingResourceWithStreamingResponse(self._client.ping)

    @cached_property
    def search(self) -> search_resources.SearchResourceWithStreamingResponse:
        """
        Content-based search over a library's assets, with album, person, date, and location filters.
        """
        from .resources.search import SearchResourceWithStreamingResponse

        return SearchResourceWithStreamingResponse(self._client.search)

    @cached_property
    def stacks(self) -> stacks_resources.StacksResourceWithStreamingResponse:
        """
        Groups of related shots of the same moment, presented as a single unit with a cover asset.
        """
        from .resources.stacks import StacksResourceWithStreamingResponse

        return StacksResourceWithStreamingResponse(self._client.stacks)

    @cached_property
    def tasks(self) -> tasks_resources.TasksResourceWithStreamingResponse:
        """Status of background processing tasks."""
        from .resources.tasks import TasksResourceWithStreamingResponse

        return TasksResourceWithStreamingResponse(self._client.tasks)

    @cached_property
    def users(self) -> users_resources.UsersResourceWithStreamingResponse:
        """The authenticated user's profile."""
        from .resources.users import UsersResourceWithStreamingResponse

        return UsersResourceWithStreamingResponse(self._client.users)


class AsyncGumnutWithStreamedResponse:
    _client: AsyncGumnut

    def __init__(self, client: AsyncGumnut) -> None:
        self._client = client

    @cached_property
    def feedback(self) -> feedback_resources.AsyncFeedbackResourceWithStreamingResponse:
        """Reports of friction using Gumnut."""
        from .resources.feedback import AsyncFeedbackResourceWithStreamingResponse

        return AsyncFeedbackResourceWithStreamingResponse(self._client.feedback)

    @cached_property
    def api_keys(self) -> api_keys_resources.AsyncAPIKeysResourceWithStreamingResponse:
        """Create and manage Gumnut API keys.

        Requires a first-party Gumnut app session — API keys and OAuth tokens cannot manage credentials.
        """
        from .resources.api_keys import AsyncAPIKeysResourceWithStreamingResponse

        return AsyncAPIKeysResourceWithStreamingResponse(self._client.api_keys)

    @cached_property
    def assets(self) -> assets_resources.AsyncAssetsResourceWithStreamingResponse:
        """
        Photos and videos in a library: upload, list and filter, update metadata, trash and restore.
        """
        from .resources.assets import AsyncAssetsResourceWithStreamingResponse

        return AsyncAssetsResourceWithStreamingResponse(self._client.assets)

    @cached_property
    def albums(self) -> albums_resources.AsyncAlbumsResourceWithStreamingResponse:
        """User-curated collections of assets."""
        from .resources.albums import AsyncAlbumsResourceWithStreamingResponse

        return AsyncAlbumsResourceWithStreamingResponse(self._client.albums)

    @cached_property
    def album_assets(self) -> album_assets_resources.AsyncAlbumAssetsResourceWithStreamingResponse:
        """Link records connecting albums to their member assets."""
        from .resources.album_assets import AsyncAlbumAssetsResourceWithStreamingResponse

        return AsyncAlbumAssetsResourceWithStreamingResponse(self._client.album_assets)

    @cached_property
    def events(self) -> events_resources.AsyncEventsResourceWithStreamingResponse:
        """
        Change events (create/update/delete) for entities in a library, for synchronising a local copy or auditing recent activity. Events reference entities by type and ID; fetch full data with the corresponding resource.
        """
        from .resources.events import AsyncEventsResourceWithStreamingResponse

        return AsyncEventsResourceWithStreamingResponse(self._client.events)

    @cached_property
    def faces(self) -> faces_resources.AsyncFacesResourceWithStreamingResponse:
        """Detected faces and their assignment to people."""
        from .resources.faces import AsyncFacesResourceWithStreamingResponse

        return AsyncFacesResourceWithStreamingResponse(self._client.faces)

    @cached_property
    def bodies(self) -> bodies_resources.AsyncBodiesResourceWithStreamingResponse:
        """People found in photos without a face record."""
        from .resources.bodies import AsyncBodiesResourceWithStreamingResponse

        return AsyncBodiesResourceWithStreamingResponse(self._client.bodies)

    @cached_property
    def libraries(self) -> libraries_resources.AsyncLibrariesResourceWithStreamingResponse:
        """Top-level containers that own assets, albums, people, and everything else."""
        from .resources.libraries import AsyncLibrariesResourceWithStreamingResponse

        return AsyncLibrariesResourceWithStreamingResponse(self._client.libraries)

    @cached_property
    def oauth(self) -> oauth_resources.AsyncOAuthResourceWithStreamingResponse:
        """OAuth flow endpoints for obtaining and refreshing access tokens."""
        from .resources.oauth import AsyncOAuthResourceWithStreamingResponse

        return AsyncOAuthResourceWithStreamingResponse(self._client.oauth)

    @cached_property
    def people(self) -> people_resources.AsyncPeopleResourceWithStreamingResponse:
        """Named people, each built from clustered faces."""
        from .resources.people import AsyncPeopleResourceWithStreamingResponse

        return AsyncPeopleResourceWithStreamingResponse(self._client.people)

    @cached_property
    def contributors(self) -> contributors_resources.AsyncContributorsResourceWithStreamingResponse:
        """The users who uploaded a library's or an album's assets."""
        from .resources.contributors import AsyncContributorsResourceWithStreamingResponse

        return AsyncContributorsResourceWithStreamingResponse(self._client.contributors)

    @cached_property
    def ping(self) -> ping_resources.AsyncPingResourceWithStreamingResponse:
        """Service health."""
        from .resources.ping import AsyncPingResourceWithStreamingResponse

        return AsyncPingResourceWithStreamingResponse(self._client.ping)

    @cached_property
    def search(self) -> search_resources.AsyncSearchResourceWithStreamingResponse:
        """
        Content-based search over a library's assets, with album, person, date, and location filters.
        """
        from .resources.search import AsyncSearchResourceWithStreamingResponse

        return AsyncSearchResourceWithStreamingResponse(self._client.search)

    @cached_property
    def stacks(self) -> stacks_resources.AsyncStacksResourceWithStreamingResponse:
        """
        Groups of related shots of the same moment, presented as a single unit with a cover asset.
        """
        from .resources.stacks import AsyncStacksResourceWithStreamingResponse

        return AsyncStacksResourceWithStreamingResponse(self._client.stacks)

    @cached_property
    def tasks(self) -> tasks_resources.AsyncTasksResourceWithStreamingResponse:
        """Status of background processing tasks."""
        from .resources.tasks import AsyncTasksResourceWithStreamingResponse

        return AsyncTasksResourceWithStreamingResponse(self._client.tasks)

    @cached_property
    def users(self) -> users_resources.AsyncUsersResourceWithStreamingResponse:
        """The authenticated user's profile."""
        from .resources.users import AsyncUsersResourceWithStreamingResponse

        return AsyncUsersResourceWithStreamingResponse(self._client.users)


Client = Gumnut

AsyncClient = AsyncGumnut
