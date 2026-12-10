# Shared Types

```python
from gumnut.types import AssetVariant, DeletionResponse, UserSummary
```

# Feedback

Types:

```python
from gumnut.types import FeedbackResult
```

Methods:

- <code title="post /api/feedback">client.feedback.<a href="./src/gumnut/resources/feedback.py">submit</a>(\*\*<a href="src/gumnut/types/feedback_submit_params.py">params</a>) -> <a href="./src/gumnut/types/feedback_result.py">FeedbackResult</a></code>

# APIKeys

Types:

```python
from gumnut.types import (
    APIKeyResponse,
    APIKeyCreateResponse,
    APIKeyListResponse,
    APIKeyDeleteResponse,
)
```

Methods:

- <code title="post /api/api-keys/">client.api_keys.<a href="./src/gumnut/resources/api_keys.py">create</a>(\*\*<a href="src/gumnut/types/api_key_create_params.py">params</a>) -> <a href="./src/gumnut/types/api_key_create_response.py">APIKeyCreateResponse</a></code>
- <code title="patch /api/api-keys/{key_id}">client.api_keys.<a href="./src/gumnut/resources/api_keys.py">update</a>(key_id, \*\*<a href="src/gumnut/types/api_key_update_params.py">params</a>) -> <a href="./src/gumnut/types/api_key_response.py">APIKeyResponse</a></code>
- <code title="get /api/api-keys/">client.api_keys.<a href="./src/gumnut/resources/api_keys.py">list</a>() -> <a href="./src/gumnut/types/api_key_list_response.py">APIKeyListResponse</a></code>
- <code title="delete /api/api-keys/{key_id}">client.api_keys.<a href="./src/gumnut/resources/api_keys.py">delete</a>(key_id) -> <a href="./src/gumnut/types/shared/deletion_response.py">DeletionResponse</a></code>

# Assets

Types:

```python
from gumnut.types import (
    AssetCountResponse,
    AssetExistenceResponse,
    AssetLiteResponse,
    AssetResponse,
    FileDataResponse,
    MetadataResponse,
    AssetBulkUpdateAssetsResponse,
    AssetClusterByGeoResponse,
    AssetMoveResponse,
    AssetDeleteResponse,
    AssetDeleteListResponse,
    AssetTrashResponse,
    AssetRestoreResponse,
    AssetEmptyTrashResponse,
)
```

Methods:

