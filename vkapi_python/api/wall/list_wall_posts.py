from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.wall_posts_response import WallPostsResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    owner_id: int | Unset = UNSET,
    domain: str | Unset = UNSET,
    posts: list[str] | Unset = UNSET,
    q: str | Unset = UNSET,
    owners_only: bool | Unset = UNSET,
    filter_: str | Unset = UNSET,
    offset: int | Unset = UNSET,
    count: int | Unset = UNSET,
    extended: bool | Unset = False,
    fields: list[str] | Unset = UNSET,
    copy_history_depth: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["ownerId"] = owner_id

    params["domain"] = domain

    json_posts: list[str] | Unset = UNSET
    if not isinstance(posts, Unset):
        json_posts = posts

    params["posts"] = json_posts

    params["q"] = q

    params["ownersOnly"] = owners_only

    params["filter"] = filter_

    params["offset"] = offset

    params["count"] = count

    params["extended"] = extended

    json_fields: list[str] | Unset = UNSET
    if not isinstance(fields, Unset):
        json_fields = fields

    params["fields"] = json_fields

    params["copyHistoryDepth"] = copy_history_depth

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/wall/posts",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | WallPostsResponse | None:
    if response.status_code == 200:
        response_200 = WallPostsResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = ErrorResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 409:
        response_409 = ErrorResponse.from_dict(response.json())

        return response_409

    if response.status_code == 422:
        response_422 = ErrorResponse.from_dict(response.json())

        return response_422

    if response.status_code == 429:
        response_429 = ErrorResponse.from_dict(response.json())

        return response_429

    if response.status_code == 502:
        response_502 = ErrorResponse.from_dict(response.json())

        return response_502

    if response.status_code == 503:
        response_503 = ErrorResponse.from_dict(response.json())

        return response_503

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorResponse | WallPostsResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    owner_id: int | Unset = UNSET,
    domain: str | Unset = UNSET,
    posts: list[str] | Unset = UNSET,
    q: str | Unset = UNSET,
    owners_only: bool | Unset = UNSET,
    filter_: str | Unset = UNSET,
    offset: int | Unset = UNSET,
    count: int | Unset = UNSET,
    extended: bool | Unset = False,
    fields: list[str] | Unset = UNSET,
    copy_history_depth: int | Unset = UNSET,
) -> Response[ErrorResponse | WallPostsResponse]:
    """A wall's posts, posts by id, or a search on a wall

     One VK call (2.7.0), by what is asked: with `posts`, up to 100 posts by
    id (`wall.getById`); with `q`, a search on the wall (`wall.search`);
    else a page of the wall (`wall.get`, `filter` as VK takes it). The wall
    is `ownerId` or `domain` (not both: VK would take `domain` without a
    word), the page's by default. Each post has the gateway's fields and
    `vk`, VK's object as VK wrote it; `profiles` and `groups` with
    `extended` or `fields` (`[]` when VK gave none). `total` only on a
    wall (a search's count is no total); `missing` always by id, and only
    then. An empty `ownerId`, `domain` or `q` is as not given, and with
    `posts` an empty `copyHistoryDepth`; `posts` given at all, even
    empty, asks by id. VK's quotas (its docs): `wall.get` 5000
    calls a day, `wall.search` 1000; its 29 then pauses the page. 100
    posts are 0.5 to 0.9 MB and took VK 3 to 24 s; a search of 5 posts
    took 8.2 to 9.5 s, of 20 posts 3.2 s (VK's time does not follow the
    count). Within 20 s plus 250 ms a post asked (`count`, or the ids of
    `posts`; 100: 45 s), whichever of the three. A deleted post reads
    with `isDeleted` true and an empty `postType`.

    Args:
        owner_id (int | Unset):  Example: -210132800.
        domain (str | Unset):  Example: apiclub.
        posts (list[str] | Unset):  Example: ['-210132800_39'].
        q (str | Unset):
        owners_only (bool | Unset):
        filter_ (str | Unset):  Example: postponed.
        offset (int | Unset):
        count (int | Unset):
        extended (bool | Unset):  Default: False.
        fields (list[str] | Unset):  Example: ['photo_100'].
        copy_history_depth (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | WallPostsResponse]
    """

    kwargs = _get_kwargs(
        owner_id=owner_id,
        domain=domain,
        posts=posts,
        q=q,
        owners_only=owners_only,
        filter_=filter_,
        offset=offset,
        count=count,
        extended=extended,
        fields=fields,
        copy_history_depth=copy_history_depth,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    owner_id: int | Unset = UNSET,
    domain: str | Unset = UNSET,
    posts: list[str] | Unset = UNSET,
    q: str | Unset = UNSET,
    owners_only: bool | Unset = UNSET,
    filter_: str | Unset = UNSET,
    offset: int | Unset = UNSET,
    count: int | Unset = UNSET,
    extended: bool | Unset = False,
    fields: list[str] | Unset = UNSET,
    copy_history_depth: int | Unset = UNSET,
) -> ErrorResponse | WallPostsResponse | None:
    """A wall's posts, posts by id, or a search on a wall

     One VK call (2.7.0), by what is asked: with `posts`, up to 100 posts by
    id (`wall.getById`); with `q`, a search on the wall (`wall.search`);
    else a page of the wall (`wall.get`, `filter` as VK takes it). The wall
    is `ownerId` or `domain` (not both: VK would take `domain` without a
    word), the page's by default. Each post has the gateway's fields and
    `vk`, VK's object as VK wrote it; `profiles` and `groups` with
    `extended` or `fields` (`[]` when VK gave none). `total` only on a
    wall (a search's count is no total); `missing` always by id, and only
    then. An empty `ownerId`, `domain` or `q` is as not given, and with
    `posts` an empty `copyHistoryDepth`; `posts` given at all, even
    empty, asks by id. VK's quotas (its docs): `wall.get` 5000
    calls a day, `wall.search` 1000; its 29 then pauses the page. 100
    posts are 0.5 to 0.9 MB and took VK 3 to 24 s; a search of 5 posts
    took 8.2 to 9.5 s, of 20 posts 3.2 s (VK's time does not follow the
    count). Within 20 s plus 250 ms a post asked (`count`, or the ids of
    `posts`; 100: 45 s), whichever of the three. A deleted post reads
    with `isDeleted` true and an empty `postType`.

    Args:
        owner_id (int | Unset):  Example: -210132800.
        domain (str | Unset):  Example: apiclub.
        posts (list[str] | Unset):  Example: ['-210132800_39'].
        q (str | Unset):
        owners_only (bool | Unset):
        filter_ (str | Unset):  Example: postponed.
        offset (int | Unset):
        count (int | Unset):
        extended (bool | Unset):  Default: False.
        fields (list[str] | Unset):  Example: ['photo_100'].
        copy_history_depth (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | WallPostsResponse
    """

    return sync_detailed(
        client=client,
        owner_id=owner_id,
        domain=domain,
        posts=posts,
        q=q,
        owners_only=owners_only,
        filter_=filter_,
        offset=offset,
        count=count,
        extended=extended,
        fields=fields,
        copy_history_depth=copy_history_depth,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    owner_id: int | Unset = UNSET,
    domain: str | Unset = UNSET,
    posts: list[str] | Unset = UNSET,
    q: str | Unset = UNSET,
    owners_only: bool | Unset = UNSET,
    filter_: str | Unset = UNSET,
    offset: int | Unset = UNSET,
    count: int | Unset = UNSET,
    extended: bool | Unset = False,
    fields: list[str] | Unset = UNSET,
    copy_history_depth: int | Unset = UNSET,
) -> Response[ErrorResponse | WallPostsResponse]:
    """A wall's posts, posts by id, or a search on a wall

     One VK call (2.7.0), by what is asked: with `posts`, up to 100 posts by
    id (`wall.getById`); with `q`, a search on the wall (`wall.search`);
    else a page of the wall (`wall.get`, `filter` as VK takes it). The wall
    is `ownerId` or `domain` (not both: VK would take `domain` without a
    word), the page's by default. Each post has the gateway's fields and
    `vk`, VK's object as VK wrote it; `profiles` and `groups` with
    `extended` or `fields` (`[]` when VK gave none). `total` only on a
    wall (a search's count is no total); `missing` always by id, and only
    then. An empty `ownerId`, `domain` or `q` is as not given, and with
    `posts` an empty `copyHistoryDepth`; `posts` given at all, even
    empty, asks by id. VK's quotas (its docs): `wall.get` 5000
    calls a day, `wall.search` 1000; its 29 then pauses the page. 100
    posts are 0.5 to 0.9 MB and took VK 3 to 24 s; a search of 5 posts
    took 8.2 to 9.5 s, of 20 posts 3.2 s (VK's time does not follow the
    count). Within 20 s plus 250 ms a post asked (`count`, or the ids of
    `posts`; 100: 45 s), whichever of the three. A deleted post reads
    with `isDeleted` true and an empty `postType`.

    Args:
        owner_id (int | Unset):  Example: -210132800.
        domain (str | Unset):  Example: apiclub.
        posts (list[str] | Unset):  Example: ['-210132800_39'].
        q (str | Unset):
        owners_only (bool | Unset):
        filter_ (str | Unset):  Example: postponed.
        offset (int | Unset):
        count (int | Unset):
        extended (bool | Unset):  Default: False.
        fields (list[str] | Unset):  Example: ['photo_100'].
        copy_history_depth (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | WallPostsResponse]
    """

    kwargs = _get_kwargs(
        owner_id=owner_id,
        domain=domain,
        posts=posts,
        q=q,
        owners_only=owners_only,
        filter_=filter_,
        offset=offset,
        count=count,
        extended=extended,
        fields=fields,
        copy_history_depth=copy_history_depth,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    owner_id: int | Unset = UNSET,
    domain: str | Unset = UNSET,
    posts: list[str] | Unset = UNSET,
    q: str | Unset = UNSET,
    owners_only: bool | Unset = UNSET,
    filter_: str | Unset = UNSET,
    offset: int | Unset = UNSET,
    count: int | Unset = UNSET,
    extended: bool | Unset = False,
    fields: list[str] | Unset = UNSET,
    copy_history_depth: int | Unset = UNSET,
) -> ErrorResponse | WallPostsResponse | None:
    """A wall's posts, posts by id, or a search on a wall

     One VK call (2.7.0), by what is asked: with `posts`, up to 100 posts by
    id (`wall.getById`); with `q`, a search on the wall (`wall.search`);
    else a page of the wall (`wall.get`, `filter` as VK takes it). The wall
    is `ownerId` or `domain` (not both: VK would take `domain` without a
    word), the page's by default. Each post has the gateway's fields and
    `vk`, VK's object as VK wrote it; `profiles` and `groups` with
    `extended` or `fields` (`[]` when VK gave none). `total` only on a
    wall (a search's count is no total); `missing` always by id, and only
    then. An empty `ownerId`, `domain` or `q` is as not given, and with
    `posts` an empty `copyHistoryDepth`; `posts` given at all, even
    empty, asks by id. VK's quotas (its docs): `wall.get` 5000
    calls a day, `wall.search` 1000; its 29 then pauses the page. 100
    posts are 0.5 to 0.9 MB and took VK 3 to 24 s; a search of 5 posts
    took 8.2 to 9.5 s, of 20 posts 3.2 s (VK's time does not follow the
    count). Within 20 s plus 250 ms a post asked (`count`, or the ids of
    `posts`; 100: 45 s), whichever of the three. A deleted post reads
    with `isDeleted` true and an empty `postType`.

    Args:
        owner_id (int | Unset):  Example: -210132800.
        domain (str | Unset):  Example: apiclub.
        posts (list[str] | Unset):  Example: ['-210132800_39'].
        q (str | Unset):
        owners_only (bool | Unset):
        filter_ (str | Unset):  Example: postponed.
        offset (int | Unset):
        count (int | Unset):
        extended (bool | Unset):  Default: False.
        fields (list[str] | Unset):  Example: ['photo_100'].
        copy_history_depth (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | WallPostsResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            owner_id=owner_id,
            domain=domain,
            posts=posts,
            q=q,
            owners_only=owners_only,
            filter_=filter_,
            offset=offset,
            count=count,
            extended=extended,
            fields=fields,
            copy_history_depth=copy_history_depth,
        )
    ).parsed
