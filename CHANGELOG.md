# Changelog

## [0.200.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.199.0...v0.200.0) (2027-01-01)


### Features

* **api:** api update ([161420d](https://github.com/gumnut-ai/photos-sdk-python/commit/161420d31118949b5dcbc263c913271d21d65ecf))
* **api:** api update ([a8a963b](https://github.com/gumnut-ai/photos-sdk-python/commit/a8a963b970c5d7eb25e6ea4615dd713a9bd1804e))
* **api:** api update ([670b245](https://github.com/gumnut-ai/photos-sdk-python/commit/670b245af49814833a0ab43edd8b10845eea834b))
* **api:** api update ([32447be](https://github.com/gumnut-ai/photos-sdk-python/commit/32447be72959bb175d49e00c67e4d102859fe8ad))
* **api:** api update ([2e9c85b](https://github.com/gumnut-ai/photos-sdk-python/commit/2e9c85b6a0b82aa8b5ae6ce288bd83344c060d84))
* **api:** api update ([4c410e3](https://github.com/gumnut-ai/photos-sdk-python/commit/4c410e359036e95f462003a291cad285bd01755e))


### Chores

* **deps:** update dependency glob to v14.0.9 [security] ([0e34d84](https://github.com/gumnut-ai/photos-sdk-python/commit/0e34d843d87f14a9fb816214eb4d0a9a8151b352))

## [0.199.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.198.0...v0.199.0) (2026-12-17)

### Documentation

The Python docstrings now explain how asset exclusions affect automatic backups. The SDK methods, parameters and runtime behavior are unchanged. ([73e3408](https://github.com/gumnut-ai/photos-sdk-python/commit/73e3408eac90e565718bf69235fce68401767fac))

* **Permanent deletion** — Gumnut may retain the original file’s SHA-256 checksum and removal reason so backups can skip identical files. The exclusion lasts until the original is added back or the library is permanently deleted.
* **Moves** — Moving an original may leave an exclusion in the source library and clears any matching exclusion in the destination.
* **Checks and uploads** — `assets.check_existence()` returns matching asset exclusions for SHA-256 checks. With `respect_exclusions=True`, `assets.create()` raises `gumnut.ConflictError` (HTTP 409) when the original matches an exclusion in the destination library. For an intentional upload, omit the flag or pass `False` to clear the exclusion on success.

## [0.198.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.197.0...v0.198.0) (2026-12-17)

### Features

* **assets** — `assets.check_existence(checksums=...)` now returns matching asset exclusions alongside `assets`, which still includes items in Trash. Match each entry in `response.exclusions` by its base64-encoded SHA-256 `checksum`, regardless of list order. An empty list means no exclusions matched. `None` means exclusions were not checked, as with older servers, SHA-1 checks and device ID checks. Only the library owner receives the removal `reason` (`"moved_out"` or `"deleted"`). Other readers get `None`. ([3824c6b](https://github.com/gumnut-ai/photos-sdk-python/commit/3824c6b9b28c1a879ef1056381213f1130b3b0f2))
* **assets** — Pass `respect_exclusions=True` to `assets.create()` for automatic backups, even after an existence check. The server checks the original again at upload time. If `gumnut.ConflictError` has `exc.code == "backup_excluded"`, skip that file without retrying. Other 409 conflicts need separate handling. For an intentional upload, omit the flag or pass `False` to allow the file back and clear its exclusion on success. ([dd198dc](https://github.com/gumnut-ai/photos-sdk-python/commit/dd198dc9a31adfcae01b35f32f6197faaf0704ec))

### Documentation

* **assets** — The move and deletion docstrings explain how removals affect automatic backup. Moving a file out or permanently deleting it creates an exclusion. Sending it to Trash alone does not. Moving it into a library clears any matching exclusion there. ([dd198dc](https://github.com/gumnut-ai/photos-sdk-python/commit/dd198dc9a31adfcae01b35f32f6197faaf0704ec))

## [0.197.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.196.0...v0.197.0) (2026-12-11)

### Documentation

* **assets:** the `album_id` docstring of `assets.create()` and `AssetCreateParams` now says that in a first-party Gumnut app session, an album Contributor or Collaborator can upload into the album without write access to its library, and that `library_id` must then name the album's library. ([3adac49](https://github.com/gumnut-ai/photos-sdk-python/commit/3adac4968640dcd7d5be27781cfc65fe42f42a5d))

### API behavior

These come from the API, not this release, and apply to every SDK version:

* Uploading into an album through `assets.create()` with an API key or delegated OAuth token is unchanged: it still needs write access to the album's library.

## [0.196.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.195.0...v0.196.0) (2026-12-10)

### ⚠ BREAKING CHANGES

* **assets, search:** the `contributor_ids` argument, added in 0.195.0, is removed from `assets.list()`, `assets.counts()`, `assets.cluster_by_geo()`, `search.search()` and `search.search_assets()`. Use the new singular `contributor_id` instead (see Features): an asset has one uploader, so the filter takes one user ID, like `album_id`. Passing `contributor_ids` now raises `TypeError`, and type checkers flag it. ([3485124](https://github.com/gumnut-ai/photos-sdk-python/commit/34851247d95715d20f08758da4a38b2273d86395))
* **people, assets:** `PersonResponse.is_favorite` is now `Optional[bool]`, and `FileDataResponse.device_id` and `FileDataResponse.device_asset_id` are now `Optional[str]`. They are `None` for a caller who reaches the person or asset only through a shared album (in the Gumnut app, a `guest` library). Type checkers flag code that uses them without checking for `None`. ([a7ab8ce](https://github.com/gumnut-ai/photos-sdk-python/commit/a7ab8cebe32f6794424acbebdbba658857a2e42e))

### Features

* **albums:** new `albums.link` methods manage an album's shared link. `retrieve()` returns the link: anyone who can read the album gets it while it is on and unexpired, and people who manage the album's sharing get it in any state, with its `settings`. `create()` creates it (on, adding photos allowed, no expiry), or returns the existing link unchanged. `update()` turns it on or off with `link_enabled`, allows adding photos with `add_photos_enabled`, and sets or removes `expires_at`; turning it off and on keeps its URL. `reset()` gives it a new URL: the old one stops working at once, and people who already joined keep their access. `preview()` and `join()` take the `secret` from the link's URL fragment: `preview()` returns the album, its library and the role joining would give, and `join()` admits the caller, or returns their unchanged access, so retrying is safe. ([a7ab8ce](https://github.com/gumnut-ai/photos-sdk-python/commit/a7ab8cebe32f6794424acbebdbba658857a2e42e))
* **albums:** new `albums.members` methods manage who has joined an album. `list()`, for people who manage the album's sharing, returns each member's album `role`, its `role_source`, their `library_role` and the number of live photos and videos they added, as a `SyncCursorPage[AlbumMemberResponse]` (an `AsyncPaginator` on the async client) that pages on `starting_after_id`. `update()` sets a member's role by hand (`role_source="manual"` with a `role`), or sets it back to following the link (`role_source="link"`). `remove()` ends a member's access; pass `reset_link=True` to also give the link a new URL, since a removed member could otherwise rejoin with it. `leave()` ends the caller's own membership, and `stop_sharing()` removes every member, turns the link off and gives it a new URL in one step. Removing or leaving again changes nothing, and none of these change anyone's library access. ([a7ab8ce](https://github.com/gumnut-ai/photos-sdk-python/commit/a7ab8cebe32f6794424acbebdbba658857a2e42e))
* **albums:** the `albums.link` and `albums.members` methods need a first-party Gumnut app session. API keys and delegated OAuth access tokens can't call them: the API rejects them with 403, which the SDK raises as `PermissionDeniedError`. ([a7ab8ce](https://github.com/gumnut-ai/photos-sdk-python/commit/a7ab8cebe32f6794424acbebdbba658857a2e42e))
* **assets, search:** `assets.list()`, `assets.counts()`, `assets.cluster_by_geo()`, `search.search()` and `search.search_assets()` take a new optional `contributor_id` argument that returns only assets uploaded by that user. Pass an asset's `contributor_id` or the `id` of a `contributors.list()` entry, not a name; an ID that matches no contributor returns no assets. ([3485124](https://github.com/gumnut-ai/photos-sdk-python/commit/34851247d95715d20f08758da4a38b2273d86395))

### Documentation

* **people:** the `people.list()` `album_id` docstring now says that each person's `asset_count`, and the `asset_count_*` sorts, count only the album's photos (see API behavior below). ([a7ab8ce](https://github.com/gumnut-ai/photos-sdk-python/commit/a7ab8cebe32f6794424acbebdbba658857a2e42e))
* **people:** the `PersonResponse.is_hidden` and `PersonResponse.thumbnail_face_id` docstrings describe what a caller who reaches people only through a shared album gets: hidden people are never returned to them, and `thumbnail_face_id` is `None` unless that face is on a photo in the album being listed. ([a7ab8ce](https://github.com/gumnut-ai/photos-sdk-python/commit/a7ab8cebe32f6794424acbebdbba658857a2e42e))
* **albums:** the `AlbumResponse.role` docstring now says that in the Gumnut app, a role the caller holds on the album alone can raise it when fetching an album, not only when listing albums. ([a7ab8ce](https://github.com/gumnut-ai/photos-sdk-python/commit/a7ab8cebe32f6794424acbebdbba658857a2e42e))
* **contributors:** the `contributors.list()` docstring now says to pass an entry's `id` as `contributor_id`, and the `search.search()` `query` docstring says to filter by uploader with `contributor_id` rather than in the query text. ([3485124](https://github.com/gumnut-ai/photos-sdk-python/commit/34851247d95715d20f08758da4a38b2273d86395))

### API behavior

These come from the API, not this release, and apply to every SDK version:

* `people.list()` with `album_id` now counts only that album's photos in each person's `asset_count` and in the `asset_count_*` sorts, for every caller.
* In the Gumnut app, someone who joined a shared album but has no access to its library can now read that album's photos, people and contributors. They get the narrowed values described above.
* The API no longer accepts `contributor_ids`. Upgrade to this release and pass `contributor_id` instead.

## [0.195.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.194.0...v0.195.0) (2026-12-09)

### ⚠ BREAKING CHANGES

* **libraries:** `LibraryResponse.asset_count` and `LibraryResponse.storage_used_bytes` are now `Optional[int]` and are `None` for a `guest` library, and `LibraryResponse.role` can now be `"guest"`. Type checkers flag code that uses either count without checking for `None`, or that handles only the `owner`, `viewer` and `collaborator` roles. A `guest` entry is a library the caller reaches only through albums they joined, and only the Gumnut app's own sessions get one: API keys, OAuth tokens and MCP never do, so their responses keep the old values. ([6a384e0](https://github.com/gumnut-ai/photos-sdk-python/commit/6a384e001835e869b326f21b1e844dc15a695a95))
* **albums:** `AlbumResponse` has a new required `role` field (see Features), so code or tests that construct an `AlbumResponse` directly now need to pass it. ([6a384e0](https://github.com/gumnut-ai/photos-sdk-python/commit/6a384e001835e869b326f21b1e844dc15a695a95))

### Features

* **contributors:** new `contributors.list()` lists the users who uploaded a library's live assets, or, with `album_id`, the live assets in one album. Each `ContributorResponse` has `id`, `display_name` (`None` when no display name is available) and `asset_count`, the number of those assets the user uploaded. Results are ordered by `asset_count`, highest first, and include only active accounts with live uploads in that scope. It returns a `SyncCursorPage[ContributorResponse]` (an `AsyncPaginator` on the async client) that pages on `starting_after_id` with `limit` from 1 to 200 (default 20), like `people.list()`. Use it to show a name for an asset's `contributor_id` and to offer a contributor filter. ([ec83a15](https://github.com/gumnut-ai/photos-sdk-python/commit/ec83a1507094ad413b54b316a5a2972c8ed3f776))
* **assets:** `AssetResponse` has a new `contributor_id` field, the ID of the user who uploaded the asset. It is `None` when no uploader is recorded: the asset predates upload attribution, or the uploader's user record was removed. A deleted account is deactivated and keeps its ID. Look up display names with `contributors.list()`; an ID with no entry there has no display name to show. ([5aebd42](https://github.com/gumnut-ai/photos-sdk-python/commit/5aebd42160da9942e9a4462aa519305575992e16))
* **assets:** `assets.list()`, `assets.counts()`, `assets.cluster_by_geo()`, `search.search()` and `search.search_assets()` take a new optional `contributor_ids` argument that returns only assets uploaded by any of the given users. Pass an asset's `contributor_id` or the `id` of a `contributors.list()` entry; an ID that matches no contributor adds no assets. It accepts up to 200 IDs and narrows results together with the other filters, such as album and person. ([5aebd42](https://github.com/gumnut-ai/photos-sdk-python/commit/5aebd42160da9942e9a4462aa519305575992e16))
* **assets:** `assets.create()` takes a new optional `album_id` argument that uploads straight into an album. The album must be live and in the upload's library, or the call raises `NotFoundError` (404) and nothing is stored. When the call succeeds, the asset is in that album, including when the upload deduplicates to an existing asset. The response is unchanged and does not say whether the asset was newly added to the album or already in it. ([94d08b9](https://github.com/gumnut-ai/photos-sdk-python/commit/94d08b95b281a19edb14eed57871bfc8662d4801))
* **albums:** `AlbumResponse` has a new `role` field, the caller's role in the album: `owner`, `collaborator`, `contributor` or `viewer`. For a library member it is at least their library role; in the Gumnut app, a role they hold on the album alone can raise it when listing albums. ([6a384e0](https://github.com/gumnut-ai/photos-sdk-python/commit/6a384e001835e869b326f21b1e844dc15a695a95))
* **libraries:** `LibraryResponse` has a new `joined_album_count` field: for a `guest` library, the number of albums the caller joined in it, and `None` for every other role. ([6a384e0](https://github.com/gumnut-ai/photos-sdk-python/commit/6a384e001835e869b326f21b1e844dc15a695a95))

### Documentation

* **albums:** the `AlbumResponse.asset_count` docstring now says it counts only live assets and excludes assets in trash, as described under API behavior below. ([15e805f](https://github.com/gumnut-ai/photos-sdk-python/commit/15e805f0f6354b1677d627b68393f1c2e2c368c6))
* **users:** the `UserResponse.face_detection_preference` docstring now describes the opt-in rule under API behavior below. The field itself is unchanged. ([6f0ef16](https://github.com/gumnut-ai/photos-sdk-python/commit/6f0ef16dcdf17136d3ed11e85b645204650360ac))
* **libraries:** the `libraries.list()` and `albums.list()` docstrings describe guest libraries in the Gumnut app: the library list ends with a `guest` entry for each library the user reaches only through albums they joined, and `albums.list()` on one lists only the live albums they joined, so `state="trashed"` lists none. ([6a384e0](https://github.com/gumnut-ai/photos-sdk-python/commit/6a384e001835e869b326f21b1e844dc15a695a95))
* **search:** the `search.search()` `query` docstring now says to filter by uploader with `contributor_ids` rather than in the query text. ([29237da](https://github.com/gumnut-ai/photos-sdk-python/commit/29237da6b2cf19aa05ed6c08928b50642b2ff8a5))
* **assets, search:** the `person_ids` docstrings say the 200-ID limit counts repeated and comma-delimited values together, and the search methods now state the limit too (see API behavior below). ([f59f1a4](https://github.com/gumnut-ai/photos-sdk-python/commit/f59f1a411ac4ff34f8b2e45b73d8e95ed42c8bcc))

### API behavior

These come from the API, not this release, and apply to every SDK version:

* `AlbumResponse.asset_count` now counts only the album's live assets. It goes down when a member is moved to trash and back up when it is restored; an album whose only assets are in trash reports 0.
* `assets.create()` now looks for a duplicate before checking storage caps. Re-uploading a file whose bytes already exist in the target library returns the existing asset with 200 even when the library owner or the library is at its storage cap, so a retry of an upload that already reached the server succeeds. Any other upload at a storage cap is still refused with 507.
* Automatic face detection now needs an explicit on preference. While `UserResponse.face_detection_preference` is `None` (not chosen yet), new photos are no longer detected automatically; it is also subject to regional availability. Existing faces and manual tagging are unaffected, and turning detection on later does not go back over photos skipped in the meantime.
* `search.search()` and `search.search_assets()` now raise `UnprocessableEntityError` (422) when `person_ids` has more than 200 distinct IDs, as `assets.list()`, `assets.counts()` and `assets.cluster_by_geo()` already did. IDs are counted after splitting comma-delimited values and removing duplicates.

## [0.194.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.193.0...v0.194.0) (2026-12-04)

### Features

* **album-assets:** `album_assets.list()` takes a new optional `asset_state` keyword argument, `live` or `all`. It is typed `Literal["live", "all"]` on both the sync and async clients. The default, `live`, behaves as before and leaves out memberships of photos in the trash. `all` also returns memberships of photos in the trash. Memberships of albums in the trash are never returned, whichever value you pass. Fetching one membership by ID still reports not found when its photo is in the trash, so a row returned by `all` can be not found when fetched by ID. A server that predates the option ignores it and returns only live memberships, so use it against an up-to-date API. ([68c8bac](https://github.com/gumnut-ai/photos-sdk-python/commit/68c8bac379e4843c2968d10e2ead4adbde897ca9))

### Documentation

* **events:** the `events.list()` docstring now says that a client which keeps a trashed photo's memberships and hides them can read memberships with `asset_state=all` instead of re-reading them on `asset_trashed` and `asset_restored`, and that the same read after `album_restored` also returns memberships of photos still in the trash. The behavior itself is unchanged. ([68c8bac](https://github.com/gumnut-ai/photos-sdk-python/commit/68c8bac379e4843c2968d10e2ead4adbde897ca9))

## [0.193.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.192.0...v0.193.0) (2026-12-04)

### ⚠ BREAKING CHANGES

* **stacks:** `stacks.remove_assets()` now reports which assets it removed. It returns a `StackRemoveAssetsResponse` with two lists of asset IDs instead of an empty `DeletionResponse`. `removed_assets` lists the IDs this call took out of the stack. `not_in_stack_assets` lists every other requested ID: IDs that were never in the stack, IDs another request removed first, and IDs an earlier attempt removed before the SDK retried the call. These are not errors. Each distinct requested ID appears in exactly one list, in no guaranteed order. A removal that leaves fewer than 2 members still ungroups the rest, but only requested IDs are listed; once a stack is gone, a later call raises `NotFoundError`. To undo a removal, re-add only `removed_assets`. `StackRemoveAssetsResponse` is no longer an alias of `DeletionResponse`, so `isinstance(result, DeletionResponse)` is now `False` and type checkers reject annotating the result as `DeletionResponse`; use `StackRemoveAssetsResponse` instead. ([7a22500](https://github.com/gumnut-ai/photos-sdk-python/commit/7a225001ef60867036dc793c722d0cbabd819724))

### Documentation

* **stacks:** the `stacks` method docstrings describe stack behavior in plainer terms, such as how `create_stack()` and `add_assets_to_stack()` move a whole stack when you include its chosen cover. The behavior itself is unchanged. ([839c7a1](https://github.com/gumnut-ai/photos-sdk-python/commit/839c7a185e45bac3941ecb2a775ab8ed73c584c6))

## [0.192.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.191.0...v0.192.0) (2026-12-03)

### Documentation

* **albums:** the `albums.delete()`, `albums.trash()`, `albums.restore()`, `albums.create()` and `albums.update()` docstrings describe the album trash rules under API behavior below, and `albums.assets_associations.remove()` now suggests moving an album to trash rather than deleting it. ([1faf646](https://github.com/gumnut-ai/photos-sdk-python/commit/1faf646672ed5ad9b651bd7417c0be92d072258d)), ([c574380](https://github.com/gumnut-ai/photos-sdk-python/commit/c574380dd3b3b095f30a5627ae221a195a31ca0e))

### API behavior

These come from the API, not this release, and apply to every SDK version:

* `albums.delete()` now permanently deletes only an album that is already in trash, and only the library owner can call it. It raises `ConflictError` (409) for an album that is not in trash, so call `albums.trash()` first, and `PermissionDeniedError` (403) for a collaborator or viewer, or for an API key or OAuth token without permanent-delete permission. It still succeeds without a change if the album is already gone. Permanent deletion cannot be undone.
* An album in trash no longer keeps its name reserved, as the 0.191.0 notes said. `albums.create()` and `albums.update()` ignore albums in trash, so creating an album with a name used only by an album in trash makes a new, separate album, and renaming to that name succeeds. `albums.restore()` raises `ConflictError` (409) if a live album now has the same name, ignoring case and surrounding whitespace; the album stays in trash, so rename the live album, then restore.

## [0.191.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.190.0...v0.191.0) (2026-12-02)

### Features

* **albums:** albums can now be moved to trash and restored. `albums.trash(album_id)` hides an album from album lists, album filters and search, but keeps its name, description, cover and assets; the photos themselves stay in the library. `albums.restore(album_id)` brings it back unchanged and returns the `AlbumResponse`. Both are safe to repeat. An album left in trash is permanently deleted after 90 days. `albums.delete()` still deletes the album permanently, in or out of trash. ([acb1891](https://github.com/gumnut-ai/photos-sdk-python/commit/acb189139399fb5a05f8e30131685368a10608eb))
* **albums:** `AlbumResponse` has a new `trashed_at` field, set while the album is in trash and `None` otherwise. `albums.retrieve()` still returns an album in trash, with `trashed_at` set. ([0a4f618](https://github.com/gumnut-ai/photos-sdk-python/commit/0a4f6189f7c75281f52a2e4bccdd48dc13f9b3a2)), ([d3d169a](https://github.com/gumnut-ai/photos-sdk-python/commit/d3d169af2089bf4cc2bd42023e5f736e4a4a6476))
* **albums:** `albums.list()` takes a `state` parameter: `"live"` (the default), `"trashed"` (most recently trashed first) or `"all"`. ([0a4f618](https://github.com/gumnut-ai/photos-sdk-python/commit/0a4f6189f7c75281f52a2e4bccdd48dc13f9b3a2))
* **events:** `events.get()` and `events.list()` can return the new `album_trashed` and `album_restored` event types. `album_deleted` still means permanent deletion. Neither comes with `album_asset_*` events: on `album_trashed`, drop the album from your copy; on `album_restored`, re-read the album and its memberships. ([0a4f618](https://github.com/gumnut-ai/photos-sdk-python/commit/0a4f6189f7c75281f52a2e4bccdd48dc13f9b3a2))

### API behavior

These come from the API, not this release, and apply to every SDK version:

* `albums.list()` now leaves out albums in trash unless you pass `state="trashed"` or `state="all"`.
* `albums.update()`, `albums.assets_associations.add()` and `albums.assets_associations.remove()` raise `NotFoundError` while the album is in trash. Restore it first.
* An album in trash keeps its name reserved: `albums.create()` or `albums.update()` with that name raises `ConflictError` (409).

## [0.190.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.189.0...v0.190.0) (2026-12-02)

### ⚠ BREAKING CHANGES

* **albums:** `albums.assets_associations.remove()` now reports which assets it removed. It returns an `AssetsAssociationRemoveResponse` with two lists of asset IDs instead of an empty `DeletionResponse`. `removed_assets` lists the IDs this call removed from the album. `not_in_album_assets` lists every other requested ID: IDs that were never in the album, IDs another request removed first, and IDs an earlier attempt removed before the SDK retried the call. These are not errors. Each distinct requested ID appears in exactly one list, in no guaranteed order. To undo a removal, re-add only `removed_assets`. `AssetsAssociationRemoveResponse` is no longer an alias of `DeletionResponse`, so `isinstance(result, DeletionResponse)` is now `False` and type checkers reject annotating the result as `DeletionResponse`; use `AssetsAssociationRemoveResponse` instead. ([c0320b4](https://github.com/gumnut-ai/photos-sdk-python/commit/c0320b48cfee1dedeeae7249bdac5f74a415be5f))

## [0.189.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.188.0...v0.189.0) (2026-11-24)

### Features

* **events:** add `events.list()`, which takes the same parameters as `events.get()` and fetches later pages as you iterate. Each page is a `SyncEventsPage` (`AsyncEventsPage` on `AsyncGumnut`) with `data`, `has_more`, `next_cursor` and `as_of`. To sync a local copy, iterate with `iter_pages()`: apply each page, then store its `next_cursor` to pass as `after_cursor` next time. ([053ac5c](https://github.com/gumnut-ai/photos-sdk-python/commit/053ac5ca32e3a030f3666afe247d95659b8a3733)), ([5e6a0b0](https://github.com/gumnut-ai/photos-sdk-python/commit/5e6a0b0dc6b5b07ee8c42f1c1b46f74714aa09ad))
* **errors:** API errors have a `code` attribute with the machine-readable code that the library sharing methods (`libraries.members` and `libraries.invitations`) return beside `detail`. It is `None` for other errors. ([f3be342](https://github.com/gumnut-ai/photos-sdk-python/commit/f3be3429da0386f096108417c6fba585297e6bf5))
* **errors:** error messages now show the API's `detail`, such as `404 Asset not found`, instead of `Error code: 404 - {'detail': 'Asset not found'}`. A list of validation errors is summarized as `body.name: Field required; ...`. A body without a usable `detail` keeps the old format. This changes `str(error)` and `error.message`; if your code matches on that text, check the exception class, `status_code`, `body` or the new `code` instead. ([5e677af](https://github.com/gumnut-ai/photos-sdk-python/commit/5e677af722261c2f6912ee1e741faece01041c4d))

### Bug Fixes

* **oauth:** `oauth.auth_url()`, `oauth.exchange()`, `oauth.logout_endpoint()` and `ping.get()` now work on a client created without an API key, and never send an `Authorization` header. Before, they raised `TypeError` on a keyless client. A new "OAuth tokens" section in the README shows how to sign a person in and pass the `access_token` from `exchange()` as `api_key`. ([a171a60](https://github.com/gumnut-ai/photos-sdk-python/commit/a171a60f8409370640d9a3c714057ec41600dd96))
* **retries:** `faces.create()` and `feedback.submit()` no longer retry by default, because a retry after a lost response could create a duplicate face or send a duplicate report. To retry them, set the client's `max_retries` to a value other than the default, 2. See "Method defaults" in the README. ([390dff1](https://github.com/gumnut-ai/photos-sdk-python/commit/390dff13486a69bf27cfda90e675c2634df4760d))
* **client:** `copy()` and `with_options()` keep the original client's settings instead of reading the environment again. A copy of a client without an API key no longer picks up `GUMNUT_API_KEY`, a copy keeps its headers rather than re-reading `GUMNUT_CUSTOM_HEADERS`, and `set_default_headers` now also replaces the headers from that variable. ([4158fd3](https://github.com/gumnut-ai/photos-sdk-python/commit/4158fd31b037594867ad6a4a81211236f9141bb7)), ([12bc39c](https://github.com/gumnut-ai/photos-sdk-python/commit/12bc39c3f7e25e7e47cf1c0ebafb92431efc3c24))
* **assets:** the type of each update's `change` in `assets.bulk_update_assets()` no longer accepts keys other than its documented fields, so type checkers flag a misspelled field. The API already rejected unknown fields with 422. ([1b61780](https://github.com/gumnut-ai/photos-sdk-python/commit/1b6178090c6420b35dd3dc33e0c311b80590c20f))

### Documentation

* Method docstrings no longer name MCP tools, such as `list_assets` or `trash_assets`, that are not SDK methods. They describe the related operation instead. ([ed9a0c9](https://github.com/gumnut-ai/photos-sdk-python/commit/ed9a0c9c22ff78ac1658266f5a4fd0dc6c71eac5))
* **api keys, libraries:** the `api_keys`, `libraries.members` and `libraries.invitations` methods document that they need a first-party Gumnut app session, and that API keys and OAuth access tokens get 403. ([1b61780](https://github.com/gumnut-ai/photos-sdk-python/commit/1b6178090c6420b35dd3dc33e0c311b80590c20f))
* **people:** `people.merge()` documents that it returns 409 and merges nothing when a concurrent change to the people's faces collides with it; retry the request unchanged. ([1b61780](https://github.com/gumnut-ai/photos-sdk-python/commit/1b6178090c6420b35dd3dc33e0c311b80590c20f))
* The README's versioning section now says any minor release (0.x.0) may include breaking changes, and suggests pinning to a minor version with `~=`. ([69c278d](https://github.com/gumnut-ai/photos-sdk-python/commit/69c278dbbf5afa80678a67b04d2aeee2533abc3d))

### Chores

* **types:** add `DeletionResponse` and `StackResponse` to `gumnut.types`. Methods that return an empty acknowledgment, such as `assets.delete()`, `assets.trash()` and `albums.delete()`, are now typed to return `DeletionResponse`, and `stacks.create_stack()`, `retrieve_stack()`, `add_assets_to_stack()` and `set_cover()` return `StackResponse`, and `list_stacks()` returns a page of them. The old names, such as `AssetTrashResponse` and `StackCreateStackResponse`, stay importable as aliases of these classes, so existing imports, annotations and `isinstance()` checks keep working. ([6c6b3a1](https://github.com/gumnut-ai/photos-sdk-python/commit/6c6b3a13a235f2697214f648cc31c450d5018a58))
* The source distribution now contains only the package source and its docs; tests and repository scripts are no longer included. The license names Gumnut Labs LLC. ([69c278d](https://github.com/gumnut-ai/photos-sdk-python/commit/69c278dbbf5afa80678a67b04d2aeee2533abc3d))

## [0.188.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.187.0...v0.188.0) (2026-11-19)

### ⚠ BREAKING CHANGES

* **python:** the SDK now requires Python 3.11 or later. Python 3.10 reached end of life in October 2026. Python 3.15 is now supported. ([f4a7f7a](https://github.com/gumnut-ai/photos-sdk-python/commit/f4a7f7a357ea12942ebb6f2c6c45cfa95fd2d49d)), ([ac6ecc6](https://github.com/gumnut-ai/photos-sdk-python/commit/ac6ecc6c24cfd56df14f4f7b607a2512931aa1c1))

### Features

* **uploads:** `assets.create()`, `assets.versions.append()`, and `assets.versions.replace()` no longer retry by default. They time out after 10 minutes, or after the file's upload time at 125,000 bytes per second if that is longer. Before, a large upload could hit the 60-second default timeout and then be uploaded again from the start. To override this, set `max_retries` or `timeout` on the client, or pass `timeout` to the method. See "Method defaults" in the README. ([19d212c](https://github.com/gumnut-ai/photos-sdk-python/commit/19d212c10436eb3ad0776108e959b6440703d897)), ([6ffe635](https://github.com/gumnut-ai/photos-sdk-python/commit/6ffe63549e422c727cf9fdb22a400e2c601be55a))

### Bug Fixes

* The SDK now identifies itself with `X-Gumnut-*` request headers, such as `X-Gumnut-Lang`, `X-Gumnut-Package-Version` and `X-Gumnut-Retry-Count`. These replace the `X-Stainless-*` headers. If your code sets or reads one of them, switch to the new name. ([b67bd30](https://github.com/gumnut-ai/photos-sdk-python/commit/b67bd30918ace33e7de935e92f292f45638be641))
* The package metadata now lists Gumnut Labs as the author and links the changelog and docs.gumnut.ai. ([b67bd30](https://github.com/gumnut-ai/photos-sdk-python/commit/b67bd30918ace33e7de935e92f292f45638be641)), ([43c9d68](https://github.com/gumnut-ai/photos-sdk-python/commit/43c9d68dd82b3925d456a6e413bf47b12aaeadad))

### Documentation

* The README examples now run as written, and CI checks them. The first example now calls `users.me()`. ([db825ae](https://github.com/gumnut-ai/photos-sdk-python/commit/db825ae2fa54035165012f143b596234d71a7ae6)), ([d8543c3](https://github.com/gumnut-ai/photos-sdk-python/commit/d8543c39d1960a2c06ea93d23a1f3a901adfa108))
* The README, SECURITY.md and file headers no longer mention Stainless. ([fb00891](https://github.com/gumnut-ai/photos-sdk-python/commit/fb008918babfb7f8547b68fb9e317a50bc19a9fa)), ([f4a7f7a](https://github.com/gumnut-ai/photos-sdk-python/commit/f4a7f7a357ea12942ebb6f2c6c45cfa95fd2d49d))

### Chores

* Releases are now built in a separate job without publish credentials, and PyPI uploads carry build attestations. ([2a8b377](https://github.com/gumnut-ai/photos-sdk-python/commit/2a8b377a47b4b51a1c221943aadc209f02e5afc2))

## [0.187.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.186.0...v0.187.0) (2026-11-17)

### Features

* **search:** pass `asset_id` to `search.search()` or `search.search_assets()` to find photos that look like one already in the library, as an uploaded `image` would. A `query` is then optional; `search_assets()` accepts `image` or `asset_id`, not both. ([421e779](https://github.com/gumnut-ai/photos-sdk-python/commit/421e779b4f4b736397e68c537d40f99ef7705509))

### Bug Fixes

* **search:** `search_assets()` now sends array fields such as `person_ids` and `ratings` as repeated form fields. They were sent as `person_ids[]` and `ratings[]`, which the API ignored, so those filters were silently dropped. ([b83045d](https://github.com/gumnut-ai/photos-sdk-python/commit/b83045d369fd6c0f2f926e492aff359fd52b7a8b))

## [0.186.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.185.0...v0.186.0) (2026-11-15)

### ⚠ BREAKING CHANGES

* **assets:** each item of `AssetResponse.bodies` is now a `BodyResponse`, exported from `gumnut.types`. It replaces `gumnut.types.asset_response.Body` and has the same fields; update imports of the old name. ([cbc8993](https://github.com/gumnut-ai/photos-sdk-python/commit/cbc899311b24e079db4e20d32c1e989e080c3e1a))

### Features

* **bodies:** add `client.bodies` with `list()`, `retrieve()`, `update()`, and `delete()`. A body is a person in a photo without a face record, such as someone facing away from the camera. `list()` returns bodies newest first, filtered by `asset_id`, `person_id`, or `ids`. `update()` links a body to a person, or removes its person with `person_id=None`. `delete()` deletes a body that is not a person, keeping the asset and any person it was linked to. ([cbc8993](https://github.com/gumnut-ai/photos-sdk-python/commit/cbc899311b24e079db4e20d32c1e989e080c3e1a))
* **bodies:** pass `include=["candidates"]` to `bodies.list()` or `bodies.retrieve()` to get each body's `candidates`: up to five named people who may be the person in it, best match first. ([4f755c9](https://github.com/gumnut-ai/photos-sdk-python/commit/4f755c926745915c099dc5d4639c82b46c7aed36)), ([cbc8993](https://github.com/gumnut-ai/photos-sdk-python/commit/cbc899311b24e079db4e20d32c1e989e080c3e1a))

## [0.185.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.184.0...v0.185.0) (2026-11-13)

### ⚠ BREAKING CHANGES

* **events:** remove `created_at_lt` from `events.get()`. Drop the argument when upgrading. Store `next_cursor` and pass it as `after_cursor` to resume. Use `as_of` to give several reads the same bound. ([195efa3](https://github.com/gumnut-ai/photos-sdk-python/commit/195efa3e959dc6fdc0a570e03b11d5684414169a))
* **assets:** remove `person_id` from `assets.counts()`. Pass `person_ids` with a one-element list to count assets for one person. ([195efa3](https://github.com/gumnut-ai/photos-sdk-python/commit/195efa3e959dc6fdc0a570e03b11d5684414169a))
* **people filters:** `person_ids` now matches assets through either a detected face or a linked body by default. Set `person_link` to `face` to keep face-only matching, or `body` for linked-body matches. The option is available on asset listing, counts, geo clusters, and both search methods. Person `asset_count` now includes distinct assets linked by a body. ([dfe802f](https://github.com/gumnut-ai/photos-sdk-python/commit/dfe802fb590e6748282e819d02968ea50e4f47be))

### Features

* **assets:** request `include=bodies` when listing, retrieving, or searching assets to get boxes for people detected without a face record, with a person ID when linked. ([148471b](https://github.com/gumnut-ai/photos-sdk-python/commit/148471b7aa92088c11c6b17c9075ff6a3ce7ed0d))
* **events:** the feed accepts `body` in `entity_types` and can return `body_created`, `body_updated`, and `body_deleted`. ([accba2d](https://github.com/gumnut-ai/photos-sdk-python/commit/accba2d97bef2b7424afd9ef50f48a345d4b06cf))

### Documentation

* **people:** describe how merges reassign bodies and how deleting a person leaves their bodies unassigned. ([4033b72](https://github.com/gumnut-ai/photos-sdk-python/commit/4033b7265827b4cd78ad19025838a4af1b64a348))
* **users:** document the 403 response when a selected-library credential sets `immich_library_id` outside its grant. ([d83bcec](https://github.com/gumnut-ai/photos-sdk-python/commit/d83bcec3f4bb1d81b551ce1a4ac8ae32980253ee))

## [0.184.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.183.0...v0.184.0) (2026-11-11)


### Features

* **assets:** add `altitude`, the GPS altitude in meters, to `assets.update_asset()` and to each update's `change` in `assets.bulk_update_assets()`. It must be finite; zero and negative values are valid. Altitude is independent of `latitude` and `longitude`: updating coordinates leaves an omitted altitude unchanged, and changing altitude does not refresh location names. Pass `None` to remove the altitude you set and reveal a lower-priority value, such as the one embedded in the file. ([c689864](https://github.com/gumnut-ai/photos-sdk-python/commit/c6898647a79e8e663a9a3679cab90874dc4d54ba))
* **assets:** add `source` to `assets.update_asset()` and to each update's `change` in `assets.bulk_update_assets()`: `"user"` (the default) or `"import"`. Use `"import"` to record metadata carried over from another photo service as imported values rather than user edits. User edits take precedence over imported values, and imported values over metadata embedded in the file. Passing `None` for a field clears only the chosen source's value, revealing the next one in that order. Omitting `source` keeps the existing behavior. With `"import"`, a timezone-aware `original_datetime` is treated as an instant: its local capture time is inferred from the file or the asset's coordinates, and is otherwise shown provisionally in UTC. ([61e1e5b](https://github.com/gumnut-ai/photos-sdk-python/commit/61e1e5bcd4b3b5c5d13c53200a570bb789702156))

### Documentation

* **search:** `search.search_assets()` documents that `image` can be at most 25 MiB. The API rejects a larger image with 413. ([2701bdc](https://github.com/gumnut-ai/photos-sdk-python/commit/2701bdc6cc29ce265d2faca30bbfc76470fc9a80))

## [0.183.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.182.0...v0.183.0) (2026-11-02)


### ⚠ BREAKING CHANGES

* **python:** require Python 3.10 or newer. Python 3.9 reached end of life in October 2025, and patched releases of `anyio` and `aiohttp` no longer support it. On Python 3.9, pip keeps installing 0.182.0, the last release that supports it. ([9b7fcbd](https://github.com/gumnut-ai/photos-sdk-python/commit/9b7fcbd31d9b9b2ae7cc46f9ba46f07411023679))

### Chores

* **deps:** refresh the repository's development lockfile with security fixes: `certifi` 2026.10.18, `aiohttp` 3.14.5 and `multidict` 7.1.0. The lockfile also drops the versions it kept for Python 3.9 (`aiohttp` 3.13.5, `anyio` 4.12.1, `multidict` 6.7.1 and `pytest` 8.4.2), which had no patched releases for 3.9. Installed dependency ranges are unchanged, so a fresh install on Python 3.10 or newer already resolves patched versions. ([218ca89](https://github.com/gumnut-ai/photos-sdk-python/commit/218ca89370bc87d759b0641b1e587bcf3971d097)), ([9b7fcbd](https://github.com/gumnut-ai/photos-sdk-python/commit/9b7fcbd31d9b9b2ae7cc46f9ba46f07411023679))

## [0.182.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.181.0...v0.182.0) (2026-11-01)


### ⚠ BREAKING CHANGES

* **sync:** remove `client.sync`, including `client.sync.projection_reads.read()` and the types under `gumnut.types.sync`. `POST /api/sync/projection-reads` is now a private first-party route, outside the public API. Earlier SDK versions can still send it, but it can change without notice. ([7831dfd](https://github.com/gumnut-ai/photos-sdk-python/commit/7831dfd1988c557748918d95a5e0f9f80cb6525a))

### Documentation

* **search:** `search.search()` documents that indexed videos can match visible content in their stored display frame as well as text. Audio, motion and the full clip are not analyzed. ([23e5267](https://github.com/gumnut-ai/photos-sdk-python/commit/23e5267c542ffe5b6e3660bd584575910f122471))
* **readme:** the nested-parameters example now uses `client.faces.create()`. ([50c87ba](https://github.com/gumnut-ai/photos-sdk-python/commit/50c87bada32ff05c61691d8ded10c04d0c2dd6eb))

## [0.181.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.180.0...v0.181.0) (2026-10-31)


### Deprecations

* **search:** deprecate `SearchResultItem.distance`; use `match_strength` to judge how closely a text search result matches. The field is still returned with the same type, and reading it raises no warning. ([e776bb1](https://github.com/gumnut-ai/photos-sdk-python/commit/e776bb1ce0494d1e89c175222ce173ccfa546aa9))

## [0.180.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.179.1...v0.180.0) (2026-10-30)


### ⚠ BREAKING CHANGES

* **search:** searches now require content, so a filter-only search returns 422. `search.search()` needs a nonblank `query`, and `search.search_assets()` needs a nonblank `query`, an `image`, or both. Structured filters only narrow content matches; use `assets.list()` to browse by filters alone. The parameter types are unchanged. ([6bedee7](https://github.com/gumnut-ai/photos-sdk-python/commit/6bedee755997e5b856fe02148315d1d84e64517d))

### Features

* **search:** add `SearchResultItem.match_strength`: `best`, `possible` or `None`. `best` results are strong matches and come first; `possible` results follow and are often unrelated. It is `None` when the search did not judge the result, such as an image search. ([b50c69a](https://github.com/gumnut-ai/photos-sdk-python/commit/b50c69a820c80433c32b61e53ff78e97cca10522))
* **faces:** add `FaceResponse.assignment_source`, which says how a face's current person was assigned: `assigned`, `clustered`, `auto_merged` or `manual`. `manual` records an explicit client assignment, confirmation or manual person merge; it does not establish individual human review, and it is independent of how the face box was created. ([d8e8c19](https://github.com/gumnut-ai/photos-sdk-python/commit/d8e8c19acddcf6dd8171966ed421f870136740e8))
* **faces:** `ClusterAssignmentResponse.candidates` now contains named people only. ([90a584d](https://github.com/gumnut-ai/photos-sdk-python/commit/90a584d4ac88cd6baa4c9fea947fcd190410a5e8))
* **sync:** add `client.sync.projection_reads.read()` with typed `roots`, `baseline_begin`, `baseline_page` and `relation_page` requests for the immutable `gumnut-library` version 1 contract. The exported types cover root keys and outcomes, complete projection bundles, current library scope, semantic schema/hash, finite enumeration metadata and structured error details. Face projections include their original coordinate-frame dimensions. ([d3980f4](https://github.com/gumnut-ai/photos-sdk-python/commit/d3980f4f5ee7ff49502023cf68b1bdc99d125908))

### Documentation

* **search:** `SearchResponse.data` documents that `best` matches come before `possible` ones when `match_strength` is set. ([b50c69a](https://github.com/gumnut-ai/photos-sdk-python/commit/b50c69a820c80433c32b61e53ff78e97cca10522))
* **sync:** explain that each content response comes from one current read-only source snapshot. Enumeration tokens bound a finite selection; they do not retain a snapshot or grant authorization. Consumers must install complete bundles and their progress atomically and reconcile changes through the event feed. The SDK supplies typed requests and responses, rather than implementing local storage or a reconciliation engine. ([d3980f4](https://github.com/gumnut-ai/photos-sdk-python/commit/d3980f4f5ee7ff49502023cf68b1bdc99d125908))
* **assets:** document `large` image and `large_image` video-still variants in `AssetResponse.asset_urls`; the existing variant dictionary type is unchanged. ([9ca7b68](https://github.com/gumnut-ai/photos-sdk-python/commit/9ca7b6835904c0ae2510dacdac3a0a257a9eb56b))
* **faces:** clarify assigning/removing a person and retaining versus deleting a face detection. Existing method signatures are unchanged. ([9f0d345](https://github.com/gumnut-ai/photos-sdk-python/commit/9f0d34580d6d54e709e78793872c33e4204b3fd8))

## [0.179.1](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.179.0...v0.179.1) (2026-10-27)


### Bug Fixes

* **build:** `scripts/check-package` no longer checks the installed package against the version the SDK was generated from, so it passes on release builds. It still fails when the installed package metadata and `gumnut.__version__` differ. The published package is unchanged. ([da373a4](https://github.com/gumnut-ai/photos-sdk-python/commit/da373a43c9061b4259323484d2b47eb19563669f))

## [0.179.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.178.0...v0.179.0) (2026-10-27)


### Documentation

* **search:** the `search.search()` and `search.search_assets()` descriptions now state what a search returns instead of how results are retrieved and ranked, and no longer describe a fixed top-200 candidate population. A search with a content criterion returns a limited number of the most relevant matches, not every match in the library; a structured-filter-only search returns every match, newest-first. A text `query` search can return fewer than `limit` results, or none. An empty first page means nothing within the given filters closely matches that wording: rephrase or broaden the `query`, or change the filters, rather than requesting another page. `SearchResponse.has_more` can be `False` after a short or empty page; stop paging when it is `False`. `SearchResultItem.distance` is a similarity distance for attribution only, not the result order, and is `None` when the asset matched without a visual match. ([4a891e5](https://github.com/gumnut-ai/photos-sdk-python/commit/4a891e520906bd4a66f49620424dcd96c7960bd4)), ([c815289](https://github.com/gumnut-ai/photos-sdk-python/commit/c8152892f72230000ebc65e7bd3780cf732f0e1e))
* **faces:** `faces.update()` documents that sending the face's current `person_id` confirms the assignment as manual without changing the person. ([3359d6a](https://github.com/gumnut-ai/photos-sdk-python/commit/3359d6a0f7743bc265cefc819570cd34ba5d421c))
* **users:** `UserResponse.face_detection_preference` now documents that faces are currently detected automatically when it is `True` or `None`, not only when it is `True`. ([fc590f3](https://github.com/gumnut-ai/photos-sdk-python/commit/fc590f39fddc080b7a1df23107c40bc0058e9a7a))

## [0.178.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.177.0...v0.178.0) (2026-10-20)


### ⚠ BREAKING CHANGES

* **tasks:** remove `image_quality` and `face_template_removal` from `TaskResponse.task_type` and the `task_type` parameter of `tasks.list()`. Both task types were retired and no longer ran, and the API has deleted their old task records, so no task returns either value. Filtering `tasks.list()` on either value now returns `422`. ([b89fa5b](https://github.com/gumnut-ai/photos-sdk-python/commit/b89fa5b1af0ed682335cf6db29be7191a05f5c96))

### Features

* **albums:** add a `name` parameter to `albums.list()`, which filters albums by case-insensitive substring match on their name. Surrounding whitespace is trimmed, a blank value applies no name filter, and characters such as `%` and `_` are matched literally. ([64fcb94](https://github.com/gumnut-ai/photos-sdk-python/commit/64fcb9473470828e4d10547aa65499f19bcfd73f))
* **tasks:** add `TaskResponse.outcome`, a stable outcome code whose meaning depends on `task_type`. For a successful `face_detection` task it is `ran` (detection ran, possibly finding no faces), `skipped_photo_location`, `skipped_location_unread`, `skipped_owner_off` or `skipped_owner_region`. It is `None` for other task types, for tasks that have not succeeded, and for skips with no explanation. More codes may be added for any task type; treat an unrecognized code as no explanation. ([23963fd](https://github.com/gumnut-ai/photos-sdk-python/commit/23963fde6fdab946b85f02507be17862ba3f0058))

### Deprecations

* **tasks:** `TaskResponse.celery_task_id` is deprecated; use `id`. `tasks.get()` documents `task_id` as the task's `id`, and still accepts the legacy identifier for compatibility. ([23963fd](https://github.com/gumnut-ai/photos-sdk-python/commit/23963fde6fdab946b85f02507be17862ba3f0058))

### Documentation

* **tasks:** the `face_template_removal` task type was described as historical only before this release removed it. ([8b09475](https://github.com/gumnut-ai/photos-sdk-python/commit/8b09475e8a092c37ed34395305f31cc4fe0193aa))

## [0.177.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.176.0...v0.177.0) (2026-10-16)


### Bug Fixes

* **feedback:** `feedback.submit()` now follows the client's retry settings instead of never retrying, so by default (`max_retries=2`) a submission that fails with a retryable error, such as a lost connection or a `5xx`, is retried up to twice. A server error or a lost response may mean the report was already delivered, so a retry can deliver the same report more than once. To keep the earlier single attempt, call `client.with_options(max_retries=0).feedback.submit(...)`. The 0.176.0 notes describe the earlier behavior. ([add1f67](https://github.com/gumnut-ai/photos-sdk-python/commit/add1f67d9396f8431d6aae9def452d6dcc4d778b))

### Documentation

* **feedback:** the `feedback.submit()` description no longer asks for one report per distinct problem or advises against retrying or resubmitting. It still says that a server error or a lost response may mean the report was already delivered. ([531b88c](https://github.com/gumnut-ai/photos-sdk-python/commit/531b88cd50aaa66c5dbac5ff1aa60559425c8930))
* **faces:** document that `ClusterAssignmentResponse.distance_to_person` is `None` and `ClusterAssignmentResponse.candidates` is empty when the library owner's settings do not allow automatic face detection. ([a53aa4b](https://github.com/gumnut-ai/photos-sdk-python/commit/a53aa4b69e584317f6e052dc92f9f6b1f05ea56a))

## [0.176.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.175.0...v0.176.0) (2026-10-15)


### Features

* **feedback:** add `feedback.submit()`, which reports friction met while using Gumnut: a blocked or failed task, a missing capability, confusing behavior or results, a workaround, or a suggestion, even when the task ultimately succeeds. `feedback_type` (`bug`, `missing_capability`, `confusing_behavior`, `suggestion` or `other`) and `message` (1 to 4,000 characters) are required; `task_completed` and `tool_names` are optional. It requires write access. The returned `FeedbackResult` has `status="submitted"`, which confirms intake only, not review or a fix. Leave credentials, photos, signed URLs, personal or library names, precise locations and other private content out of the report. The method does not retry automatically: a server error or a lost response may mean the report was already delivered, and resubmitting can create a duplicate. ([8dfb644](https://github.com/gumnut-ai/photos-sdk-python/commit/8dfb64497e8bf00527f59ac427c86772d74adfdf)), ([e6856b4](https://github.com/gumnut-ai/photos-sdk-python/commit/e6856b4dcf03ff2a19bddfc5ac08ab9e4cc299b3))

### Documentation

* **users:** `users.update()` now documents that changing `face_detection_preference`, `home_country` or `home_subdivision` keeps face data already stored. The API no longer removes the stored face recognition data of the user's libraries when the preference is turned off or a home region without face detection is declared; the preference applies to photos processed from then on. Declaring such a home region still sets the preference to `False`. The 0.175.0 notes describe the earlier behavior. ([677b830](https://github.com/gumnut-ai/photos-sdk-python/commit/677b830835e821b2ef24c7531d0a93551b6f8ad9))
* **tasks:** the `face_template_removal` task type on `TaskResponse.task_type` is now described as removing the stored face templates of every library an owner owns, without tying it to turning face detection off. ([677b830](https://github.com/gumnut-ai/photos-sdk-python/commit/677b830835e821b2ef24c7531d0a93551b6f8ad9))

## [0.175.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.174.0...v0.175.0) (2026-10-14)


### Features

* **users:** add `home_country`, `home_subdivision`, `face_detection_preference` and `face_detection_available` to `UserResponse`, returned by `users.me()` and `users.update()`. `home_country` is an ISO 3166-1 alpha-2 code (for example `US`) and `home_subdivision` an ISO 3166-2 state or province code without its country prefix (for example `CA` for US-CA); each is `None` until declared. `face_detection_preference` says whether automatic face detection is on for the libraries the user owns: `True` is on, `False` is off, and `None` means the user has not chosen yet. Faces are detected automatically only when it is `True`. `face_detection_available` is `False` when the declared home region is one where automatic face detection is not offered; the preference is then `False` and cannot be set to `True`. ([72a1d2e](https://github.com/gumnut-ai/photos-sdk-python/commit/72a1d2e53104fa609d393b00c66f2129f126c209))
* **users:** add `home_country`, `home_subdivision` and `face_detection_preference` to `users.update()`. Omit a field to leave it unchanged. `home_country` and `face_detection_preference` do not accept `None`; send `None` for `home_subdivision` to clear it. `home_subdivision` is required when the home country is `US`, and changing the country clears it unless the same request sets it. These three fields can be changed only from a signed-in app session: an API key or OAuth credential that sends any of them gets `403`, and nothing changes. Setting `face_detection_preference` to `True` returns `409`, which is not retryable, when automatic face detection is not available for the home region. Turning the preference off, or declaring a home region where face detection is not available, permanently removes the stored face recognition data of every library the user owns; detected face boxes and their people are kept. ([72a1d2e](https://github.com/gumnut-ai/photos-sdk-python/commit/72a1d2e53104fa609d393b00c66f2129f126c209))
* **tasks:** add the task type `face_template_removal` (remove the stored face templates of every library an owner owns after automatic face detection is turned off) to `TaskResponse.task_type` and the `task_type` parameter of `tasks.list()`. ([72a1d2e](https://github.com/gumnut-ai/photos-sdk-python/commit/72a1d2e53104fa609d393b00c66f2129f126c209))

## [0.174.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.173.0...v0.174.0) (2026-10-14)


### Features

* **people:** add `people.bulk_update_people()`, which applies up to 200 per-person changes in one atomic request. Each item in `updates` has a person `id` and a `change` with the same fields as `people.update()` (name, birth date, `is_hidden`, `is_favorite`, thumbnail face), so different people can get different changes. A duplicate ID returns `422`. An unknown or inaccessible ID returns `404`. Any failing item rejects the whole batch, and nothing is written. Items apply in request order, and each rename is checked against the names left by earlier items, so swapping two people's names or giving two people the same name returns `409`. ([d1e3bcd](https://github.com/gumnut-ai/photos-sdk-python/commit/d1e3bcd3d14a9579c2338e985631b01e48ebcd86)), ([2c0d6a1](https://github.com/gumnut-ai/photos-sdk-python/commit/2c0d6a1a4d19ef1dc3304e0f942014c2d0296e39))

### Bug Fixes

* **people:** `is_hidden` and `is_favorite` on `people.update()` are now typed as `bool`; they no longer accept `None`. An explicit null previously caused a server error; the API now rejects it with a `422`. Omit a field to leave it unchanged. ([d1e3bcd](https://github.com/gumnut-ai/photos-sdk-python/commit/d1e3bcd3d14a9579c2338e985631b01e48ebcd86))

### Documentation

* **libraries:** on `libraries.invitations.create()` and `libraries.invitations.join()`, document `503` as an authentication-provider outage (retry sign-in later), not as invitations being turned off. ([d51587e](https://github.com/gumnut-ai/photos-sdk-python/commit/d51587e78601d8fa22b2b0c741314db78041ca72))

## [0.173.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.172.0...v0.173.0) (2026-10-13)


### ⚠ BREAKING CHANGES

* **assets:** remove `AssetResponse.metrics` and the `metrics` value of the `include` parameter on `assets.retrieve()`, `assets.list()` and both search methods. Both were deprecated in the previous release. The API now rejects `include=["metrics"]` with a `422`. Read `AssetResponse.quality_score` instead: it is returned by default, with no `include` value needed. ([63011de](https://github.com/gumnut-ai/photos-sdk-python/commit/63011de182a649edaf3d2bca0e66f3df88feb026))

## [0.172.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.171.0...v0.172.0) (2026-10-13)


### Features

* **people:** add `include_hidden` to `people.list()`. Listings now leave out people marked hidden (`is_hidden`) by default; pass `include_hidden=True` to include them. When you pass `ids`, `include_hidden` defaults to `True` (as `name_filter` defaults to `"all"`), so lookups by ID still return hidden people. `people.retrieve()` and people embedded in asset responses are unchanged. ([6af5fdc](https://github.com/gumnut-ai/photos-sdk-python/commit/6af5fdc2202a2255a8785b41e59d05f224a37809))

### Documentation

* **faces:** document that `ClusterAssignmentResponse.candidates` leaves out hidden people. ([6af5fdc](https://github.com/gumnut-ai/photos-sdk-python/commit/6af5fdc2202a2255a8785b41e59d05f224a37809))

## [0.171.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.170.0...v0.171.0) (2026-10-13)


### Features

* **assets:** add `AssetResponse.quality_score`, a photographic quality score from 0 (worst) to 1 (best), judged from the image alone: focus, exposure, noise, composition and capture flaws. It is returned by default from `assets.retrieve()`, `assets.list()` and both search methods, with no `include` value needed. The scale is fixed, so scores are comparable across photos and libraries. Scores take a few distinct values, so photos of similar quality tie. It does not reflect who is pictured, and it is `None` when the asset has no score. `AssetResponse.metrics` and `include=["metrics"]` are deprecated and will be removed; use `quality_score` instead. ([5c24287](https://github.com/gumnut-ai/photos-sdk-python/commit/5c2428767dc4e4aa35288cb6b43a6a3b2cf3c99c))
* **tasks:** add the task types `quality_scoring` (rate an image's photographic quality) and `person_metrics_refresh` (recompute one person's face-matching summary after their faces change) to `TaskResponse.task_type` and the `task_type` parameter of `tasks.list()`. ([928fe60](https://github.com/gumnut-ai/photos-sdk-python/commit/928fe609c31246f5c12cb208092c5f4678ab4dff)), ([6931778](https://github.com/gumnut-ai/photos-sdk-python/commit/6931778883021f342653d47a0e49133ba9d33ba7))

### Documentation

* **albums, libraries, people:** document on `create()` and `update()` that creating reuses a matching record without changing it and never deletes existing records, and that an update overwrites the supplied fields with no automatic undo while leaving omitted fields unchanged. ([72ac683](https://github.com/gumnut-ai/photos-sdk-python/commit/72ac6838d3f9017d2a3fa88643ff33b135b47fcc))

## [0.170.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.169.0...v0.170.0) (2026-10-08)


### Features

* **assets:** add synchronous and asynchronous `assets.move()`, which moves assets from one library to another, keeping their IDs and stored files. Pass `asset_ids`, `source_library_id` and `destination_library_id`. The caller must own the source library and own or collaborate on the destination; a scoped credential must cover both libraries and allow both `write` and `delete_permanently`. Moved assets leave the source library's albums, people and stacks. `AssetMoveResponse.data` holds one result per distinct asset ID, in request order: an `outcome` of `moved`, `already_in_destination` (a success, so repeating a request is safe) or `failed`, with a `failure` of `unavailable`, `changed_source`, `duplicate`, `quota` or `busy`. A `409` means a concurrent change interrupted the request and nothing moved, so retry it unchanged; a `503` means moving assets is turned off, so retry later. ([370fbb0](https://github.com/gumnut-ai/photos-sdk-python/commit/370fbb00a674c4f40f5e095d6341461a6dae3263))

### Documentation

* **events:** document `asset_moved_out` and `asset_moved_in`, recorded in the library an asset left and the library it joined; neither has a `payload` or names the other library. An asset keeps its ID when it moves and its faces move with it, and `assets.retrieve()` is not scoped to a library, so never decide library membership with it. For every event whose `entity_id` is an asset ID, re-read with `assets.list()`, passing the feed's `library_id`, the `ids` and `state="all"`, and read faces with the feed's `library_id` too. Upsert what the read returns, and remove what it omits from your copy of that library only. `asset_moved_out` is not a deletion: the asset may have moved back by the time you read the event. ([d900b5a](https://github.com/gumnut-ai/photos-sdk-python/commit/d900b5a91c1428e23ae7a61ea740558dac878f37))

## [0.169.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.168.0...v0.169.0) (2026-10-06)


### Features

* **stacks:** add an `include` parameter to synchronous and asynchronous `stacks.list_stacks()` and an `asset_ids` field to its rows. With `include=["asset_ids"]`, each stack carries the IDs of its live members, earliest capture time first, so a client can pick a representative frame without one member read per stack. The field is `None` unless requested; an unknown `include` value returns `422`. ([6c16f3c](https://github.com/gumnut-ai/photos-sdk-python/commit/6c16f3cfcb5db99e2e767ba3e4a542573f2e5278))

### Documentation

* **events:** document `asset_trashed`, `asset_restored`, `library_trashed` and `library_restored`. Trashing or restoring an asset changes its faces, album memberships and its people's and stack's counts without separate events, so re-read them on either event. Permanently deleting an asset records an `album_asset_removed` per membership; `album_deleted` does not, so drop the album's memberships with it. ([43fe964](https://github.com/gumnut-ai/photos-sdk-python/commit/43fe964bf971b21e05befc60705ba47e890cc054))

## [0.168.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.167.0...v0.168.0) (2026-10-02)


### Features

* **events:** add `EventsResponse.next_cursor`; store it after applying a page and pass it as `after_cursor` to continue. The feed is now commit-safe: reading forward from a stored cursor returns every committed event after it, each once, in feed order rather than commit order. `created_at_lt` is deprecated and ignored, and `created_at` is for display only, not a sync checkpoint. ([3801d36](https://github.com/gumnut-ai/photos-sdk-python/commit/3801d36fcf9856601d8a1e070f806e01435472cf))
* **events:** add `EventsResponse.as_of` and an `as_of` parameter to synchronous and asynchronous `events.get()`, so several reads in one sync, such as one per entity type, stop at the same point. Use it for one sync only; never store it. ([45b8b2e](https://github.com/gumnut-ai/photos-sdk-python/commit/45b8b2eabc0bfae18f3f492e1ae7c26d584a47df))

### Documentation

* **albums, people, libraries:** document that `create()` reuses an existing record whose name matches, ignoring case and surrounding whitespace (`200` instead of `201`), returns `409` when another supplied field differs, and that renaming onto another record's name returns `409`; trashed library names stay reserved until purged. ([5ac2c4e](https://github.com/gumnut-ai/photos-sdk-python/commit/5ac2c4ee652285caf066e21548e6186e71964076))
* **albums, people:** document that a supplied `name` must not be blank and is trimmed of surrounding whitespace. ([d21191b](https://github.com/gumnut-ai/photos-sdk-python/commit/d21191b467008d0d5f151481cc40787c80f4e8d2))
* **events:** document that `person_updated` fires only for a person's own fields, and that `face_updated` and `face_deleted` payloads carry `previous_person_id`; refetch both persons and handle a `404` for one deleted in the same change. ([1030c68](https://github.com/gumnut-ai/photos-sdk-python/commit/1030c68b727bb2cd40dbccf357076ca40e0b78f4), [cb8ae52](https://github.com/gumnut-ai/photos-sdk-python/commit/cb8ae5229fff9a5d0e92c550d53e56137129710e))

## [0.167.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.166.0...v0.167.0) (2026-09-24)


### Documentation

* **libraries:** document that synchronous and asynchronous `libraries.create()` and `libraries.update()` reject a blank or whitespace-only `name` — the API now returns `422` — and trim surrounding whitespace from it. `update()` still leaves the name unchanged when `name` is omitted or `None`. ([2b83388](https://github.com/gumnut-ai/photos-sdk-python/commit/2b83388fec20e52ca402eb15ccdca3ffcc877160))

## [0.166.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.165.0...v0.166.0) (2026-09-22)


### Features

* **users:** add `immich_library_id` to `UserResponse` (returned by `users.me()`) and to synchronous and asynchronous `users.update()`: the library Immich clients connect to, or `null` to use the default. Omit it to leave the preference unchanged or send `null` to clear it; an id the caller cannot choose returns `404`. ([9c4e6b8](https://github.com/gumnut-ai/photos-sdk-python/commit/9c4e6b840475330730e046ef19e19d0680ab48d0))

## [0.165.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.164.0...v0.165.0) (2026-09-22)


### Features

* **libraries:** add generated synchronous and asynchronous member and invitation methods, including invitation preview and join, member role changes, and cursor-paginated lists. Sharing management, preview, join, and leave require a first-party Gumnut session; an API key does not authorize these methods. ([4864287](https://github.com/gumnut-ai/photos-sdk-python/commit/48642872e5e77447c1e22885155dc3844c2376b7))
* **libraries:** add `owner` and the caller's `role` to `LibraryResponse`; document that `all_libraries` credentials include active joined libraries while `selected_libraries` stays fixed. ([f46de35](https://github.com/gumnut-ai/photos-sdk-python/commit/f46de350ea6eb07da9853de9af96a32e8e1514f0), [4864287](https://github.com/gumnut-ai/photos-sdk-python/commit/48642872e5e77447c1e22885155dc3844c2376b7))
* **search:** add an `image`/`video` `media_type` filter and `SearchResponse.has_more` for page navigation. ([d4aecad](https://github.com/gumnut-ai/photos-sdk-python/commit/d4aecad3ceb5b99a95c7095b0ae599adb2534a31), [bdb6841](https://github.com/gumnut-ai/photos-sdk-python/commit/bdb684197fe6bf372ee4b4a7c0eab646f3d49b3d))
* **users:** add synchronous and asynchronous `users.update` for the authenticated user's `demo_mode_enabled` and `favorite_display_mode` preferences, and include `demo_mode_enabled` in `UserResponse`. ([628ab5d](https://github.com/gumnut-ai/photos-sdk-python/commit/628ab5d41cb6e48bef6d8156c7651e659ade4e6b), [d8090e5](https://github.com/gumnut-ai/photos-sdk-python/commit/d8090e54a4c70ef1906c17269463519f1c285f0f))

### Documentation

* **api:** clarify owner storage-cap accounting for uploads, OAuth first-time provisioning errors, and the `409` when trashing a user's last live library. ([f19708a](https://github.com/gumnut-ai/photos-sdk-python/commit/f19708a4aa8012e99ca9ee143f22c975d5149186), [151fc86](https://github.com/gumnut-ai/photos-sdk-python/commit/151fc86faaf04f4e048f6ed2cd1be76f6b3e4709), [63cf2ad](https://github.com/gumnut-ai/photos-sdk-python/commit/63cf2ad7a91586420948bb64a1885d85c877c2e4), [acdc39f](https://github.com/gumnut-ai/photos-sdk-python/commit/acdc39f680d2d25019809613b742bf862c7a3595))

## [0.164.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.163.0...v0.164.0) (2026-09-08)


### Features

* **api:** api update ([45fa55d](https://github.com/gumnut-ai/photos-sdk-python/commit/45fa55da04ed435e9d3d9caca8ec7d9fcebfc4c0))

## [0.163.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.162.0...v0.163.0) (2026-08-28)


### Features

* **assets:** add `bbox` and `center`/`radius` location filters to time-bucket counts ([9ee0c0f](https://github.com/gumnut-ai/photos-sdk-python/commit/9ee0c0f0087e9c87c1c8617ba7f01e29263f891e))

## [0.162.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.161.0...v0.162.0) (2026-08-28)


### Features

* **assets:** add `order` and `starting_after_bucket` to time-bucket counts ([14f17c2](https://github.com/gumnut-ai/photos-sdk-python/commit/14f17c25bbd05781db0149d228b82e39888c8db4))
* **assets:** add exact `ratings` filters to listing, geo clusters, counts, and search ([be383d7](https://github.com/gumnut-ai/photos-sdk-python/commit/be383d73b941efcadf16d38f360587748bd48c87))

## [0.161.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.160.0...v0.161.0) (2026-08-26)


### Features

* **assets:** add day, week, month, and year count buckets with timezone-naive bounds ([4bf4563](https://github.com/gumnut-ai/photos-sdk-python/commit/4bf456324efb42b70c0aa01ac36d69b62a9af382))

## [0.160.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.159.0...v0.160.0) (2026-08-25)


### Features

* **api:** add media-type filtering to asset listing, counts, and geo clusters ([1fd7001](https://github.com/gumnut-ai/photos-sdk-python/commit/1fd70010ba08a6622df23595756e814d38c96a9f))
* **api:** add favorite/rating writes and rating metadata responses ([edbdf7c](https://github.com/gumnut-ai/photos-sdk-python/commit/edbdf7cf85f27826118e2a41de7ef49124ab88b1))

## [0.159.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.158.0...v0.159.0) (2026-08-21)


### Features

* **api:** expose asset version append and replace ([2368eb6](https://github.com/gumnut-ai/photos-sdk-python/commit/2368eb6a6fb00025729aa4a8d55a5f14ff90f862))

## [0.158.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.157.0...v0.158.0) (2026-08-20)


### Features

* **api:** api update ([21ddcc6](https://github.com/gumnut-ai/photos-sdk-python/commit/21ddcc6828ba8668f8f13387a6bb41be8095f548))


### Documentation

* **events:** describe the events resource ([b03af17](https://github.com/gumnut-ai/photos-sdk-python/commit/b03af17ca778941eb522ba5369ac94fc16f4af7e))

## [0.157.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.156.0...v0.157.0) (2026-08-20)


### Features

* add promote, sync and release-please workflows ([e29955d](https://github.com/gumnut-ai/photos-sdk-python/commit/e29955d7e81bc4c359c54aa74de7640d81616a68))
* configure release-please ([419fda4](https://github.com/gumnut-ai/photos-sdk-python/commit/419fda45b82be2c42cb5f0aede502d3b718142f8))
* initial stlc build ([48192c7](https://github.com/gumnut-ai/photos-sdk-python/commit/48192c7fca378e967970bc91c9970cb908500893))


### Styles

* quote workflow step names the way prettier wants ([82f6a59](https://github.com/gumnut-ai/photos-sdk-python/commit/82f6a59de35c98441b90d42ca52bbed0348dbe0e))

## 0.156.0 (2026-08-20)

Full Changelog: [v0.155.0...v0.156.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.155.0...v0.156.0)

### Features

* **api:** api update ([0580425](https://github.com/gumnut-ai/photos-sdk-python/commit/0580425ea7375990af275d78c83859a3b762e6ae))

## 0.155.0 (2026-08-19)

Full Changelog: [v0.154.0...v0.155.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.154.0...v0.155.0)

### Features

* **api:** api update ([cfc2bd5](https://github.com/gumnut-ai/photos-sdk-python/commit/cfc2bd5630f1d34f86e5899df16e70f2d13c153f))

## 0.154.0 (2026-08-18)

Full Changelog: [v0.153.0...v0.154.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.153.0...v0.154.0)

### Features

* **api:** api update ([c5e3aba](https://github.com/gumnut-ai/photos-sdk-python/commit/c5e3aba3f251991e50521df534d752049fb05f39))

## 0.153.0 (2026-08-17)

Full Changelog: [v0.152.0...v0.153.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.152.0...v0.153.0)

### Features

* **api:** api update ([a7cab6f](https://github.com/gumnut-ai/photos-sdk-python/commit/a7cab6fef25931b1b5299ce829737a22563df53c))

## 0.152.0 (2026-08-14)

Full Changelog: [v0.151.0...v0.152.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.151.0...v0.152.0)

### Features

* **api:** api update ([47299bd](https://github.com/gumnut-ai/photos-sdk-python/commit/47299bd0394dd50d6a0ab707d58ee27849b36309))

## 0.151.0 (2026-08-11)

Full Changelog: [v0.150.0...v0.151.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.150.0...v0.151.0)

### Features

* **api:** add task response model ([b4785a1](https://github.com/gumnut-ai/photos-sdk-python/commit/b4785a1237a37053f74c196efe8fb674bf7ca7c4))
* **api:** task endpoints ([6155367](https://github.com/gumnut-ai/photos-sdk-python/commit/6155367f5aacbc9c89a8bf12ef2f03834bba15a7))

## 0.150.0 (2026-08-10)

Full Changelog: [v0.149.0...v0.150.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.149.0...v0.150.0)

### Features

* **api:** api update ([0e4512c](https://github.com/gumnut-ai/photos-sdk-python/commit/0e4512cdbd997a3818a2b6c740f76fab305a7775))

## 0.149.0 (2026-08-10)

Full Changelog: [v0.148.0...v0.149.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.148.0...v0.149.0)

### Features

* **api:** asset version endpoints ([a991fa3](https://github.com/gumnut-ai/photos-sdk-python/commit/a991fa31cfd41ac22d89b205633765abe5fe40d0))

## 0.148.0 (2026-08-07)

Full Changelog: [v0.147.0...v0.148.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.147.0...v0.148.0)

### Features

* **api:** api update ([92f7adb](https://github.com/gumnut-ai/photos-sdk-python/commit/92f7adbe673dd961d4dc2d14c5b4b5889ecfe3aa))
* **api:** api update ([9dca3d5](https://github.com/gumnut-ai/photos-sdk-python/commit/9dca3d5c2db4d9f98066104f8ccb0ed4227ef15f))

## 0.147.0 (2026-08-05)

Full Changelog: [v0.146.0...v0.147.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.146.0...v0.147.0)

### Features

* **api:** api update ([f1f4e87](https://github.com/gumnut-ai/photos-sdk-python/commit/f1f4e87e64cb7d6cd434ea1f1a749a3994219e58))

## 0.146.0 (2026-08-05)

Full Changelog: [v0.145.0...v0.146.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.145.0...v0.146.0)

### Features

* **api:** api update ([b79b838](https://github.com/gumnut-ai/photos-sdk-python/commit/b79b838b87c5f11dfb90f7aedb9355aa131d0265))

## 0.145.0 (2026-08-05)

Full Changelog: [v0.144.0...v0.145.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.144.0...v0.145.0)

### Features

* **api:** api update ([4ccdd89](https://github.com/gumnut-ai/photos-sdk-python/commit/4ccdd89817e7bbb709ab1cba1515d33d1792f579))

## 0.144.0 (2026-08-04)

Full Changelog: [v0.143.0...v0.144.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.143.0...v0.144.0)

### Features

* **api:** api update ([f8408ed](https://github.com/gumnut-ai/photos-sdk-python/commit/f8408ed1c3c0a0ba6b63a7ceba9d364cd2ac56fb))

## 0.143.0 (2026-07-31)

Full Changelog: [v0.142.0...v0.143.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.142.0...v0.143.0)

### Features

* **api:** api update ([28cc23f](https://github.com/gumnut-ai/photos-sdk-python/commit/28cc23fa75ff590d8039269795f0dabc08acafb7))

## 0.142.0 (2026-07-29)

Full Changelog: [v0.141.0...v0.142.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.141.0...v0.142.0)

### Features

* **api:** api update ([8270528](https://github.com/gumnut-ai/photos-sdk-python/commit/82705288cfd8d700f495998d4bcf1bb794143a86))

## 0.141.0 (2026-07-29)

Full Changelog: [v0.140.0...v0.141.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.140.0...v0.141.0)

### Features

* **api:** api update ([ff248f0](https://github.com/gumnut-ai/photos-sdk-python/commit/ff248f06282a6edc74507ee210a43fcc0b1862a0))

## 0.140.0 (2026-07-27)

Full Changelog: [v0.139.0...v0.140.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.139.0...v0.140.0)

### Features

* **api:** manual updates ([9d12933](https://github.com/gumnut-ai/photos-sdk-python/commit/9d129334d113f7584fc09610c8f3b4768d2d358a))

## 0.139.0 (2026-07-27)

Full Changelog: [v0.138.0...v0.139.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.138.0...v0.139.0)

### Features

* **api:** api update ([57cc38a](https://github.com/gumnut-ai/photos-sdk-python/commit/57cc38a8f04f7db74cc0fd4f779ab0e3b0a769e7))

## 0.138.0 (2026-07-26)

Full Changelog: [v0.137.0...v0.138.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.137.0...v0.138.0)

### Features

* **api:** api update ([a86963e](https://github.com/gumnut-ai/photos-sdk-python/commit/a86963ee0bb9631f6a628353f7c27b3b9949fde0))

## 0.137.0 (2026-07-26)

Full Changelog: [v0.136.0...v0.137.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.136.0...v0.137.0)

### Features

* **api:** api update ([462390f](https://github.com/gumnut-ai/photos-sdk-python/commit/462390f94f6fde1710bfe23471fac15e7670f4c7))

## 0.136.0 (2026-07-26)

Full Changelog: [v0.135.0...v0.136.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.135.0...v0.136.0)

### Features

* **api:** more stacks endpoints ([6f52249](https://github.com/gumnut-ai/photos-sdk-python/commit/6f522497cbb2a66ba0302a726fa1ed0a0ce12c60))

## 0.135.0 (2026-07-25)

Full Changelog: [v0.134.0...v0.135.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.134.0...v0.135.0)

### Features

* **api:** api update ([01bdee7](https://github.com/gumnut-ai/photos-sdk-python/commit/01bdee734d0d26a85901bc8f5eb24caa9c915337))

## 0.134.0 (2026-07-25)

Full Changelog: [v0.133.0...v0.134.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.133.0...v0.134.0)

### Features

* **api:** api update ([710c2b0](https://github.com/gumnut-ai/photos-sdk-python/commit/710c2b00ed93828bda69a97f33547ffa6333c817))

## 0.133.0 (2026-07-24)

Full Changelog: [v0.132.0...v0.133.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.132.0...v0.133.0)

### Features

* **api:** api update ([711478f](https://github.com/gumnut-ai/photos-sdk-python/commit/711478f29ee3c03632710f454738b348591f2d58))

## 0.132.0 (2026-07-23)

Full Changelog: [v0.131.0...v0.132.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.131.0...v0.132.0)

### Features

* **api:** api update ([30a5201](https://github.com/gumnut-ai/photos-sdk-python/commit/30a5201c500b046241ebcbe2863cfd175b2ceb57))

## 0.131.0 (2026-07-22)

Full Changelog: [v0.130.0...v0.131.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.130.0...v0.131.0)

### Features

* **api:** api update ([1a0b3fa](https://github.com/gumnut-ai/photos-sdk-python/commit/1a0b3fa42e1962752e00581a51591b6ee3240179))

## 0.130.0 (2026-07-22)

Full Changelog: [v0.129.0...v0.130.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.129.0...v0.130.0)

### Features

* **api:** api update ([006d8f3](https://github.com/gumnut-ai/photos-sdk-python/commit/006d8f338f0966f1f880771d1ef3beb31378414c))

## 0.129.0 (2026-07-22)

Full Changelog: [v0.128.0...v0.129.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.128.0...v0.129.0)

### Features

* **api:** api update ([e3d05da](https://github.com/gumnut-ai/photos-sdk-python/commit/e3d05daeafad60f5fe9b8493fb2bca20d7154643))

## 0.128.0 (2026-07-21)

Full Changelog: [v0.127.0...v0.128.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.127.0...v0.128.0)

### Features

* **api:** api update ([bd8979c](https://github.com/gumnut-ai/photos-sdk-python/commit/bd8979c33a9070336e3c2871fb189bd29e8ede2b))

## 0.127.0 (2026-07-20)

Full Changelog: [v0.126.0...v0.127.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.126.0...v0.127.0)

### Features

* **api:** add endpoints for asset stacks. ([4bd8f0d](https://github.com/gumnut-ai/photos-sdk-python/commit/4bd8f0d652006efa8c18a2990c45846bc925da3c))

## 0.126.0 (2026-07-20)

Full Changelog: [v0.125.0...v0.126.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.125.0...v0.126.0)

### Features

* **api:** api update ([7e5ab09](https://github.com/gumnut-ai/photos-sdk-python/commit/7e5ab09ac35bb12e0e803cdc2b8b68a4fa70c2e3))

## 0.125.0 (2026-07-20)

Full Changelog: [v0.124.0...v0.125.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.124.0...v0.125.0)

### Features

* **api:** api update ([4179c3a](https://github.com/gumnut-ai/photos-sdk-python/commit/4179c3aed406644a9517a445432de19008891453))

## 0.124.0 (2026-07-18)

Full Changelog: [v0.123.0...v0.124.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.123.0...v0.124.0)

### Features

* **stlc:** configurable CI runner and private-production-repo support in workflow templates ([a071cd8](https://github.com/gumnut-ai/photos-sdk-python/commit/a071cd8a0e19c202db688be84d6fa3a9041a714e))

## 0.123.0 (2026-07-14)

Full Changelog: [v0.122.1...v0.123.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.122.1...v0.123.0)

### Features

* **api:** api update ([f82d776](https://github.com/gumnut-ai/photos-sdk-python/commit/f82d7765a5473222a77fab01d95917b7811de7e1))

## 0.122.1 (2026-07-14)

Full Changelog: [v0.122.0...v0.122.1](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.122.0...v0.122.1)

### Bug Fixes

* **internal:** resolve build failures ([56b685c](https://github.com/gumnut-ai/photos-sdk-python/commit/56b685c1162f593245b143ba30f4b2af641ca491))

## 0.122.0 (2026-07-03)

Full Changelog: [v0.121.0...v0.122.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.121.0...v0.122.0)

### Features

* **api:** cluster by geo ([669ccf5](https://github.com/gumnut-ai/photos-sdk-python/commit/669ccf5b313449239377e31aec4a9a0ce34f7c5f))

## 0.121.0 (2026-07-02)

Full Changelog: [v0.120.0...v0.121.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.120.0...v0.121.0)

### Features

* **api:** api update ([e083036](https://github.com/gumnut-ai/photos-sdk-python/commit/e083036dd7442b1dcff3c2524d5948b088c43f87))

## 0.120.0 (2026-07-02)

Full Changelog: [v0.119.1...v0.120.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.119.1...v0.120.0)

### Features

* **api:** api update ([5179835](https://github.com/gumnut-ai/photos-sdk-python/commit/5179835f072802f94a25ac21d4de77fa25a196df))

## 0.119.1 (2026-06-30)

Full Changelog: [v0.119.0...v0.119.1](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.119.0...v0.119.1)

### Bug Fixes

* **types:** avoid type-checker errors on params with additional properties ([4f96752](https://github.com/gumnut-ai/photos-sdk-python/commit/4f9675200c4eb3d1b51052665012111b6369cf2b))

## 0.119.0 (2026-06-26)

Full Changelog: [v0.118.0...v0.119.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.118.0...v0.119.0)

### Features

* **api:** api update ([63e2a92](https://github.com/gumnut-ai/photos-sdk-python/commit/63e2a9279df4d8954fc8c051cdf1710d696546a8))

## 0.118.0 (2026-06-25)

Full Changelog: [v0.117.0...v0.118.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.117.0...v0.118.0)

### Features

* **api:** api update ([63b489f](https://github.com/gumnut-ai/photos-sdk-python/commit/63b489feb790dce196903e0605b1969b997b1970))

## 0.117.0 (2026-06-19)

Full Changelog: [v0.116.0...v0.117.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.116.0...v0.117.0)

### Features

* **api:** api update ([308f3b7](https://github.com/gumnut-ai/photos-sdk-python/commit/308f3b79a6f222209971486cdb92e0b726378396))

## 0.116.0 (2026-06-16)

Full Changelog: [v0.115.0...v0.116.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.115.0...v0.116.0)

### Features

* **api:** manual updates ([7ddd3ac](https://github.com/gumnut-ai/photos-sdk-python/commit/7ddd3acd87d42fadf953e3e4590e6c7ecffb274d))

## 0.115.0 (2026-06-15)

Full Changelog: [v0.114.0...v0.115.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.114.0...v0.115.0)

### Features

* **api:** api update ([7d2d369](https://github.com/gumnut-ai/photos-sdk-python/commit/7d2d369269b701bb83ac956fa1e5d87178cf9715))

## 0.114.0 (2026-06-15)

Full Changelog: [v0.113.0...v0.114.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.113.0...v0.114.0)

### Features

* **api:** api update ([b7972da](https://github.com/gumnut-ai/photos-sdk-python/commit/b7972da14f8b0d2fa369237ec2b24a6cbf3cfaff))

## 0.113.0 (2026-06-12)

Full Changelog: [v0.112.0...v0.113.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.112.0...v0.113.0)

### Features

* **api:** api update ([1754841](https://github.com/gumnut-ai/photos-sdk-python/commit/1754841f3022fc88282b617ac42ccffb409a2909))

## 0.112.0 (2026-06-11)

Full Changelog: [v0.111.0...v0.112.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.111.0...v0.112.0)

### Features

* **api:** api update ([6bc46a7](https://github.com/gumnut-ai/photos-sdk-python/commit/6bc46a784beefb6531abe378742333a466962fe7))

## 0.111.0 (2026-06-11)

Full Changelog: [v0.110.0...v0.111.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.110.0...v0.111.0)

### Features

* **api:** api update ([36542e8](https://github.com/gumnut-ai/photos-sdk-python/commit/36542e8933538ad657b6f8f9e7f96de5ac09f802))

## 0.110.0 (2026-06-10)

Full Changelog: [v0.109.0...v0.110.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.109.0...v0.110.0)

### Features

* **api:** api update ([bf217e6](https://github.com/gumnut-ai/photos-sdk-python/commit/bf217e6e04f144adfd8a1c38250ca91d60e9efa8))

## 0.109.0 (2026-06-10)

Full Changelog: [v0.108.0...v0.109.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.108.0...v0.109.0)

### Features

* **api:** api update ([e81bf8d](https://github.com/gumnut-ai/photos-sdk-python/commit/e81bf8d5df4fde495341a1479755726a9b9835a6))
* **api:** api update ([1ace1ea](https://github.com/gumnut-ai/photos-sdk-python/commit/1ace1eaf8bef8b938f8fe279fd3dade9de565fda))

## 0.108.0 (2026-06-04)

Full Changelog: [v0.107.0...v0.108.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.107.0...v0.108.0)

### Features

* **api:** api update ([b11d25f](https://github.com/gumnut-ai/photos-sdk-python/commit/b11d25f328d2c2d3164fb24018779601e71e747f))

## 0.107.0 (2026-06-03)

Full Changelog: [v0.106.0...v0.107.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.106.0...v0.107.0)

### Features

* **api:** api update ([85f30b4](https://github.com/gumnut-ai/photos-sdk-python/commit/85f30b454eebf50ae636c8193d9aa1038904fe3b))

## 0.106.0 (2026-06-03)

Full Changelog: [v0.105.0...v0.106.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.105.0...v0.106.0)

### Features

* **api:** api update ([14cf72f](https://github.com/gumnut-ai/photos-sdk-python/commit/14cf72f5949f98415c1608085be9f35dfdd56914))

## 0.105.0 (2026-06-02)

Full Changelog: [v0.104.0...v0.105.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.104.0...v0.105.0)

### Features

* **api:** api update ([1f17d70](https://github.com/gumnut-ai/photos-sdk-python/commit/1f17d706debb6592e85552c1918ceb1ee69765ef))

## 0.104.0 (2026-06-01)

Full Changelog: [v0.103.0...v0.104.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.103.0...v0.104.0)

### Features

* **api:** Add file_data_response ([6b8675a](https://github.com/gumnut-ai/photos-sdk-python/commit/6b8675a98d6d024c9ef74a8d2fcdefa8a9f69985))

## 0.103.0 (2026-06-01)

Full Changelog: [v0.102.0...v0.103.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.102.0...v0.103.0)

### Features

* **api:** api update ([e959bd2](https://github.com/gumnut-ai/photos-sdk-python/commit/e959bd2bf1ccc0dace7e6be60bb400dd911dc63a))

## 0.102.0 (2026-05-30)

Full Changelog: [v0.101.0...v0.102.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.101.0...v0.102.0)

### Features

* **api:** api update ([301e151](https://github.com/gumnut-ai/photos-sdk-python/commit/301e151dc935ef9b83c1091dae9c69c765d052d1))

## 0.101.0 (2026-05-27)

Full Changelog: [v0.100.0...v0.101.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.100.0...v0.101.0)

### Features

* **api:** api update ([c66b62e](https://github.com/gumnut-ai/photos-sdk-python/commit/c66b62ec11137a97f6df821a2877e2e66e9bb21a))

## 0.100.0 (2026-05-21)

Full Changelog: [v0.99.0...v0.100.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.99.0...v0.100.0)

### Features

* **api:** api update ([e414656](https://github.com/gumnut-ai/photos-sdk-python/commit/e4146561502d33f95381d5bb8f32789ec58f8246))

## 0.99.0 (2026-05-21)

Full Changelog: [v0.98.0...v0.99.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.98.0...v0.99.0)

### Features

* **api:** manual updates ([fc4c92b](https://github.com/gumnut-ai/photos-sdk-python/commit/fc4c92bcd9f7008a7598d1de909e36278b59185c))

## 0.98.0 (2026-05-21)

Full Changelog: [v0.97.0...v0.98.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.97.0...v0.98.0)

### Features

* **api:** api update ([bf0ffa9](https://github.com/gumnut-ai/photos-sdk-python/commit/bf0ffa90617867b828180acb0e6a2a5e4639092e))

## 0.97.0 (2026-05-20)

Full Changelog: [v0.96.0...v0.97.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.96.0...v0.97.0)

### Features

* **api:** api update ([92c461d](https://github.com/gumnut-ai/photos-sdk-python/commit/92c461df457b18908229d1465ee4ec64fac1cc84))

## 0.96.0 (2026-05-20)

Full Changelog: [v0.95.0...v0.96.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.95.0...v0.96.0)

### Features

* **api:** api update ([3a9b313](https://github.com/gumnut-ai/photos-sdk-python/commit/3a9b313fa90abfdaa7240c7cf3639ffbaedd765a))

## 0.95.0 (2026-05-18)

Full Changelog: [v0.94.0...v0.95.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.94.0...v0.95.0)

### Features

* **api:** api update ([01696f5](https://github.com/gumnut-ai/photos-sdk-python/commit/01696f50abbe7aed6bf06c3d26f16857b688e9dc))

## 0.94.0 (2026-05-18)

Full Changelog: [v0.93.0...v0.94.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.93.0...v0.94.0)

### Features

* **api:** library trash/restore endpoints ([68b0a7a](https://github.com/gumnut-ai/photos-sdk-python/commit/68b0a7a54318a988f40b079646fc259bb3e37cd8))

## 0.93.0 (2026-05-18)

Full Changelog: [v0.92.0...v0.93.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.92.0...v0.93.0)

### Features

* **api:** api update ([979ebaa](https://github.com/gumnut-ai/photos-sdk-python/commit/979ebaa044e5afdb5144857c89abaf3799af3e50))

## 0.92.0 (2026-05-18)

Full Changelog: [v0.91.0...v0.92.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.91.0...v0.92.0)

### Features

* **api:** manual updates ([1fab784](https://github.com/gumnut-ai/photos-sdk-python/commit/1fab784e7a1c2cac82527cec70c33585392c3159))

## 0.91.0 (2026-05-13)

Full Changelog: [v0.90.0...v0.91.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.90.0...v0.91.0)

### Features

* **api:** api update ([51f040f](https://github.com/gumnut-ai/photos-sdk-python/commit/51f040fe478f38452aa9da9475ff9d440ce69c4c))

## 0.90.0 (2026-05-12)

Full Changelog: [v0.89.0...v0.90.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.89.0...v0.90.0)

### Features

* **api:** api update ([576471f](https://github.com/gumnut-ai/photos-sdk-python/commit/576471f657ffbc0ae0bb8423ca5817ad910dc600))

## 0.89.0 (2026-05-12)

Full Changelog: [v0.88.0...v0.89.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.88.0...v0.89.0)

### Features

* **api:** api update ([2a85034](https://github.com/gumnut-ai/photos-sdk-python/commit/2a850340c55b2fda18a814b732fcb3e78bd245a9))

## 0.88.0 (2026-05-12)

Full Changelog: [v0.87.1...v0.88.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.87.1...v0.88.0)

### Features

* **internal/types:** support eagerly validating pydantic iterators ([9d5f88a](https://github.com/gumnut-ai/photos-sdk-python/commit/9d5f88acbd10da584d39372a8fa11d7e0cae8051))

## 0.87.1 (2026-05-09)

Full Changelog: [v0.87.0...v0.87.1](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.87.0...v0.87.1)

### Bug Fixes

* **client:** add missing f-string prefix in file type error message ([3a15de6](https://github.com/gumnut-ai/photos-sdk-python/commit/3a15de693391fddddaf05b2cf00da139b78b9243))

## 0.87.0 (2026-05-08)

Full Changelog: [v0.86.0...v0.87.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.86.0...v0.87.0)

### Features

* **api:** api update ([395d5be](https://github.com/gumnut-ai/photos-sdk-python/commit/395d5be1b0e0ead35aaccfb3973153c73a9fef3b))

## 0.86.0 (2026-05-07)

Full Changelog: [v0.85.0...v0.86.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.85.0...v0.86.0)

### Features

* **api:** api update ([cb6cc8e](https://github.com/gumnut-ai/photos-sdk-python/commit/cb6cc8e7d773cc77acd0d3faa10735fc9c65bf5f))

## 0.85.0 (2026-05-07)

Full Changelog: [v0.84.0...v0.85.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.84.0...v0.85.0)

### Features

* **api:** Gumnut ([0648d9f](https://github.com/gumnut-ai/photos-sdk-python/commit/0648d9fb4528c652db34c4154072062d95e30235))

## 0.84.0 (2026-05-07)

Full Changelog: [v0.83.0...v0.84.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.83.0...v0.84.0)

### Features

* **api:** update docs url ([c82f001](https://github.com/gumnut-ai/photos-sdk-python/commit/c82f001038015379d2c1ab95fc5787158caee10f))

## 0.83.0 (2026-05-07)

Full Changelog: [v0.82.0...v0.83.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.82.0...v0.83.0)

### Features

* **api:** api update ([6fca116](https://github.com/gumnut-ai/photos-sdk-python/commit/6fca11639587a4f1a3347f54bd3ef2d9d3d6ce9e))
* **api:** update api keys endpoints ([8e6491d](https://github.com/gumnut-ai/photos-sdk-python/commit/8e6491d2864145d5c3c77a5f1ab6b9c966bec621))

## 0.82.0 (2026-05-06)

Full Changelog: [v0.81.0...v0.82.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.81.0...v0.82.0)

### Features

* **api:** more apis ([6570b91](https://github.com/gumnut-ai/photos-sdk-python/commit/6570b915533fc8725214b39c536c9be0b905ed06))

## 0.81.0 (2026-05-06)

Full Changelog: [v0.80.0...v0.81.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.80.0...v0.81.0)

### Features

* **api:** api update ([5e573be](https://github.com/gumnut-ai/photos-sdk-python/commit/5e573be8173f7e82e598194573a211e02b5f79b0))
* **api:** api update ([40f6a02](https://github.com/gumnut-ai/photos-sdk-python/commit/40f6a02db01a79ad1a7d1c13335fe7932795b3d8))

## 0.80.0 (2026-05-04)

Full Changelog: [v0.79.0...v0.80.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.79.0...v0.80.0)

### Features

* **api:** api update ([0553176](https://github.com/gumnut-ai/photos-sdk-python/commit/0553176b01180ee08feeaa57c1a3e0ae97eacc30))

## 0.79.0 (2026-05-02)

Full Changelog: [v0.78.0...v0.79.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.78.0...v0.79.0)

### Features

* **api:** api update ([8c89bf5](https://github.com/gumnut-ai/photos-sdk-python/commit/8c89bf5aad9a5458d199778216f270f29b8c2092))


### Chores

* **internal:** reformat pyproject.toml ([6ed862b](https://github.com/gumnut-ai/photos-sdk-python/commit/6ed862b9e820d1ea24edeb3923ef7b18af557193))

## 0.78.0 (2026-04-30)

Full Changelog: [v0.77.0...v0.78.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.77.0...v0.78.0)

### Features

* **api:** api update ([35a4012](https://github.com/gumnut-ai/photos-sdk-python/commit/35a4012ba483fdb298f16888078c6be0950c6269))

## 0.77.0 (2026-04-29)

Full Changelog: [v0.76.0...v0.77.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.76.0...v0.77.0)

### Features

* **api:** api update ([70bae51](https://github.com/gumnut-ai/photos-sdk-python/commit/70bae51699ddba7efdc442b4c034c630c7e4f016))
* **api:** api update ([e900ee1](https://github.com/gumnut-ai/photos-sdk-python/commit/e900ee11488c3fe4b57c7d3d9d097ee2f8132184))

## 0.76.0 (2026-04-28)

Full Changelog: [v0.75.0...v0.76.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.75.0...v0.76.0)

### Features

* **api:** add people merge endpoint ([e2dfbab](https://github.com/gumnut-ai/photos-sdk-python/commit/e2dfbabf58c3ef5e68ef3a159e4b742cc40f625b))

## 0.75.0 (2026-04-28)

Full Changelog: [v0.74.0...v0.75.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.74.0...v0.75.0)

### Features

* support setting headers via env ([14fd20b](https://github.com/gumnut-ai/photos-sdk-python/commit/14fd20bd7edd8f0168047ffed9e05dcdf4647edb))


### Bug Fixes

* use correct field name format for multipart file arrays ([5b546ea](https://github.com/gumnut-ai/photos-sdk-python/commit/5b546ea35b91a92ac63f9c6b8bf7192e8b9f738f))

## 0.74.0 (2026-04-24)

Full Changelog: [v0.73.0...v0.74.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.73.0...v0.74.0)

### Features

* **api:** api update ([510eecb](https://github.com/gumnut-ai/photos-sdk-python/commit/510eecb3ab822ced3f020dc3e331229b2a577909))

## 0.73.0 (2026-04-23)

Full Changelog: [v0.72.0...v0.73.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.72.0...v0.73.0)

### Features

* **api:** api update ([fe93d60](https://github.com/gumnut-ai/photos-sdk-python/commit/fe93d60f2202b2076708d3f6d863de3918eb7677))


### Chores

* **internal:** more robust bootstrap script ([fbf8f33](https://github.com/gumnut-ai/photos-sdk-python/commit/fbf8f33f8a41c0391e04e114cafc7d15fd2a241e))

## 0.72.0 (2026-04-21)

Full Changelog: [v0.71.0...v0.72.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.71.0...v0.72.0)

### Features

* **api:** api update ([41285bc](https://github.com/gumnut-ai/photos-sdk-python/commit/41285bc0eb99256ee4054566baaec3616e4f521d))

## 0.71.0 (2026-04-20)

Full Changelog: [v0.70.0...v0.71.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.70.0...v0.71.0)

### Features

* **api:** api update ([1a7f869](https://github.com/gumnut-ai/photos-sdk-python/commit/1a7f86923a5d030aa7962d400192fa304512f750))


### Performance Improvements

* **client:** optimize file structure copying in multipart requests ([2b58f33](https://github.com/gumnut-ai/photos-sdk-python/commit/2b58f33d8654aaa19a25d997f2ab8db32216652e))

## 0.70.0 (2026-04-17)

Full Changelog: [v0.69.0...v0.70.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.69.0...v0.70.0)

### Features

* **api:** api update ([6b17245](https://github.com/gumnut-ai/photos-sdk-python/commit/6b1724503d9c4134d80044d21c2781bdcc65d62e))

## 0.69.0 (2026-04-15)

Full Changelog: [v0.68.0...v0.69.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.68.0...v0.69.0)

### Features

* **api:** api update ([21506f1](https://github.com/gumnut-ai/photos-sdk-python/commit/21506f15f027d30870f7fd3ec8fdaddca0b9a100))

## 0.68.0 (2026-04-15)

Full Changelog: [v0.67.0...v0.68.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.67.0...v0.68.0)

### Features

* **api:** api update ([76d4ca8](https://github.com/gumnut-ai/photos-sdk-python/commit/76d4ca88933d52ce5bb8114f7c44566733603e96))

## 0.67.0 (2026-04-14)

Full Changelog: [v0.66.2...v0.67.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.66.2...v0.67.0)

### Features

* **api:** api update ([1f24337](https://github.com/gumnut-ai/photos-sdk-python/commit/1f243372460083d76a8e41f739ad8364ff31fca8))

## 0.66.2 (2026-04-11)

Full Changelog: [v0.66.1...v0.66.2](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.66.1...v0.66.2)

### Bug Fixes

* ensure file data are only sent as 1 parameter ([6be7bef](https://github.com/gumnut-ai/photos-sdk-python/commit/6be7beff503ac4e88bf0e5c00a398f4897715e28))

## 0.66.1 (2026-04-08)

Full Changelog: [v0.66.0...v0.66.1](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.66.0...v0.66.1)

### Bug Fixes

* **client:** preserve hardcoded query params when merging with user params ([c7c136d](https://github.com/gumnut-ai/photos-sdk-python/commit/c7c136d42ac940894177c0dd464c678cbef15451))

## 0.66.0 (2026-04-02)

Full Changelog: [v0.65.0...v0.66.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.65.0...v0.66.0)

### Features

* **api:** api update ([561b0c7](https://github.com/gumnut-ai/photos-sdk-python/commit/561b0c78aec6d30db5d3134015562006ecc20a4c))

## 0.65.0 (2026-04-01)

Full Changelog: [v0.64.0...v0.65.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.64.0...v0.65.0)

### Features

* **api:** api update ([8a65ed8](https://github.com/gumnut-ai/photos-sdk-python/commit/8a65ed8147c964395aa1318bacb9ba567fee2deb))

## 0.64.0 (2026-03-31)

Full Changelog: [v0.63.0...v0.64.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.63.0...v0.64.0)

### Features

* **api:** api update ([cbd4c6d](https://github.com/gumnut-ai/photos-sdk-python/commit/cbd4c6d51fdeb7f7dbc110efa51d5fa1fe79b38b))

## 0.63.0 (2026-03-30)

Full Changelog: [v0.62.0...v0.63.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.62.0...v0.63.0)

### Features

* **api:** api update ([136af91](https://github.com/gumnut-ai/photos-sdk-python/commit/136af91d4aaca362de374b4716aa951ed3c1da7e))

## 0.62.0 (2026-03-27)

Full Changelog: [v0.61.1...v0.62.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.61.1...v0.62.0)

### Features

* **internal:** implement indices array format for query and form serialization ([2275744](https://github.com/gumnut-ai/photos-sdk-python/commit/2275744f613270527b793de9aef3ce335bded486))

## 0.61.1 (2026-03-25)

Full Changelog: [v0.61.0...v0.61.1](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.61.0...v0.61.1)

### Features

* **api:** api update ([30bb6f9](https://github.com/gumnut-ai/photos-sdk-python/commit/30bb6f942a3767a43e87ade3d75d3bd3a1d9fe1a))


### Chores

* **ci:** skip lint on metadata-only changes ([6ea6ae5](https://github.com/gumnut-ai/photos-sdk-python/commit/6ea6ae510378cf5501e51a22798b90f56877c710))
* **internal:** update gitignore ([2e9531c](https://github.com/gumnut-ai/photos-sdk-python/commit/2e9531c27d398fe7dadc11abb189b78fd0a297a1))

## 0.61.0 (2026-03-23)

Full Changelog: [v0.60.0...v0.61.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.60.0...v0.61.0)

### Features

* **api:** api update ([67b4145](https://github.com/gumnut-ai/photos-sdk-python/commit/67b4145f739cb04694fec5475ae0b32a861ddce6))

## 0.60.0 (2026-03-23)

Full Changelog: [v0.59.0...v0.60.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.59.0...v0.60.0)

### Features

* **api:** api update ([9d66f13](https://github.com/gumnut-ai/photos-sdk-python/commit/9d66f13beb4d4f9a4cefbb67a1a68e00635cfbc5))

## 0.59.0 (2026-03-23)

Full Changelog: [v0.58.1...v0.59.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.58.1...v0.59.0)

### Features

* **api:** api update ([b31eb37](https://github.com/gumnut-ai/photos-sdk-python/commit/b31eb37e40a4fc22882c17688237c278d39367c1))

## 0.58.1 (2026-03-20)

Full Changelog: [v0.58.0...v0.58.1](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.58.0...v0.58.1)

### Bug Fixes

* sanitize endpoint path params ([75fc602](https://github.com/gumnut-ai/photos-sdk-python/commit/75fc6027c8ce0b1ba72d87f37a9774958a26513e))

## 0.58.0 (2026-03-18)

Full Changelog: [v0.57.0...v0.58.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.57.0...v0.58.0)

### Features

* **api:** api update ([cd51811](https://github.com/gumnut-ai/photos-sdk-python/commit/cd5181197e5147e5126901e12b188c55a5d45554))

## 0.57.0 (2026-03-18)

Full Changelog: [v0.56.2...v0.57.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.56.2...v0.57.0)

### Features

* **api:** api update ([4fd5bca](https://github.com/gumnut-ai/photos-sdk-python/commit/4fd5bca714d9d979cfbaee55a6a4a227ea6d63be))
* **api:** api update ([2001ac6](https://github.com/gumnut-ai/photos-sdk-python/commit/2001ac654a13969da7469d094469f713ec2f21cf))


### Chores

* **internal:** tweak CI branches ([47e8dd5](https://github.com/gumnut-ai/photos-sdk-python/commit/47e8dd5eb33995e7081819973663e15b1faf0e5f))

## 0.56.2 (2026-03-17)

Full Changelog: [v0.56.1...v0.56.2](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.56.1...v0.56.2)

### Bug Fixes

* **deps:** bump minimum typing-extensions version ([d8a7025](https://github.com/gumnut-ai/photos-sdk-python/commit/d8a7025599c27fadbc414d4febf7a77b751aea5e))

## 0.56.1 (2026-03-17)

Full Changelog: [v0.56.0...v0.56.1](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.56.0...v0.56.1)

### Bug Fixes

* **pydantic:** do not pass `by_alias` unless set ([7b51c13](https://github.com/gumnut-ai/photos-sdk-python/commit/7b51c134510611d72b9dcb487c48a809e714dfe1))

## 0.56.0 (2026-03-13)

Full Changelog: [v0.55.0...v0.56.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.55.0...v0.56.0)

### Features

* **api:** suggested addition to models ([e3fdb20](https://github.com/gumnut-ai/photos-sdk-python/commit/e3fdb20b5df0c6791b617a6edb5c67e8294d530c))

## 0.55.0 (2026-03-09)

Full Changelog: [v0.54.0...v0.55.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.54.0...v0.55.0)

### Features

* **api:** added /api/assets/counts ([2c7888c](https://github.com/gumnut-ai/photos-sdk-python/commit/2c7888c34f6e2e856bc0c5989d788ba1eb016845))


### Chores

* **ci:** bump uv version ([43d9af6](https://github.com/gumnut-ai/photos-sdk-python/commit/43d9af6f0f8634e0fe77eb7ea5c08649e5ad0ebb))
* **ci:** skip uploading artifacts on stainless-internal branches ([5491850](https://github.com/gumnut-ai/photos-sdk-python/commit/54918500afe7fd4b6fb7077591d47421f5f90b82))
* update placeholder string ([594664b](https://github.com/gumnut-ai/photos-sdk-python/commit/594664bda17ebd9de1b70bd420070b7a3928b781))

## 0.54.0 (2026-02-25)

Full Changelog: [v0.53.0...v0.54.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.53.0...v0.54.0)

### Features

* **api:** api update ([18fd341](https://github.com/gumnut-ai/photos-sdk-python/commit/18fd341290a98086e17764c72e026b3a33159d94))


### Chores

* **internal:** add request options to SSE classes ([4f4ce9f](https://github.com/gumnut-ai/photos-sdk-python/commit/4f4ce9f78ef6ef53a5f8d25cf6d5743a838e67ac))
* **internal:** make `test_proxy_environment_variables` more resilient ([27ea105](https://github.com/gumnut-ai/photos-sdk-python/commit/27ea105f1351d38befc745c9da13bd46be3a2651))
* **internal:** make `test_proxy_environment_variables` more resilient to env ([7921eb4](https://github.com/gumnut-ai/photos-sdk-python/commit/7921eb4cec93f1b57c31665018d12420f3c3df8d))
* **internal:** remove mock server code ([d907cc5](https://github.com/gumnut-ai/photos-sdk-python/commit/d907cc577b3c79a0179d27521ec00f842e9a1db9))
* update mock server docs ([6204184](https://github.com/gumnut-ai/photos-sdk-python/commit/62041848bbb370d50848ef7a43a34e637526b23f))

## 0.53.0 (2026-02-19)

Full Changelog: [v0.52.0...v0.53.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.52.0...v0.53.0)

### Features

* **api:** remove events v2 ([e016115](https://github.com/gumnut-ai/photos-sdk-python/commit/e0161151e813a4b885881bd981e1d4ff00098e1e))

## 0.52.0 (2026-02-19)

Full Changelog: [v0.51.0...v0.52.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.51.0...v0.52.0)

### Features

* **api:** add ExifResponse ([084a1ad](https://github.com/gumnut-ai/photos-sdk-python/commit/084a1adde1e8bba68f93b09ef9d00c01f41a2ef5))

## 0.51.0 (2026-02-19)

Full Changelog: [v0.50.0...v0.51.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.50.0...v0.51.0)

### Features

* **api:** new events ([19fdd8e](https://github.com/gumnut-ai/photos-sdk-python/commit/19fdd8ef28dcd0b4e53f4a47ada06ebeebbfdfaf))

## 0.50.0 (2026-02-19)

Full Changelog: [v0.49.0...v0.50.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.49.0...v0.50.0)

### Features

* **api:** api update ([bd7c8a8](https://github.com/gumnut-ai/photos-sdk-python/commit/bd7c8a83b80b240126c08b1ea89747e3652157de))

## 0.49.0 (2026-02-18)

Full Changelog: [v0.48.0...v0.49.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.48.0...v0.49.0)

### Features

* **api:** api update ([9d618ff](https://github.com/gumnut-ai/photos-sdk-python/commit/9d618ff1d7ba377cfe7a028363bf860b65092fe2))

## 0.48.0 (2026-02-17)

Full Changelog: [v0.47.0...v0.48.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.47.0...v0.48.0)

### Features

* **api:** update python to newer edition. ([3848967](https://github.com/gumnut-ai/photos-sdk-python/commit/384896784836cf0f70026491f2a8bfbb6a1f95d3))


### Chores

* update SDK settings ([63cdc47](https://github.com/gumnut-ai/photos-sdk-python/commit/63cdc477da42222bc64b6348ef7829c34fbe81cf))

## 0.47.0 (2026-02-17)

Full Changelog: [v0.46.0...v0.47.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.46.0...v0.47.0)

### Features

* **api:** dedicated album_assets endpoint with pagination ([860cafb](https://github.com/gumnut-ai/photos-sdk-python/commit/860cafb96764b5a2e8863120c8a2c4add34e764e))
* **api:** manual updates ([0837d06](https://github.com/gumnut-ai/photos-sdk-python/commit/0837d062b81ef4ad34fe644f66e7ed1c0ea8649a))


### Chores

* format all `api.md` files ([ad3a6f0](https://github.com/gumnut-ai/photos-sdk-python/commit/ad3a6f0cacb12c0dd6ded960ff25f9893819c8a4))

## 0.46.0 (2026-02-12)

Full Changelog: [v0.45.0...v0.46.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.45.0...v0.46.0)

### Features

* **api:** manual updates ([6f76f41](https://github.com/gumnut-ai/photos-sdk-python/commit/6f76f41c62c8baade0e9775439173cdf588de851))


### Chores

* **internal:** fix lint error on Python 3.14 ([4bdf8ad](https://github.com/gumnut-ai/photos-sdk-python/commit/4bdf8ad1d1aaaabe128c1d9b83e7606253def87c))

## 0.45.0 (2026-02-11)

Full Changelog: [v0.44.0...v0.45.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.44.0...v0.45.0)

### Features

* **api:** api update ([57c0e73](https://github.com/gumnut-ai/photos-sdk-python/commit/57c0e731678fd93d4822f656c917e8094e24294c))

## 0.44.0 (2026-02-11)

Full Changelog: [v0.43.0...v0.44.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.43.0...v0.44.0)

### Features

* **api:** manual updates ([6588338](https://github.com/gumnut-ai/photos-sdk-python/commit/65883384d8283cfdd82a994aeacc54fd84c7f272))

## 0.43.0 (2026-02-11)

Full Changelog: [v0.42.0...v0.43.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.42.0...v0.43.0)

### Features

* **api:** manual updates ([33ef1df](https://github.com/gumnut-ai/photos-sdk-python/commit/33ef1dfa72c656e5de9a00081d0c3efe6a992c33))


### Chores

* **internal:** bump dependencies ([a491dad](https://github.com/gumnut-ai/photos-sdk-python/commit/a491dada076a9008d3bb2010a2588b1d5e7df1d3))

## 0.42.0 (2026-02-01)

Full Changelog: [v0.41.0...v0.42.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.41.0...v0.42.0)

### Features

* **api:** api update ([bf357ce](https://github.com/gumnut-ai/photos-sdk-python/commit/bf357ce4db47243f2aa35e473abd4ad16b02b0ed))

## 0.41.0 (2026-02-01)

Full Changelog: [v0.40.0...v0.41.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.40.0...v0.41.0)

### Features

* **api:** api update ([0bfe1fd](https://github.com/gumnut-ai/photos-sdk-python/commit/0bfe1fd8f4e10508c529bc20b723697661c51c83))

## 0.40.0 (2026-02-01)

Full Changelog: [v0.39.0...v0.40.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.39.0...v0.40.0)

### Features

* **api:** remove mcp server ([d6bb57d](https://github.com/gumnut-ai/photos-sdk-python/commit/d6bb57decbd07b380315f61de5b938c4dc609072))

## 0.39.0 (2026-01-30)

Full Changelog: [v0.38.1...v0.39.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.38.1...v0.39.0)

### Features

* **client:** add custom JSON encoder for extended type support ([2a73479](https://github.com/gumnut-ai/photos-sdk-python/commit/2a734796523f0dfc19cd2cca3202fd420404bf2b))

## 0.38.1 (2026-01-29)

Full Changelog: [v0.38.0...v0.38.1](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.38.0...v0.38.1)

### Bug Fixes

* **docs:** fix mcp installation instructions for remote servers ([12ce98d](https://github.com/gumnut-ai/photos-sdk-python/commit/12ce98d499e2214b942a0eafba7c091d57bcdbc9))

## 0.38.0 (2026-01-28)

Full Changelog: [v0.37.0...v0.38.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.37.0...v0.38.0)

### Features

* **api:** api update ([40784fb](https://github.com/gumnut-ai/photos-sdk-python/commit/40784fb6c633e7f5413cb1e3ea276c6817c137a7))


### Chores

* **ci:** upgrade `actions/github-script` ([4d035bc](https://github.com/gumnut-ai/photos-sdk-python/commit/4d035bcec3d2b9d0605f8a695a54da478905af5d))
* **internal:** update `actions/checkout` version ([e66d26d](https://github.com/gumnut-ai/photos-sdk-python/commit/e66d26d99a7de8a6c085078e81a85b97fac7218a))

## 0.37.0 (2026-01-14)

Full Changelog: [v0.36.1...v0.37.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.36.1...v0.37.0)

### Features

* **client:** add support for binary request streaming ([c345786](https://github.com/gumnut-ai/photos-sdk-python/commit/c345786971efb2fd7a6a62f2f4d64d0ec08b86e5))

## 0.36.1 (2026-01-08)

Full Changelog: [v0.36.0...v0.36.1](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.36.0...v0.36.1)

### Bug Fixes

* **client:** loosen auth header validation ([c2ed653](https://github.com/gumnut-ai/photos-sdk-python/commit/c2ed653a5a58d6ea3370c23a67dc7281e8955ce5))

## 0.36.0 (2026-01-06)

Full Changelog: [v0.35.0...v0.36.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.35.0...v0.36.0)

### Features

* **api:** api update ([303c50d](https://github.com/gumnut-ai/photos-sdk-python/commit/303c50d3277e16a2fa6873172fc3d196187cd167))


### Chores

* **internal:** codegen related update ([781be79](https://github.com/gumnut-ai/photos-sdk-python/commit/781be79e0fd586c182f9b094bc996f057c681f13))


### Documentation

* prominently feature MCP server setup in root SDK readmes ([6ad6801](https://github.com/gumnut-ai/photos-sdk-python/commit/6ad68015d172f55235dd80d1b1e1be285bbaf036))

## 0.35.0 (2025-12-24)

Full Changelog: [v0.34.0...v0.35.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.34.0...v0.35.0)

### Features

* **api:** manual updates ([74e40cb](https://github.com/gumnut-ai/photos-sdk-python/commit/74e40cbe2c3d25309d90a4d7e121f5ab1e1eccfc))

## 0.34.0 (2025-12-24)

Full Changelog: [v0.33.0...v0.34.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.33.0...v0.34.0)

### Features

* **api:** manual updates ([598695a](https://github.com/gumnut-ai/photos-sdk-python/commit/598695aa09b8ad2dc3f3fd1663522c31dbdc504a))

## 0.33.0 (2025-12-24)

Full Changelog: [v0.32.0...v0.33.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.32.0...v0.33.0)

### Features

* **api:** manual updates ([f7593d9](https://github.com/gumnut-ai/photos-sdk-python/commit/f7593d9d196af7d75376d5984124aa1a84918626))

## 0.32.0 (2025-12-23)

Full Changelog: [v0.31.0...v0.32.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.31.0...v0.32.0)

### Features

* **api:** add events endpoint ([cb347df](https://github.com/gumnut-ai/photos-sdk-python/commit/cb347df5f14899bedb96debdb0e705a0a9cc3d1e))

## 0.31.0 (2025-12-23)

Full Changelog: [v0.30.0...v0.31.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.30.0...v0.31.0)

### Features

* **api:** api update ([6e68ba1](https://github.com/gumnut-ai/photos-sdk-python/commit/6e68ba1778c50f3ae47cd9883d8b4267fbd63cb1))

## 0.30.0 (2025-12-19)

Full Changelog: [v0.29.2...v0.30.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.29.2...v0.30.0)

### Features

* **api:** api update ([04da2a1](https://github.com/gumnut-ai/photos-sdk-python/commit/04da2a1b0a907a685c368f5748327ffac1af6ebb))


### Chores

* **internal:** add `--fix` argument to lint script ([df8c6f9](https://github.com/gumnut-ai/photos-sdk-python/commit/df8c6f9596fa96a1481f77b94517e961620211cb))

## 0.29.2 (2025-12-18)

Full Changelog: [v0.29.1...v0.29.2](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.29.1...v0.29.2)

### Bug Fixes

* use async_to_httpx_files in patch method ([ebaccde](https://github.com/gumnut-ai/photos-sdk-python/commit/ebaccde6749ddd584fdfc847986281c85a357700))


### Chores

* **internal:** add missing files argument to base client ([33192f7](https://github.com/gumnut-ai/photos-sdk-python/commit/33192f72ded57e9f4861f61695ea4e82c5640876))
* speedup initial import ([22dc3b8](https://github.com/gumnut-ai/photos-sdk-python/commit/22dc3b80076669169b10e2983e6e3f0ebee1a1b9))

## 0.29.1 (2025-12-09)

Full Changelog: [v0.29.0...v0.29.1](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.29.0...v0.29.1)

### Bug Fixes

* **types:** allow pyright to infer TypedDict types within SequenceNotStr ([fb13e66](https://github.com/gumnut-ai/photos-sdk-python/commit/fb13e66ada31ee6cfd3c17d34d02a627aee295f2))


### Chores

* add missing docstrings ([4731a0e](https://github.com/gumnut-ai/photos-sdk-python/commit/4731a0e5e40342003b86392e7ad4bcdeaf1f32a4))

## 0.29.0 (2025-12-05)

Full Changelog: [v0.28.0...v0.29.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.28.0...v0.29.0)

### Features

* **api:** manual updates ([19fa906](https://github.com/gumnut-ai/photos-sdk-python/commit/19fa90676b6a57c3b3f61ddd08ff5ad2a709a63e))

## 0.28.0 (2025-12-04)

Full Changelog: [v0.27.0...v0.28.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.27.0...v0.28.0)

### Features

* **api:** manual updates ([87a10b3](https://github.com/gumnut-ai/photos-sdk-python/commit/87a10b37df98aa81650ac95c0b05c31536c75872))

## 0.27.0 (2025-12-04)

Full Changelog: [v0.26.1...v0.27.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.26.1...v0.27.0)

### Features

* **api:** api update ([35111cc](https://github.com/gumnut-ai/photos-sdk-python/commit/35111ccbddbe29ca33547771686964453a14f689))


### Chores

* **docs:** use environment variables for authentication in code snippets ([1fd78ff](https://github.com/gumnut-ai/photos-sdk-python/commit/1fd78ff65344662ba1dd01e0bf8b8d73518f76b6))
* update lockfile ([061d965](https://github.com/gumnut-ai/photos-sdk-python/commit/061d96572b6ee9c07b0d4327788d4b47bdf811b2))

## 0.26.1 (2025-11-28)

Full Changelog: [v0.26.0...v0.26.1](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.26.0...v0.26.1)

### Bug Fixes

* ensure streams are always closed ([2e7eb40](https://github.com/gumnut-ai/photos-sdk-python/commit/2e7eb40b93ab7b71f98744ad02aecfb68d014d8b))


### Chores

* add Python 3.14 classifier and testing ([0255e7f](https://github.com/gumnut-ai/photos-sdk-python/commit/0255e7f0f5a20de4a48990f0e1959d9d7f6499f6))
* **deps:** mypy 1.18.1 has a regression, pin to 1.17 ([79d5192](https://github.com/gumnut-ai/photos-sdk-python/commit/79d5192ea4e8e9124d6e373cacfdc4c05aeeb777))

## 0.26.0 (2025-11-20)

Full Changelog: [v0.25.0...v0.26.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.25.0...v0.26.0)

### Features

* **api:** manual updates ([9f20379](https://github.com/gumnut-ai/photos-sdk-python/commit/9f20379b38433faeec641b98627c46f98f93fb22))

## 0.25.0 (2025-11-14)

Full Changelog: [v0.24.3...v0.25.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.24.3...v0.25.0)

### Features

* **api:** manual updates ([300a7c1](https://github.com/gumnut-ai/photos-sdk-python/commit/300a7c1fc9af1a3395a315d924f7d917ac71d23b))

## 0.24.3 (2025-11-12)

Full Changelog: [v0.24.2...v0.24.3](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.24.2...v0.24.3)

### Bug Fixes

* **compat:** update signatures of `model_dump` and `model_dump_json` for Pydantic v1 ([ace4bf1](https://github.com/gumnut-ai/photos-sdk-python/commit/ace4bf110674eb22aa0035a26cf74cd7a1b6ccfb))

## 0.24.2 (2025-11-11)

Full Changelog: [v0.24.1...v0.24.2](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.24.1...v0.24.2)

### Bug Fixes

* compat with Python 3.14 ([4e82ad5](https://github.com/gumnut-ai/photos-sdk-python/commit/4e82ad5b318f0e4709ea818e2395fea804635155))


### Chores

* **internal/tests:** avoid race condition with implicit client cleanup ([f9b56b0](https://github.com/gumnut-ai/photos-sdk-python/commit/f9b56b0981d0bb9faa19bd4276b351edb47781af))
* **internal:** grammar fix (it's -&gt; its) ([448bed0](https://github.com/gumnut-ai/photos-sdk-python/commit/448bed012f9dccfae7b16e8e0e53d0daa0216a0c))
* **package:** drop Python 3.8 support ([b050f3b](https://github.com/gumnut-ai/photos-sdk-python/commit/b050f3b24f714ee8f0604787af0d4994dfc619df))

## 0.24.1 (2025-10-30)

Full Changelog: [v0.24.0...v0.24.1](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.24.0...v0.24.1)

### Bug Fixes

* **client:** close streams without requiring full consumption ([f7c5cec](https://github.com/gumnut-ai/photos-sdk-python/commit/f7c5cecefaef0afd39e6707a2e45d455cae2dd7f))

## 0.24.0 (2025-10-25)

Full Changelog: [v0.23.0...v0.24.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.23.0...v0.24.0)

### Features

* **api:** manual updates ([b1c469c](https://github.com/gumnut-ai/photos-sdk-python/commit/b1c469c213f371504079a96c1b214ad38f5db52a))

## 0.23.0 (2025-10-25)

Full Changelog: [v0.22.0...v0.23.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.22.0...v0.23.0)

### Features

* **api:** manual updates ([3b3b835](https://github.com/gumnut-ai/photos-sdk-python/commit/3b3b835952e84c583232da4682ba06053a5c8ca9))

## 0.22.0 (2025-10-24)

Full Changelog: [v0.21.0...v0.22.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.21.0...v0.22.0)

### Features

* **api:** manual updates ([136ab08](https://github.com/gumnut-ai/photos-sdk-python/commit/136ab0819dcbc4439751a47ed6d6e1a6139b96dc))


### Chores

* bump `httpx-aiohttp` version to 0.1.9 ([4df76b7](https://github.com/gumnut-ai/photos-sdk-python/commit/4df76b7baaa1338ecb51bdb891d86877a816c399))

## 0.21.0 (2025-10-14)

Full Changelog: [v0.20.0...v0.21.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.20.0...v0.21.0)

### Features

* **api:** api update ([09c3ac7](https://github.com/gumnut-ai/photos-sdk-python/commit/09c3ac75ac0060a7e9846886cada506ceae920ec))

## 0.20.0 (2025-10-14)

Full Changelog: [v0.19.1...v0.20.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.19.1...v0.20.0)

### Features

* **api:** api update ([8e80eea](https://github.com/gumnut-ai/photos-sdk-python/commit/8e80eead1dd1156d0ca372c1fe6721da57ca2e5b))

## 0.19.1 (2025-10-11)

Full Changelog: [v0.19.0...v0.19.1](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.19.0...v0.19.1)

### Chores

* **internal:** detect missing future annotations with ruff ([1ebadca](https://github.com/gumnut-ai/photos-sdk-python/commit/1ebadca5f423c66b20deebdcb2ef29374ae94b7b))

## 0.19.0 (2025-10-11)

Full Changelog: [v0.18.0...v0.19.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.18.0...v0.19.0)

### Features

* **api:** api update ([ef82266](https://github.com/gumnut-ai/photos-sdk-python/commit/ef822669580f30eebbd32131220758ec6d3de153))

## 0.18.0 (2025-10-10)

Full Changelog: [v0.17.0...v0.18.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.17.0...v0.18.0)

### Features

* **api:** api update ([046ca31](https://github.com/gumnut-ai/photos-sdk-python/commit/046ca31c1bd7a7686a87ac8a2aec9750c180bb84))


### Chores

* do not install brew dependencies in ./scripts/bootstrap by default ([1275e54](https://github.com/gumnut-ai/photos-sdk-python/commit/1275e541fb2449be30ccc6709921415b52579298))

## 0.17.0 (2025-09-19)

Full Changelog: [v0.16.0...v0.17.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.16.0...v0.17.0)

### Features

* **api:** add POST endpoint for /api/search ([c388820](https://github.com/gumnut-ai/photos-sdk-python/commit/c3888205fba76e71294290cf41be278f3c5f7cfa))

## 0.16.0 (2025-09-19)

Full Changelog: [v0.15.0...v0.16.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.15.0...v0.16.0)

### Features

* **api:** api update ([0d76ce6](https://github.com/gumnut-ai/photos-sdk-python/commit/0d76ce6b4b6b31a93065a2199e02a6921355729c))


### Chores

* **types:** change optional parameter type from NotGiven to Omit ([cca4380](https://github.com/gumnut-ai/photos-sdk-python/commit/cca438059abcccb4e6fa4615dcfb38019b935367))

## 0.15.0 (2025-09-17)

Full Changelog: [v0.14.2...v0.15.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.14.2...v0.15.0)

### Features

* improve future compat with pydantic v3 ([b9f30da](https://github.com/gumnut-ai/photos-sdk-python/commit/b9f30da7fea6249bc77233095c781e09d7068b97))
* **types:** replace List[str] with SequenceNotStr in params ([d20801f](https://github.com/gumnut-ai/photos-sdk-python/commit/d20801f185a7ba0c5f8910ef15c7dbe79d411cb8))


### Chores

* **internal:** move mypy configurations to `pyproject.toml` file ([ca80dd1](https://github.com/gumnut-ai/photos-sdk-python/commit/ca80dd1a9df18e9d68a6bea417da573339b9fc37))
* **internal:** update pydantic dependency ([0f04184](https://github.com/gumnut-ai/photos-sdk-python/commit/0f04184bdf485dcd77ada29da19e39e1e504549a))
* **tests:** simplify `get_platform` test ([5e13b95](https://github.com/gumnut-ai/photos-sdk-python/commit/5e13b9506f7ce493ec4b4d0b89919c7f35bbf0e4))

## 0.14.2 (2025-09-03)

Full Changelog: [v0.14.1...v0.14.2](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.14.1...v0.14.2)

### Chores

* **internal:** add Sequence related utils ([db0db9e](https://github.com/gumnut-ai/photos-sdk-python/commit/db0db9ec63d048b4172cf2fb38ea842ae2404db0))

## 0.14.1 (2025-08-27)

Full Changelog: [v0.14.0...v0.14.1](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.14.0...v0.14.1)

### Bug Fixes

* avoid newer type syntax ([34b1737](https://github.com/gumnut-ai/photos-sdk-python/commit/34b173762059d93dfe910977308d316164199755))


### Chores

* **internal:** change ci workflow machines ([9c4239f](https://github.com/gumnut-ai/photos-sdk-python/commit/9c4239f58a9072d326ac2596413672c300d039c0))
* **internal:** update pyright exclude list ([27cbff1](https://github.com/gumnut-ai/photos-sdk-python/commit/27cbff13fe231371a5a69af364fcab9241e23448))
* update github action ([ab7a3a8](https://github.com/gumnut-ai/photos-sdk-python/commit/ab7a3a8c375efeecc2975463574d5cd71e8fbb54))

## 0.14.0 (2025-08-20)

Full Changelog: [v0.13.1...v0.14.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.13.1...v0.14.0)

### Features

* **api:** api update ([955bd69](https://github.com/gumnut-ai/photos-sdk-python/commit/955bd6990611d00ae7f0aba994054c8c4ec818ab))

## 0.13.1 (2025-08-12)

Full Changelog: [v0.13.0...v0.13.1](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.13.0...v0.13.1)

### Chores

* **internal:** codegen related update ([d19c185](https://github.com/gumnut-ai/photos-sdk-python/commit/d19c185695ae243e38614a224e69b2bd89bc8568))
* **internal:** fix ruff target version ([d384290](https://github.com/gumnut-ai/photos-sdk-python/commit/d3842908f13beb8eeef49aa0e06afd68f0eb2215))
* **internal:** update comment in script ([c9ba910](https://github.com/gumnut-ai/photos-sdk-python/commit/c9ba910fb13143eb0a0b6870273e004b2d5bd369))
* update @stainless-api/prism-cli to v5.15.0 ([a9e63a2](https://github.com/gumnut-ai/photos-sdk-python/commit/a9e63a2a2d00d66f69449da804ef7916c50f3363))

## 0.13.0 (2025-07-31)

Full Changelog: [v0.12.1...v0.13.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.12.1...v0.13.0)

### Features

* **api:** api update ([6e5c690](https://github.com/gumnut-ai/photos-sdk-python/commit/6e5c690b1076fcdb2f26e197634832b6a998570c))
* **client:** support file upload requests ([bddc90b](https://github.com/gumnut-ai/photos-sdk-python/commit/bddc90b9b61df156384d517260f727e083abf0e4))


### Chores

* **project:** add settings file for vscode ([5e8cb9d](https://github.com/gumnut-ai/photos-sdk-python/commit/5e8cb9def6f21061501cd5d4fe34cbf8fba5a849))

## 0.12.1 (2025-07-23)

Full Changelog: [v0.12.0...v0.12.1](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.12.0...v0.12.1)

### Bug Fixes

* **parsing:** parse extra field types ([822837e](https://github.com/gumnut-ai/photos-sdk-python/commit/822837e1c24e5fb517211f3e994dfe1e39b5702b))

## 0.12.0 (2025-07-22)

Full Changelog: [v0.11.0...v0.12.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.11.0...v0.12.0)

### Features

* **api:** add library create endpoint ([6d22606](https://github.com/gumnut-ai/photos-sdk-python/commit/6d226061e035edd49a07afd3c18063f380d08eb4))
* **api:** api update ([d5df4be](https://github.com/gumnut-ai/photos-sdk-python/commit/d5df4bed7cdc4fdb6a22c62d25158b7bfd270cc2))

## 0.11.0 (2025-07-22)

Full Changelog: [v0.10.1...v0.11.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.10.1...v0.11.0)

### Features

* **api:** api update ([7c3f454](https://github.com/gumnut-ai/photos-sdk-python/commit/7c3f454e9c2abec99801d75ba2388b5183e081d1))

## 0.10.1 (2025-07-22)

Full Changelog: [v0.10.0...v0.10.1](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.10.0...v0.10.1)

### Bug Fixes

* **parsing:** ignore empty metadata ([056f96f](https://github.com/gumnut-ai/photos-sdk-python/commit/056f96fd573397cf3f45a1fa766f2bcb1a1f3e7e))

## 0.10.0 (2025-07-17)

Full Changelog: [v0.9.4...v0.10.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.9.4...v0.10.0)

### Features

* **api:** api update ([e39e3d8](https://github.com/gumnut-ai/photos-sdk-python/commit/e39e3d8b1ff1a955c53d68be9e0b06fad477a6fd))
* clean up environment call outs ([e5a7a4e](https://github.com/gumnut-ai/photos-sdk-python/commit/e5a7a4e2f1c2501eba0f46372cd9e9cd3186412d))

## 0.9.4 (2025-07-12)

Full Changelog: [v0.9.3...v0.9.4](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.9.3...v0.9.4)

### Bug Fixes

* **client:** don't send Content-Type header on GET requests ([f3def6e](https://github.com/gumnut-ai/photos-sdk-python/commit/f3def6e712004c46419e864b6ed69b0a4af3ae5b))


### Chores

* **readme:** fix version rendering on pypi ([30cbb2b](https://github.com/gumnut-ai/photos-sdk-python/commit/30cbb2bdd28e666a7f1d4e615461f6a951b8bbcd))

## 0.9.3 (2025-07-10)

Full Changelog: [v0.9.2...v0.9.3](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.9.2...v0.9.3)

### Bug Fixes

* **parsing:** correctly handle nested discriminated unions ([63faaab](https://github.com/gumnut-ai/photos-sdk-python/commit/63faaab3b0fb0041abd0d66b3c2dd96cade9fa90))


### Chores

* **ci:** change upload type ([ca31e68](https://github.com/gumnut-ai/photos-sdk-python/commit/ca31e6827ee228a391f5904fa2b2f056d154e576))
* **internal:** bump pinned h11 dep ([8d80982](https://github.com/gumnut-ai/photos-sdk-python/commit/8d809820e437efe14a35b484ba65ba9dd69078e2))
* **internal:** codegen related update ([8ff7649](https://github.com/gumnut-ai/photos-sdk-python/commit/8ff76493a04eab2fc0aaf875f48f80d45130a185))
* **package:** mark python 3.13 as supported ([90898f3](https://github.com/gumnut-ai/photos-sdk-python/commit/90898f3e648a33114fab3873e25dcf4ad5f8ec49))

## 0.9.2 (2025-06-30)

Full Changelog: [v0.9.1...v0.9.2](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.9.1...v0.9.2)

### Bug Fixes

* **ci:** correct conditional ([945a232](https://github.com/gumnut-ai/photos-sdk-python/commit/945a232a49eb81d9db483484f7ecdd54ffb81b4a))


### Chores

* **ci:** only run for pushes and fork pull requests ([6b4eb63](https://github.com/gumnut-ai/photos-sdk-python/commit/6b4eb630121e386ff323c4f48a62a7bc0969a69b))

## 0.9.1 (2025-06-27)

Full Changelog: [v0.9.0...v0.9.1](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.9.0...v0.9.1)

### Bug Fixes

* **ci:** release-doctor — report correct token name ([11fa039](https://github.com/gumnut-ai/photos-sdk-python/commit/11fa039fb387c2faeccf5508af8b25730e8c109e))

## 0.9.0 (2025-06-25)

Full Changelog: [v0.8.0...v0.9.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.8.0...v0.9.0)

### Features

* **api:** api update ([74a73a9](https://github.com/gumnut-ai/photos-sdk-python/commit/74a73a98589e07358f074fa6e51defe0f4d4b3ec))


### Chores

* **internal:** codegen related update ([d6d02e6](https://github.com/gumnut-ai/photos-sdk-python/commit/d6d02e6afa5ecd52c1cc70f423ad2de251c9b1f1))

## 0.8.0 (2025-06-24)

Full Changelog: [v0.7.1...v0.8.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.7.1...v0.8.0)

### Features

* **api:** api update ([d9bded0](https://github.com/gumnut-ai/photos-sdk-python/commit/d9bded062febef15c4a386faedbd35520167153f))


### Chores

* **internal:** version bump ([f0221d0](https://github.com/gumnut-ai/photos-sdk-python/commit/f0221d041905ad7076f13568826b120bb98c991e))

## 0.7.1 (2025-06-24)

Full Changelog: [v0.7.0...v0.7.1](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.7.0...v0.7.1)

### Chores

* **tests:** skip some failing tests on the latest python versions ([60ec013](https://github.com/gumnut-ai/photos-sdk-python/commit/60ec01346fe4755edea5adacaf6e8c81db32fdb9))

## 0.7.0 (2025-06-24)

Full Changelog: [v0.6.0...v0.7.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.6.0...v0.7.0)

### Features

* **api:** api update ([b97548a](https://github.com/gumnut-ai/photos-sdk-python/commit/b97548a93716e68a9d86c3e34840c3d33917c870))
* **client:** add support for aiohttp ([e0636cf](https://github.com/gumnut-ai/photos-sdk-python/commit/e0636cff5339f64f80fbde5d7842c4686b470a28))

## 0.6.0 (2025-06-20)

Full Changelog: [v0.5.2...v0.6.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.5.2...v0.6.0)

### Features

* **api:** api update ([e3228ea](https://github.com/gumnut-ai/photos-sdk-python/commit/e3228ea37e463b78210f037de208eebd99c78f41))

## 0.5.2 (2025-06-19)

Full Changelog: [v0.5.1...v0.5.2](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.5.1...v0.5.2)

### Bug Fixes

* **tests:** fix: tests which call HTTP endpoints directly with the example parameters ([df7fc1e](https://github.com/gumnut-ai/photos-sdk-python/commit/df7fc1ef90c5cab99095ce827ece0bf1ff53a174))


### Chores

* **ci:** enable for pull requests ([46b3767](https://github.com/gumnut-ai/photos-sdk-python/commit/46b37675813ffe25e79a0322049d84ed109dd2f1))
* **internal:** update conftest.py ([64ce7ce](https://github.com/gumnut-ai/photos-sdk-python/commit/64ce7ce471bbb461c79275a77b58231fa8f36883))
* **readme:** update badges ([f541b7b](https://github.com/gumnut-ai/photos-sdk-python/commit/f541b7ba8f030bfa19fad00c02d23b3ac0d39fd5))
* **tests:** add tests for httpx client instantiation & proxies ([585f435](https://github.com/gumnut-ai/photos-sdk-python/commit/585f4359186e17b8eb003f5114635d66ff7c4495))


### Documentation

* **client:** fix httpx.Timeout documentation reference ([5dcfcf4](https://github.com/gumnut-ai/photos-sdk-python/commit/5dcfcf417cab51e7e1df872ac9025558e9ec8243))

## 0.5.1 (2025-06-13)

Full Changelog: [v0.5.0...v0.5.1](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.5.0...v0.5.1)

### Bug Fixes

* **client:** correctly parse binary response | stream ([8b9eec2](https://github.com/gumnut-ai/photos-sdk-python/commit/8b9eec2eb0329c4ffea7e8cc3dd1301f14d0cadd))


### Chores

* **tests:** run tests in parallel ([34b8834](https://github.com/gumnut-ai/photos-sdk-python/commit/34b88342b2ad40f044576c4ac767dc078b4372a6))

## 0.5.0 (2025-06-12)

Full Changelog: [v0.4.0...v0.5.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.4.0...v0.5.0)

### Features

* **api:** api update ([1c73120](https://github.com/gumnut-ai/photos-sdk-python/commit/1c73120d6b2b23b3640d567d7d9b0298b701c9a6))

## 0.4.0 (2025-06-04)

Full Changelog: [v0.3.0...v0.4.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.3.0...v0.4.0)

### Features

* **api:** api update ([530fc7c](https://github.com/gumnut-ai/photos-sdk-python/commit/530fc7c32698e0ddb91ec3087bc63ce6fd883a45))

## 0.3.0 (2025-06-04)

Full Changelog: [v0.2.0...v0.3.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.2.0...v0.3.0)

### Features

* **api:** api update ([2888744](https://github.com/gumnut-ai/photos-sdk-python/commit/2888744854ce8104f775eb67a61eed544bfa2871))

## 0.2.0 (2025-06-03)

Full Changelog: [v0.1.0...v0.2.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.1.0...v0.2.0)

### Features

* **api:** rename photos to gumnut ([669a287](https://github.com/gumnut-ai/photos-sdk-python/commit/669a28766d765b4d80ea02f7b73b6b7d67b05f35))


### Chores

* **internal:** version bump ([94dbbce](https://github.com/gumnut-ai/photos-sdk-python/commit/94dbbcee870de7c878a19672ca1b32c2312c407a))

## 0.1.0 (2025-06-03)

Full Changelog: [v0.1.0-alpha.11...v0.1.0](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.1.0-alpha.11...v0.1.0)

### Features

* **api:** api update ([48437c1](https://github.com/gumnut-ai/photos-sdk-python/commit/48437c165a48470553384842ccfa8b2661c25bc7))
* **api:** api update ([3f04eda](https://github.com/gumnut-ai/photos-sdk-python/commit/3f04edaeae3eee9076f94c704c457932d18f1e2c))


### Chores

* update SDK settings ([694f0d6](https://github.com/gumnut-ai/photos-sdk-python/commit/694f0d657f6700a7e76e0b9d87e206fb1fa4d0fc))

## 0.1.0-alpha.11 (2025-06-03)

Full Changelog: [v0.1.0-alpha.10...v0.1.0-alpha.11](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.1.0-alpha.10...v0.1.0-alpha.11)

### Features

* **api:** update via SDK Studio ([8a22719](https://github.com/gumnut-ai/photos-sdk-python/commit/8a22719cc1acb6419c698e4390f6e6f2faa0b50b))
* **client:** add follow_redirects request option ([263365e](https://github.com/gumnut-ai/photos-sdk-python/commit/263365efcca0d2e15cfb53e7dd2a1ce910bb3002))


### Chores

* **docs:** remove reference to rye shell ([f339c41](https://github.com/gumnut-ai/photos-sdk-python/commit/f339c4153747f3abc8fdac58546ebd4b979b8b26))

## 0.1.0-alpha.10 (2025-06-02)

Full Changelog: [v0.1.0-alpha.9...v0.1.0-alpha.10](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.1.0-alpha.9...v0.1.0-alpha.10)

### Features

* **api:** update via SDK Studio ([95b3bbd](https://github.com/gumnut-ai/photos-sdk-python/commit/95b3bbd0a3b4537ee9f7014093dc12134c33e3c9))

## 0.1.0-alpha.9 (2025-05-22)

Full Changelog: [v0.1.0-alpha.8...v0.1.0-alpha.9](https://github.com/gumnut-ai/photos-sdk-python/compare/v0.1.0-alpha.8...v0.1.0-alpha.9)

### Chores

* **docs:** grammar improvements ([f555d84](https://github.com/gumnut-ai/photos-sdk-python/commit/f555d8424ca9b0def31857d80df57ed73aeb4f0d))

## 0.1.0-alpha.8 (2025-05-20)

Full Changelog: v0.1.0-alpha.7...v0.1.0-alpha.8

### Features

* **api:** update via SDK Studio ([8052ca4](https://github.com/gumnut-ai/photos-sdk-python/commit/8052ca47dd23dae3827d26d090aa59d71909fc8a))
* **api:** update via SDK Studio ([3a4d7ff](https://github.com/gumnut-ai/photos-sdk-python/commit/3a4d7ffd376406cd5797990526924253d7872c21))
* **api:** update via SDK Studio ([3b4e89a](https://github.com/gumnut-ai/photos-sdk-python/commit/3b4e89a61ff8acc921041195642b008d239b5a3f))
* **api:** update via SDK Studio ([1caab06](https://github.com/gumnut-ai/photos-sdk-python/commit/1caab0663c23a37e3c6a1a76f8a0ccbb747b74ea))
* **api:** update via SDK Studio ([2385a0f](https://github.com/gumnut-ai/photos-sdk-python/commit/2385a0f731a9b3a3f73692b0d4fedced674487ee))
* **api:** update via SDK Studio ([8a38813](https://github.com/gumnut-ai/photos-sdk-python/commit/8a388133ace3af85de252124c31daa7817076ef3))
* **api:** update via SDK Studio ([ee48fac](https://github.com/gumnut-ai/photos-sdk-python/commit/ee48fac17fd9e8e4cbcf521d4d82fdae0f906112))
* **api:** update via SDK Studio ([e0399e6](https://github.com/gumnut-ai/photos-sdk-python/commit/e0399e6d9ee1293f9cd9e9b632b837e6445da3ac))
* **api:** update via SDK Studio ([cbef09d](https://github.com/gumnut-ai/photos-sdk-python/commit/cbef09d50e01ee8cd4e177b0f17d9f1c5a50cbf5))
* **api:** update via SDK Studio ([9b968d0](https://github.com/gumnut-ai/photos-sdk-python/commit/9b968d0a3fdc75b403d16ad129c38dcf73d5d68c))
* **api:** update via SDK Studio ([44c9533](https://github.com/gumnut-ai/photos-sdk-python/commit/44c9533209ed632b1e888d79db6fd2f440660a8c))
* **api:** update via SDK Studio ([820dfd8](https://github.com/gumnut-ai/photos-sdk-python/commit/820dfd8d1638edf9d64ee00f19249544edcecea3))
* **api:** update via SDK Studio ([7083410](https://github.com/gumnut-ai/photos-sdk-python/commit/70834109b49a0722dab768e607a5b0eb5840f1da))
* **api:** update via SDK Studio ([434f38e](https://github.com/gumnut-ai/photos-sdk-python/commit/434f38ee2f9986247801bc9d65e116d349363edb))
* **api:** update via SDK Studio ([5ffad90](https://github.com/gumnut-ai/photos-sdk-python/commit/5ffad90259cbce782cdaf5fe0a29f0a445eadf9b))
* **api:** update via SDK Studio ([8e68ede](https://github.com/gumnut-ai/photos-sdk-python/commit/8e68ede8121503b0adcc5b436723b9794bde6576))


### Bug Fixes

* **package:** support direct resource imports ([428974a](https://github.com/gumnut-ai/photos-sdk-python/commit/428974a32614f68a78f7e5d1c6a8cc11c1530276))
* **pydantic v1:** more robust ModelField.annotation check ([c686197](https://github.com/gumnut-ai/photos-sdk-python/commit/c6861977084b1ba98dfa3a8277e99a47612e3906))


### Chores

* broadly detect json family of content-type headers ([570cbd7](https://github.com/gumnut-ai/photos-sdk-python/commit/570cbd7134c22f24aadc2a74c4a40d94e713f96a))
* **ci:** add timeout thresholds for CI jobs ([973eb05](https://github.com/gumnut-ai/photos-sdk-python/commit/973eb05fb19a0ff7debe07bb7485f5b764343498))
* **ci:** fix installation instructions ([80e2b01](https://github.com/gumnut-ai/photos-sdk-python/commit/80e2b0124a8b15b7fa115a80e945fcb5136214d2))
* **ci:** only use depot for staging repos ([6476f37](https://github.com/gumnut-ai/photos-sdk-python/commit/6476f3778aed36e550371cc1c8ae63e97ace6d92))
* **ci:** upload sdks to package manager ([4cbcd42](https://github.com/gumnut-ai/photos-sdk-python/commit/4cbcd4277b2e63ed9e9d024d02fe0431f1642114))
* configure new SDK language ([45d278d](https://github.com/gumnut-ai/photos-sdk-python/commit/45d278d3c11beac8dbddb3bac66fa32cc0c1d5a3))
* **internal:** avoid errors for isinstance checks on proxies ([a2b0af8](https://github.com/gumnut-ai/photos-sdk-python/commit/a2b0af8028f70d9b5446494e98a7c220d9ca4146))
* **internal:** codegen related update ([1d57e93](https://github.com/gumnut-ai/photos-sdk-python/commit/1d57e931f8a80e692fdbbfb24839fb0e2f6280c3))
* **internal:** codegen related update ([4710442](https://github.com/gumnut-ai/photos-sdk-python/commit/4710442192affa25770d1759ced6168a7ea2688d))
* **internal:** codegen related update ([cb2ccaa](https://github.com/gumnut-ai/photos-sdk-python/commit/cb2ccaafa40f68ff7282c9f385aa1980b73b64ec))
* **internal:** fix list file params ([16a52f6](https://github.com/gumnut-ai/photos-sdk-python/commit/16a52f69c5f8a690e488863f7850b5337ffbb4a2))
* **internal:** import reformatting ([17cae20](https://github.com/gumnut-ai/photos-sdk-python/commit/17cae20dfe5c2cad02003566a408622fcc48bb56))
* **internal:** refactor retries to not use recursion ([c728fb1](https://github.com/gumnut-ai/photos-sdk-python/commit/c728fb18ef54d842092f1900a399b56731ca6e5e))
* update SDK settings ([3744e63](https://github.com/gumnut-ai/photos-sdk-python/commit/3744e636b28411642a956227f519fdfa019768a8))
* update SDK settings ([da64164](https://github.com/gumnut-ai/photos-sdk-python/commit/da641644597a70464df53b4d7953049c20a15948))

## 0.1.0-alpha.7 (2025-05-14)

Full Changelog: v0.1.0-alpha.6...v0.1.0-alpha.7

### Features

* **api:** update via SDK Studio (435627c)
* **api:** update via SDK Studio (c7d90fa)

## 0.1.0-alpha.6 (2025-05-13)

Full Changelog: v0.1.0-alpha.5...v0.1.0-alpha.6

### Features

* **api:** update via SDK Studio (25ba592)
* **api:** update via SDK Studio (f024647)

## 0.1.0-alpha.5 (2025-05-12)

Full Changelog: v0.1.0-alpha.4...v0.1.0-alpha.5

### Features

* **api:** update via SDK Studio ([8a38813](https://github.com/gumnut-ai/photos-sdk-python/commit/8a388133ace3af85de252124c31daa7817076ef3))


### Bug Fixes

* **package:** support direct resource imports ([428974a](https://github.com/gumnut-ai/photos-sdk-python/commit/428974a32614f68a78f7e5d1c6a8cc11c1530276))


### Chores

* **internal:** avoid errors for isinstance checks on proxies ([a2b0af8](https://github.com/gumnut-ai/photos-sdk-python/commit/a2b0af8028f70d9b5446494e98a7c220d9ca4146))

## 0.1.0-alpha.4 (2025-05-01)

Full Changelog: v0.1.0-alpha.3...v0.1.0-alpha.4

### Features

* **api:** update via SDK Studio ([ee48fac](https://github.com/gumnut-ai/photos-sdk-python/commit/ee48fac17fd9e8e4cbcf521d4d82fdae0f906112))
* **api:** update via SDK Studio ([e0399e6](https://github.com/gumnut-ai/photos-sdk-python/commit/e0399e6d9ee1293f9cd9e9b632b837e6445da3ac))

## 0.1.0-alpha.3 (2025-05-01)

Full Changelog: v0.1.0-alpha.2...v0.1.0-alpha.3

### Features

* **api:** update via SDK Studio (5cb5033)


### Chores

* configure new SDK language (0ae5a58)

## 0.1.0-alpha.2 (2025-04-29)

Full Changelog: v0.1.0-alpha.1...v0.1.0-alpha.2

### Features

* **api:** update via SDK Studio ([9b968d0](https://github.com/gumnut-ai/photos-sdk-python/commit/9b968d0a3fdc75b403d16ad129c38dcf73d5d68c))
* **api:** update via SDK Studio ([44c9533](https://github.com/gumnut-ai/photos-sdk-python/commit/44c9533209ed632b1e888d79db6fd2f440660a8c))

## 0.1.0-alpha.1 (2025-04-25)

Full Changelog: v0.0.1-alpha.0...v0.1.0-alpha.1

### Features

* **api:** update via SDK Studio ([820dfd8](https://github.com/gumnut-ai/photos-sdk-python/commit/820dfd8d1638edf9d64ee00f19249544edcecea3))
* **api:** update via SDK Studio ([7083410](https://github.com/gumnut-ai/photos-sdk-python/commit/70834109b49a0722dab768e607a5b0eb5840f1da))
* **api:** update via SDK Studio ([434f38e](https://github.com/gumnut-ai/photos-sdk-python/commit/434f38ee2f9986247801bc9d65e116d349363edb))
* **api:** update via SDK Studio ([5ffad90](https://github.com/gumnut-ai/photos-sdk-python/commit/5ffad90259cbce782cdaf5fe0a29f0a445eadf9b))
* **api:** update via SDK Studio ([8e68ede](https://github.com/gumnut-ai/photos-sdk-python/commit/8e68ede8121503b0adcc5b436723b9794bde6576))


### Bug Fixes

* **pydantic v1:** more robust ModelField.annotation check ([c686197](https://github.com/gumnut-ai/photos-sdk-python/commit/c6861977084b1ba98dfa3a8277e99a47612e3906))


### Chores

* broadly detect json family of content-type headers ([570cbd7](https://github.com/gumnut-ai/photos-sdk-python/commit/570cbd7134c22f24aadc2a74c4a40d94e713f96a))
* **ci:** add timeout thresholds for CI jobs ([973eb05](https://github.com/gumnut-ai/photos-sdk-python/commit/973eb05fb19a0ff7debe07bb7485f5b764343498))
* **ci:** only use depot for staging repos ([6476f37](https://github.com/gumnut-ai/photos-sdk-python/commit/6476f3778aed36e550371cc1c8ae63e97ace6d92))
* **internal:** codegen related update ([4710442](https://github.com/gumnut-ai/photos-sdk-python/commit/4710442192affa25770d1759ced6168a7ea2688d))
* **internal:** codegen related update ([cb2ccaa](https://github.com/gumnut-ai/photos-sdk-python/commit/cb2ccaafa40f68ff7282c9f385aa1980b73b64ec))
* **internal:** fix list file params ([16a52f6](https://github.com/gumnut-ai/photos-sdk-python/commit/16a52f69c5f8a690e488863f7850b5337ffbb4a2))
* **internal:** import reformatting ([17cae20](https://github.com/gumnut-ai/photos-sdk-python/commit/17cae20dfe5c2cad02003566a408622fcc48bb56))
* **internal:** refactor retries to not use recursion ([c728fb1](https://github.com/gumnut-ai/photos-sdk-python/commit/c728fb18ef54d842092f1900a399b56731ca6e5e))