- <code title="post /api/assets">client.assets.<a href="./src/gumnut/resources/assets/assets.py">create</a>(\*\*<a href="src/gumnut/types/asset_create_params.py">params</a>) -> <a href="./src/gumnut/types/asset_response.py">AssetResponse</a></code>
- <code title="get /api/assets/{asset_id}">client.assets.<a href="./src/gumnut/resources/assets/assets.py">retrieve</a>(asset_id, \*\*<a href="src/gumnut/types/asset_retrieve_params.py">params</a>) -> <a href="./src/gumnut/types/asset_response.py">AssetResponse</a></code>
- <code title="get /api/assets">client.assets.<a href="./src/gumnut/resources/assets/assets.py">list</a>(\*\*<a href="src/gumnut/types/asset_list_params.py">params</a>) -> <a href="./src/gumnut/types/asset_response.py">SyncCursorPage[AssetResponse]</a></code>
- <code title="delete /api/assets/{asset_id}">client.assets.<a href="./src/gumnut/resources/assets/assets.py">delete</a>(asset_id) -> <a href="./src/gumnut/types/shared/deletion_response.py">DeletionResponse</a></code>
- <code title="post /api/assets/bulk-update">client.assets.<a href="./src/gumnut/resources/assets/assets.py">bulk_update_assets</a>(\*\*<a href="src/gumnut/types/asset_bulk_update_assets_params.py">params</a>) -> <a href="./src/gumnut/types/asset_bulk_update_assets_response.py">AssetBulkUpdateAssetsResponse</a></code>
- <code title="post /api/assets/exist">client.assets.<a href="./src/gumnut/resources/assets/assets.py">check_existence</a>(\*\*<a href="src/gumnut/types/asset_check_existence_params.py">params</a>) -> <a href="./src/gumnut/types/asset_existence_response.py">AssetExistenceResponse</a></code>
- <code title="get /api/assets/geo-clusters">client.assets.<a href="./src/gumnut/resources/assets/assets.py">cluster_by_geo</a>(\*\*<a href="src/gumnut/types/asset_cluster_by_geo_params.py">params</a>) -> <a href="./src/gumnut/types/asset_cluster_by_geo_response.py">AssetClusterByGeoResponse</a></code>
- <code title="get /api/assets/counts">client.assets.<a href="./src/gumnut/resources/assets/assets.py">counts</a>(\*\*<a href="src/gumnut/types/asset_counts_params.py">params</a>) -> <a href="./src/gumnut/types/asset_count_response.py">AssetCountResponse</a></code>
- <code title="delete /api/assets">client.assets.<a href="./src/gumnut/resources/assets/assets.py">delete_list</a>(\*\*<a href="src/gumnut/types/asset_delete_list_params.py">params</a>) -> <a href="./src/gumnut/types/shared/deletion_response.py">DeletionResponse</a></code>
- <code title="post /api/assets/empty-trash">client.assets.<a href="./src/gumnut/resources/assets/assets.py">empty_trash</a>(\*\*<a href="src/gumnut/types/asset_empty_trash_params.py">params</a>) -> <a href="./src/gumnut/types/shared/deletion_response.py">DeletionResponse</a></code>
- <code title="post /api/assets/move">client.assets.<a href="./src/gumnut/resources/assets/assets.py">move</a>(\*\*<a href="src/gumnut/types/asset_move_params.py">params</a>) -> <a href="./src/gumnut/types/asset_move_response.py">AssetMoveResponse</a></code>
- <code title="post /api/assets/restore">client.assets.<a href="./src/gumnut/resources/assets/assets.py">restore</a>(\*\*<a href="src/gumnut/types/asset_restore_params.py">params</a>) -> <a href="./src/gumnut/types/shared/deletion_response.py">DeletionResponse</a></code>
- <code title="post /api/assets/trash">client.assets.<a href="./src/gumnut/resources/assets/assets.py">trash</a>(\*\*<a href="src/gumnut/types/asset_trash_params.py">params</a>) -> <a href="./src/gumnut/types/shared/deletion_response.py">DeletionResponse</a></code>
- <code title="patch /api/assets/{asset_id}">client.assets.<a href="./src/gumnut/resources/assets/assets.py">update_asset</a>(asset_id, \*\*<a href="src/gumnut/types/asset_update_asset_params.py">params</a>) -> <a href="./src/gumnut/types/asset_response.py">AssetResponse</a></code>

## Versions

Types:

```python
from gumnut.types.assets import AssetVersionResponse, VersionListResponse
```

Methods:

- <code title="get /api/assets/{asset_id}/versions">client.assets.versions.<a href="./src/gumnut/resources/assets/versions.py">list</a>(asset_id, \*\*<a href="src/gumnut/types/assets/version_list_params.py">params</a>) -> <a href="./src/gumnut/types/assets/version_list_response.py">VersionListResponse</a></code>
- <code title="delete /api/assets/{asset_id}/versions/{version_id}">client.assets.versions.<a href="./src/gumnut/resources/assets/versions.py">delete</a>(version_id, \*, asset_id) -> <a href="./src/gumnut/types/asset_response.py">AssetResponse</a></code>
- <code title="post /api/assets/{asset_id}/versions">client.assets.versions.<a href="./src/gumnut/resources/assets/versions.py">append</a>(asset_id, \*\*<a href="src/gumnut/types/assets/version_append_params.py">params</a>) -> <a href="./src/gumnut/types/assets/asset_version_response.py">AssetVersionResponse</a></code>
- <code title="post /api/assets/{asset_id}/versions/{version_id}/replace">client.assets.versions.<a href="./src/gumnut/resources/assets/versions.py">replace</a>(version_id, \*, asset_id, \*\*<a href="src/gumnut/types/assets/version_replace_params.py">params</a>) -> <a href="./src/gumnut/types/assets/asset_version_response.py">AssetVersionResponse</a></code>
- <code title="post /api/assets/{asset_id}/versions/{version_id}/revert">client.assets.versions.<a href="./src/gumnut/resources/assets/versions.py">revert</a>(version_id, \*, asset_id) -> <a href="./src/gumnut/types/asset_response.py">AssetResponse</a></code>

