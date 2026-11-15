from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.channel_list_response import ChannelListResponse
from ...models.error_response import ErrorResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    filter_: str | Unset = UNSET,
    count: int | Unset = 20,
    after_id: int | Unset = UNSET,
    after_sort_id: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["filter"] = filter_

    params["count"] = count

    params["afterId"] = after_id

    params["afterSortId"] = after_sort_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/channel/list",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ChannelListResponse | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = ChannelListResponse.from_dict(response.json())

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

    if response.status_code == 404:
        response_404 = ErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = ErrorResponse.from_dict(response.json())

        return response_409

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
) -> Response[ChannelListResponse | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    filter_: str | Unset = UNSET,
    count: int | Unset = 20,
    after_id: int | Unset = UNSET,
    after_sort_id: int | Unset = UNSET,
) -> Response[ChannelListResponse | ErrorResponse]:
    """The page's channels

     The page's VK channels (2.6.0; `channels.get`): its own (`personal_channel`),
    those of the communities it manages and those it reads
    (`community_channel`), in VK's order, each with the `chatId` a send
    takes. A channel is no conversation: `GET /chat/list` does not hold
    it. The list goes by a cursor: a full page gives `next`, the
    `afterId` and `afterSortId` of the page after it. VK shows channels
    only to its current apps: with the VK Messenger Desktop app
    (`VKAPI_CLIENT_ID` 51453752) the list is empty; the VK Android app
    (2274003), the gateway's app since 2.6.0, gets them. One VK call.
    Within 8 s.

    Args:
        filter_ (str | Unset):  Example: editor.
        count (int | Unset):  Default: 20.
        after_id (int | Unset):  Example: -243232756.
        after_sort_id (int | Unset):  Example: 1794509236.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChannelListResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        filter_=filter_,
        count=count,
        after_id=after_id,
        after_sort_id=after_sort_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    filter_: str | Unset = UNSET,
    count: int | Unset = 20,
    after_id: int | Unset = UNSET,
    after_sort_id: int | Unset = UNSET,
) -> ChannelListResponse | ErrorResponse | None:
    """The page's channels

     The page's VK channels (2.6.0; `channels.get`): its own (`personal_channel`),
    those of the communities it manages and those it reads
    (`community_channel`), in VK's order, each with the `chatId` a send
    takes. A channel is no conversation: `GET /chat/list` does not hold
    it. The list goes by a cursor: a full page gives `next`, the
    `afterId` and `afterSortId` of the page after it. VK shows channels
    only to its current apps: with the VK Messenger Desktop app
    (`VKAPI_CLIENT_ID` 51453752) the list is empty; the VK Android app
    (2274003), the gateway's app since 2.6.0, gets them. One VK call.
    Within 8 s.

    Args:
        filter_ (str | Unset):  Example: editor.
        count (int | Unset):  Default: 20.
        after_id (int | Unset):  Example: -243232756.
        after_sort_id (int | Unset):  Example: 1794509236.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChannelListResponse | ErrorResponse
    """

    return sync_detailed(
        client=client,
        filter_=filter_,
        count=count,
        after_id=after_id,
        after_sort_id=after_sort_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    filter_: str | Unset = UNSET,
    count: int | Unset = 20,
    after_id: int | Unset = UNSET,
    after_sort_id: int | Unset = UNSET,
) -> Response[ChannelListResponse | ErrorResponse]:
    """The page's channels

     The page's VK channels (2.6.0; `channels.get`): its own (`personal_channel`),
    those of the communities it manages and those it reads
    (`community_channel`), in VK's order, each with the `chatId` a send
    takes. A channel is no conversation: `GET /chat/list` does not hold
    it. The list goes by a cursor: a full page gives `next`, the
    `afterId` and `afterSortId` of the page after it. VK shows channels
    only to its current apps: with the VK Messenger Desktop app
    (`VKAPI_CLIENT_ID` 51453752) the list is empty; the VK Android app
    (2274003), the gateway's app since 2.6.0, gets them. One VK call.
    Within 8 s.

    Args:
        filter_ (str | Unset):  Example: editor.
        count (int | Unset):  Default: 20.
        after_id (int | Unset):  Example: -243232756.
        after_sort_id (int | Unset):  Example: 1794509236.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ChannelListResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        filter_=filter_,
        count=count,
        after_id=after_id,
        after_sort_id=after_sort_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    filter_: str | Unset = UNSET,
    count: int | Unset = 20,
    after_id: int | Unset = UNSET,
    after_sort_id: int | Unset = UNSET,
) -> ChannelListResponse | ErrorResponse | None:
    """The page's channels

     The page's VK channels (2.6.0; `channels.get`): its own (`personal_channel`),
    those of the communities it manages and those it reads
    (`community_channel`), in VK's order, each with the `chatId` a send
    takes. A channel is no conversation: `GET /chat/list` does not hold
    it. The list goes by a cursor: a full page gives `next`, the
    `afterId` and `afterSortId` of the page after it. VK shows channels
    only to its current apps: with the VK Messenger Desktop app
    (`VKAPI_CLIENT_ID` 51453752) the list is empty; the VK Android app
    (2274003), the gateway's app since 2.6.0, gets them. One VK call.
    Within 8 s.

    Args:
        filter_ (str | Unset):  Example: editor.
        count (int | Unset):  Default: 20.
        after_id (int | Unset):  Example: -243232756.
        after_sort_id (int | Unset):  Example: 1794509236.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ChannelListResponse | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            filter_=filter_,
            count=count,
            after_id=after_id,
            after_sort_id=after_sort_id,
        )
    ).parsed