# Albums

Types:

```python
from gumnut.types import AlbumResponse, AlbumDeleteResponse, AlbumTrashResponse
```

Methods:

- <code title="post /api/albums">client.albums.<a href="./src/gumnut/resources/albums/albums.py">create</a>(\*\*<a href="src/gumnut/types/album_create_params.py">params</a>) -> <a href="./src/gumnut/types/album_response.py">AlbumResponse</a></code>
- <code title="get /api/albums/{album_id}">client.albums.<a href="./src/gumnut/resources/albums/albums.py">retrieve</a>(album_id) -> <a href="./src/gumnut/types/album_response.py">AlbumResponse</a></code>
- <code title="patch /api/albums/{album_id}">client.albums.<a href="./src/gumnut/resources/albums/albums.py">update</a>(album_id, \*\*<a href="src/gumnut/types/album_update_params.py">params</a>) -> <a href="./src/gumnut/types/album_response.py">AlbumResponse</a></code>
- <code title="get /api/albums">client.albums.<a href="./src/gumnut/resources/albums/albums.py">list</a>(\*\*<a href="src/gumnut/types/album_list_params.py">params</a>) -> <a href="./src/gumnut/types/album_response.py">SyncCursorPage[AlbumResponse]</a></code>
- <code title="delete /api/albums/{album_id}">client.albums.<a href="./src/gumnut/resources/albums/albums.py">delete</a>(album_id) -> <a href="./src/gumnut/types/shared/deletion_response.py">DeletionResponse</a></code>
- <code title="post /api/albums/{album_id}/restore">client.albums.<a href="./src/gumnut/resources/albums/albums.py">restore</a>(album_id) -> <a href="./src/gumnut/types/album_response.py">AlbumResponse</a></code>
- <code title="post /api/albums/{album_id}/trash">client.albums.<a href="./src/gumnut/resources/albums/albums.py">trash</a>(album_id) -> <a href="./src/gumnut/types/shared/deletion_response.py">DeletionResponse</a></code>

## AssetsAssociations

Types:

```python
from gumnut.types.albums import (
    AlbumAssetAssociation,
    AssetsAssociationAddResponse,
    AssetsAssociationRemoveResponse,
)
```

Methods:

- <code title="post /api/albums/{album_id}/assets">client.albums.assets_associations.<a href="./src/gumnut/resources/albums/assets_associations.py">add</a>(album_id, \*\*<a href="src/gumnut/types/albums/assets_association_add_params.py">params</a>) -> <a href="./src/gumnut/types/albums/assets_association_add_response.py">AssetsAssociationAddResponse</a></code>
- <code title="delete /api/albums/{album_id}/assets">client.albums.assets_associations.<a href="./src/gumnut/resources/albums/assets_associations.py">remove</a>(album_id, \*\*<a href="src/gumnut/types/albums/assets_association_remove_params.py">params</a>) -> <a href="./src/gumnut/types/albums/assets_association_remove_response.py">AssetsAssociationRemoveResponse</a></code>

## Link

Types:

```python
from gumnut.types.albums import (
    AlbumLinkJoinResponse,
    AlbumLinkPreviewResponse,
    AlbumLinkResponse,
    AlbumLinkSettings,
)
```

Methods:

- <code title="post /api/albums/{album_id}/link">client.albums.link.<a href="./src/gumnut/resources/albums/link.py">create</a>(album_id) -> <a href="./src/gumnut/types/albums/album_link_response.py">AlbumLinkResponse</a></code>
- <code title="get /api/albums/{album_id}/link">client.albums.link.<a href="./src/gumnut/resources/albums/link.py">retrieve</a>(album_id) -> <a href="./src/gumnut/types/albums/album_link_response.py">AlbumLinkResponse</a></code>
- <code title="patch /api/albums/{album_id}/link">client.albums.link.<a href="./src/gumnut/resources/albums/link.py">update</a>(album_id, \*\*<a href="src/gumnut/types/albums/link_update_params.py">params</a>) -> <a href="./src/gumnut/types/albums/album_link_response.py">AlbumLinkResponse</a></code>
- <code title="post /api/albums/{album_id}/link/join">client.albums.link.<a href="./src/gumnut/resources/albums/link.py">join</a>(album_id, \*\*<a href="src/gumnut/types/albums/link_join_params.py">params</a>) -> <a href="./src/gumnut/types/albums/album_link_join_response.py">AlbumLinkJoinResponse</a></code>
- <code title="post /api/albums/{album_id}/link/preview">client.albums.link.<a href="./src/gumnut/resources/albums/link.py">preview</a>(album_id, \*\*<a href="src/gumnut/types/albums/link_preview_params.py">params</a>) -> <a href="./src/gumnut/types/albums/album_link_preview_response.py">AlbumLinkPreviewResponse</a></code>
- <code title="post /api/albums/{album_id}/link/reset">client.albums.link.<a href="./src/gumnut/resources/albums/link.py">reset</a>(album_id) -> <a href="./src/gumnut/types/albums/album_link_response.py">AlbumLinkResponse</a></code>

## Members

Types:

```python
from gumnut.types.albums import AlbumMemberPage, AlbumMemberResponse, AlbumMembershipResponse
```

Methods:

- <code title="patch /api/albums/{album_id}/members/{user_id}">client.albums.members.<a href="./src/gumnut/resources/albums/members.py">update</a>(user_id, \*, album_id, \*\*<a href="src/gumnut/types/albums/member_update_params.py">params</a>) -> <a href="./src/gumnut/types/albums/album_membership_response.py">AlbumMembershipResponse</a></code>
- <code title="get /api/albums/{album_id}/members">client.albums.members.<a href="./src/gumnut/resources/albums/members.py">list</a>(album_id, \*\*<a href="src/gumnut/types/albums/member_list_params.py">params</a>) -> <a href="./src/gumnut/types/albums/album_member_response.py">SyncCursorPage[AlbumMemberResponse]</a></code>
- <code title="post /api/albums/{album_id}/leave">client.albums.members.<a href="./src/gumnut/resources/albums/members.py">leave</a>(album_id) -> None</code>
- <code title="delete /api/albums/{album_id}/members/{user_id}">client.albums.members.<a href="./src/gumnut/resources/albums/members.py">remove</a>(user_id, \*, album_id, \*\*<a href="src/gumnut/types/albums/member_remove_params.py">params</a>) -> None</code>
- <code title="post /api/albums/{album_id}/stop-sharing">client.albums.members.<a href="./src/gumnut/resources/albums/members.py">stop_sharing</a>(album_id) -> None</code>

# AlbumAssets

Types:

```python
from gumnut.types import AlbumAssetResponse
```

Methods:

- <code title="get /api/album-assets">client.album_assets.<a href="./src/gumnut/resources/album_assets.py">list</a>(\*\*<a href="src/gumnut/types/album_asset_list_params.py">params</a>) -> <a href="./src/gumnut/types/album_asset_response.py">SyncCursorPage[AlbumAssetResponse]</a></code>
- <code title="get /api/album-assets/{album_asset_id}">client.album_assets.<a href="./src/gumnut/resources/album_assets.py">get</a>(album_asset_id) -> <a href="./src/gumnut/types/album_asset_response.py">AlbumAssetResponse</a></code>

# Events

Types:

```python
from gumnut.types import EventsResponse
```

Methods:

- <code title="get /api/events">client.events.<a href="./src/gumnut/resources/events.py">list</a>(\*\*<a href="src/gumnut/types/event_list_params.py">params</a>) -> SyncEventsPage[Data]</code>
- <code title="get /api/events">client.events.<a href="./src/gumnut/resources/events.py">get</a>(\*\*<a href="src/gumnut/types/event_get_params.py">params</a>) -> <a href="./src/gumnut/types/events_response.py">EventsResponse</a></code>

# Faces

Types:

```python
from gumnut.types import ClusterAssignmentResponse, FaceResponse, FaceDeleteResponse
```

Methods:

- <code title="post /api/faces">client.faces.<a href="./src/gumnut/resources/faces.py">create</a>(\*\*<a href="src/gumnut/types/face_create_params.py">params</a>) -> <a href="./src/gumnut/types/face_response.py">FaceResponse</a></code>
- <code title="get /api/faces/{face_id}">client.faces.<a href="./src/gumnut/resources/faces.py">retrieve</a>(face_id, \*\*<a href="src/gumnut/types/face_retrieve_params.py">params</a>) -> <a href="./src/gumnut/types/face_response.py">FaceResponse</a></code>
- <code title="patch /api/faces/{face_id}">client.faces.<a href="./src/gumnut/resources/faces.py">update</a>(face_id, \*\*<a href="src/gumnut/types/face_update_params.py">params</a>) -> <a href="./src/gumnut/types/face_response.py">FaceResponse</a></code>
- <code title="get /api/faces">client.faces.<a href="./src/gumnut/resources/faces.py">list</a>(\*\*<a href="src/gumnut/types/face_list_params.py">params</a>) -> <a href="./src/gumnut/types/face_response.py">SyncCursorPage[FaceResponse]</a></code>
- <code title="delete /api/faces/{face_id}">client.faces.<a href="./src/gumnut/resources/faces.py">delete</a>(face_id, \*\*<a href="src/gumnut/types/face_delete_params.py">params</a>) -> <a href="./src/gumnut/types/shared/deletion_response.py">DeletionResponse</a></code>

# Bodies

Types:

```python
from gumnut.types import BodyResponse, BodyDeleteResponse
```

Methods:

- <code title="get /api/bodies/{body_id}">client.bodies.<a href="./src/gumnut/resources/bodies.py">retrieve</a>(body_id, \*\*<a href="src/gumnut/types/body_retrieve_params.py">params</a>) -> <a href="./src/gumnut/types/body_response.py">BodyResponse</a></code>
- <code title="patch /api/bodies/{body_id}">client.bodies.<a href="./src/gumnut/resources/bodies.py">update</a>(body_id, \*\*<a href="src/gumnut/types/body_update_params.py">params</a>) -> <a href="./src/gumnut/types/body_response.py">BodyResponse</a></code>
- <code title="get /api/bodies">client.bodies.<a href="./src/gumnut/resources/bodies.py">list</a>(\*\*<a href="src/gumnut/types/body_list_params.py">params</a>) -> <a href="./src/gumnut/types/body_response.py">SyncCursorPage[BodyResponse]</a></code>
- <code title="delete /api/bodies/{body_id}">client.bodies.<a href="./src/gumnut/resources/bodies.py">delete</a>(body_id, \*\*<a href="src/gumnut/types/body_delete_params.py">params</a>) -> <a href="./src/gumnut/types/shared/deletion_response.py">DeletionResponse</a></code>

# Libraries

Types:

```python
from gumnut.types import (
    LibraryResponse,
    LibraryListResponse,
    LibraryDeleteResponse,
    LibraryTrashResponse,
)
```

Methods:

- <code title="post /api/libraries">client.libraries.<a href="./src/gumnut/resources/libraries/libraries.py">create</a>(\*\*<a href="src/gumnut/types/library_create_params.py">params</a>) -> <a href="./src/gumnut/types/library_response.py">LibraryResponse</a></code>
- <code title="get /api/libraries/{library_id}">client.libraries.<a href="./src/gumnut/resources/libraries/libraries.py">retrieve</a>(library_id) -> <a href="./src/gumnut/types/library_response.py">LibraryResponse</a></code>
- <code title="patch /api/libraries/{library_id}">client.libraries.<a href="./src/gumnut/resources/libraries/libraries.py">update</a>(library_id, \*\*<a href="src/gumnut/types/library_update_params.py">params</a>) -> <a href="./src/gumnut/types/library_response.py">LibraryResponse</a></code>
- <code title="get /api/libraries">client.libraries.<a href="./src/gumnut/resources/libraries/libraries.py">list</a>(\*\*<a href="src/gumnut/types/library_list_params.py">params</a>) -> <a href="./src/gumnut/types/library_list_response.py">LibraryListResponse</a></code>
- <code title="delete /api/libraries/{library_id}">client.libraries.<a href="./src/gumnut/resources/libraries/libraries.py">delete</a>(library_id) -> <a href="./src/gumnut/types/shared/deletion_response.py">DeletionResponse</a></code>
- <code title="post /api/libraries/{library_id}/restore">client.libraries.<a href="./src/gumnut/resources/libraries/libraries.py">restore</a>(library_id) -> <a href="./src/gumnut/types/library_response.py">LibraryResponse</a></code>
- <code title="post /api/libraries/{library_id}/trash">client.libraries.<a href="./src/gumnut/resources/libraries/libraries.py">trash</a>(library_id) -> <a href="./src/gumnut/types/shared/deletion_response.py">DeletionResponse</a></code>

## Members

Types:

```python
from gumnut.types.libraries import MembershipPage, MembershipResponse
```

Methods:

- <code title="patch /api/libraries/{library_id}/members/{user_id}">client.libraries.members.<a href="./src/gumnut/resources/libraries/members.py">update</a>(user_id, \*, library_id, \*\*<a href="src/gumnut/types/libraries/member_update_params.py">params</a>) -> <a href="./src/gumnut/types/libraries/membership_response.py">MembershipResponse</a></code>
- <code title="get /api/libraries/{library_id}/members">client.libraries.members.<a href="./src/gumnut/resources/libraries/members.py">list</a>(library_id, \*\*<a href="src/gumnut/types/libraries/member_list_params.py">params</a>) -> <a href="./src/gumnut/types/libraries/membership_response.py">SyncCursorPage[MembershipResponse]</a></code>
- <code title="post /api/libraries/{library_id}/leave">client.libraries.members.<a href="./src/gumnut/resources/libraries/members.py">leave</a>(library_id) -> <a href="./src/gumnut/types/libraries/membership_response.py">MembershipResponse</a></code>
- <code title="delete /api/libraries/{library_id}/members/{user_id}">client.libraries.members.<a href="./src/gumnut/resources/libraries/members.py">remove</a>(user_id, \*, library_id) -> <a href="./src/gumnut/types/libraries/membership_response.py">MembershipResponse</a></code>

## Invitations

Types:

```python
from gumnut.types.libraries import (
    InvitationJoinResponse,
    InvitationLinkResponse,
    InvitationPage,
    InvitationPreviewResponse,
    InvitationResponse,
)
```

Methods:

- <code title="post /api/libraries/invitations">client.libraries.invitations.<a href="./src/gumnut/resources/libraries/invitations.py">create</a>(\*\*<a href="src/gumnut/types/libraries/invitation_create_params.py">params</a>) -> <a href="./src/gumnut/types/libraries/invitation_link_response.py">InvitationLinkResponse</a></code>
- <code title="get /api/libraries/invitations">client.libraries.invitations.<a href="./src/gumnut/resources/libraries/invitations.py">list</a>(\*\*<a href="src/gumnut/types/libraries/invitation_list_params.py">params</a>) -> <a href="./src/gumnut/types/libraries/invitation_response.py">SyncCursorPage[InvitationResponse]</a></code>
- <code title="post /api/libraries/invitations/{invitation_id}/disable">client.libraries.invitations.<a href="./src/gumnut/resources/libraries/invitations.py">disable</a>(invitation_id) -> <a href="./src/gumnut/types/libraries/invitation_response.py">InvitationResponse</a></code>
- <code title="post /api/libraries/invitations/{invitation_id}/join">client.libraries.invitations.<a href="./src/gumnut/resources/libraries/invitations.py">join</a>(invitation_id, \*\*<a href="src/gumnut/types/libraries/invitation_join_params.py">params</a>) -> <a href="./src/gumnut/types/libraries/invitation_join_response.py">InvitationJoinResponse</a></code>
- <code title="get /api/libraries/invitations/{invitation_id}/link">client.libraries.invitations.<a href="./src/gumnut/resources/libraries/invitations.py">link</a>(invitation_id) -> <a href="./src/gumnut/types/libraries/invitation_link_response.py">InvitationLinkResponse</a></code>
- <code title="post /api/libraries/invitations/{invitation_id}/preview">client.libraries.invitations.<a href="./src/gumnut/resources/libraries/invitations.py">preview</a>(invitation_id, \*\*<a href="src/gumnut/types/libraries/invitation_preview_params.py">params</a>) -> <a href="./src/gumnut/types/libraries/invitation_preview_response.py">InvitationPreviewResponse</a></code>

# OAuth

Types:

```python
from gumnut.types import AuthURLResponse, ExchangeResponse, LogoutEndpointResponse
```

Methods:

- <code title="get /api/oauth/auth-url">client.oauth.<a href="./src/gumnut/resources/oauth.py">auth_url</a>(\*\*<a href="src/gumnut/types/oauth_auth_url_params.py">params</a>) -> <a href="./src/gumnut/types/auth_url_response.py">AuthURLResponse</a></code>
- <code title="post /api/oauth/exchange">client.oauth.<a href="./src/gumnut/resources/oauth.py">exchange</a>(\*\*<a href="src/gumnut/types/oauth_exchange_params.py">params</a>) -> <a href="./src/gumnut/types/exchange_response.py">ExchangeResponse</a></code>
- <code title="get /api/oauth/logout-endpoint">client.oauth.<a href="./src/gumnut/resources/oauth.py">logout_endpoint</a>() -> <a href="./src/gumnut/types/logout_endpoint_response.py">LogoutEndpointResponse</a></code>

# People

Types:

```python
from gumnut.types import (
    ClusterMetricsResponse,
    PersonResponse,
    PersonBulkUpdatePeopleResponse,
    PersonDeleteResponse,
)
```

Methods:

- <code title="post /api/people">client.people.<a href="./src/gumnut/resources/people.py">create</a>(\*\*<a href="src/gumnut/types/person_create_params.py">params</a>) -> <a href="./src/gumnut/types/person_response.py">PersonResponse</a></code>
- <code title="get /api/people/{person_id}">client.people.<a href="./src/gumnut/resources/people.py">retrieve</a>(person_id, \*\*<a href="src/gumnut/types/person_retrieve_params.py">params</a>) -> <a href="./src/gumnut/types/person_response.py">PersonResponse</a></code>
- <code title="patch /api/people/{person_id}">client.people.<a href="./src/gumnut/resources/people.py">update</a>(person_id, \*\*<a href="src/gumnut/types/person_update_params.py">params</a>) -> <a href="./src/gumnut/types/person_response.py">PersonResponse</a></code>
- <code title="get /api/people">client.people.<a href="./src/gumnut/resources/people.py">list</a>(\*\*<a href="src/gumnut/types/person_list_params.py">params</a>) -> <a href="./src/gumnut/types/person_response.py">SyncCursorPage[PersonResponse]</a></code>
- <code title="delete /api/people/{person_id}">client.people.<a href="./src/gumnut/resources/people.py">delete</a>(person_id) -> <a href="./src/gumnut/types/shared/deletion_response.py">DeletionResponse</a></code>
- <code title="post /api/people/bulk-update">client.people.<a href="./src/gumnut/resources/people.py">bulk_update_people</a>(\*\*<a href="src/gumnut/types/person_bulk_update_people_params.py">params</a>) -> <a href="./src/gumnut/types/person_bulk_update_people_response.py">PersonBulkUpdatePeopleResponse</a></code>
- <code title="post /api/people/{person_id}/merge">client.people.<a href="./src/gumnut/resources/people.py">merge</a>(person_id, \*\*<a href="src/gumnut/types/person_merge_params.py">params</a>) -> <a href="./src/gumnut/types/person_response.py">PersonResponse</a></code>

# Contributors

Types:

```python
from gumnut.types import ContributorResponse
```

Methods:

- <code title="get /api/contributors">client.contributors.<a href="./src/gumnut/resources/contributors.py">list</a>(\*\*<a href="src/gumnut/types/contributor_list_params.py">params</a>) -> <a href="./src/gumnut/types/contributor_response.py">SyncCursorPage[ContributorResponse]</a></code>

# Ping

Types:

```python
from gumnut.types import PingGetResponse
```

Methods:

- <code title="get /api/server/ping">client.ping.<a href="./src/gumnut/resources/ping.py">get</a>() -> str</code>

# Search

Types:

```python
from gumnut.types import SearchResponse, SearchResultItem
```

Methods:

- <code title="get /api/search">client.search.<a href="./src/gumnut/resources/search.py">search</a>(\*\*<a href="src/gumnut/types/search_search_params.py">params</a>) -> <a href="./src/gumnut/types/search_response.py">SearchResponse</a></code>
- <code title="post /api/search">client.search.<a href="./src/gumnut/resources/search.py">search_assets</a>(\*\*<a href="src/gumnut/types/search_search_assets_params.py">params</a>) -> <a href="./src/gumnut/types/search_response.py">SearchResponse</a></code>

# Stacks

Types:

```python
from gumnut.types import (
    StackResponse,
    StackRemoveAssetsResponse,
    StackCreateStackResponse,
    StackListStacksResponse,
    StackRetrieveStackResponse,
    StackSetCoverResponse,
    StackAddAssetsToStackResponse,
    StackDeleteResponse,
)
```

Methods:

- <code title="delete /api/stacks/{stack_id}">client.stacks.<a href="./src/gumnut/resources/stacks.py">delete</a>(stack_id) -> <a href="./src/gumnut/types/shared/deletion_response.py">DeletionResponse</a></code>
- <code title="post /api/stacks/{stack_id}/assets">client.stacks.<a href="./src/gumnut/resources/stacks.py">add_assets_to_stack</a>(stack_id, \*\*<a href="src/gumnut/types/stack_add_assets_to_stack_params.py">params</a>) -> <a href="./src/gumnut/types/stack_response.py">StackResponse</a></code>
- <code title="post /api/stacks">client.stacks.<a href="./src/gumnut/resources/stacks.py">create_stack</a>(\*\*<a href="src/gumnut/types/stack_create_stack_params.py">params</a>) -> <a href="./src/gumnut/types/stack_response.py">StackResponse</a></code>
- <code title="get /api/stacks">client.stacks.<a href="./src/gumnut/resources/stacks.py">list_stacks</a>(\*\*<a href="src/gumnut/types/stack_list_stacks_params.py">params</a>) -> <a href="./src/gumnut/types/stack_response.py">SyncCursorPage[StackResponse]</a></code>
- <code title="delete /api/stacks/{stack_id}/assets">client.stacks.<a href="./src/gumnut/resources/stacks.py">remove_assets</a>(stack_id, \*\*<a href="src/gumnut/types/stack_remove_assets_params.py">params</a>) -> <a href="./src/gumnut/types/stack_remove_assets_response.py">StackRemoveAssetsResponse</a></code>
- <code title="get /api/stacks/{stack_id}">client.stacks.<a href="./src/gumnut/resources/stacks.py">retrieve_stack</a>(stack_id) -> <a href="./src/gumnut/types/stack_response.py">StackResponse</a></code>
- <code title="patch /api/stacks/{stack_id}">client.stacks.<a href="./src/gumnut/resources/stacks.py">set_cover</a>(stack_id, \*\*<a href="src/gumnut/types/stack_set_cover_params.py">params</a>) -> <a href="./src/gumnut/types/stack_response.py">StackResponse</a></code>

# Tasks

Types:

```python
from gumnut.types import TaskResponse, TaskListResponse, TaskListForAssetResponse
```

Methods:

- <code title="get /api/tasks/">client.tasks.<a href="./src/gumnut/resources/tasks.py">list</a>(\*\*<a href="src/gumnut/types/task_list_params.py">params</a>) -> <a href="./src/gumnut/types/task_list_response.py">TaskListResponse</a></code>
- <code title="get /api/tasks/{task_id}">client.tasks.<a href="./src/gumnut/resources/tasks.py">get</a>(task_id) -> <a href="./src/gumnut/types/task_response.py">TaskResponse</a></code>
- <code title="get /api/tasks/asset/{asset_id}">client.tasks.<a href="./src/gumnut/resources/tasks.py">list_for_asset</a>(asset_id) -> <a href="./src/gumnut/types/task_list_for_asset_response.py">TaskListForAssetResponse</a></code>

# Users

Types:

```python
from gumnut.types import UserResponse
```

Methods:

- <code title="patch /api/users/me">client.users.<a href="./src/gumnut/resources/users.py">update</a>(\*\*<a href="src/gumnut/types/user_update_params.py">params</a>) -> <a href="./src/gumnut/types/user_response.py">UserResponse</a></code>
- <code title="get /api/users/me">client.users.<a href="./src/gumnut/resources/users.py">me</a>() -> <a href="./src/gumnut/types/user_response.py">UserResponse</a></code>
