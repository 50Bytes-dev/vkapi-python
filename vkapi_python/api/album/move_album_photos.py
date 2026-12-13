from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.album_photo_move_body import AlbumPhotoMoveBody
from ...models.album_photo_move_response import AlbumPhotoMoveResponse
from ...models.error_response import ErrorResponse
from ...types import Response


def _get_kwargs(
    *,
    body: AlbumPhotoMoveBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/album/photo/move",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AlbumPhotoMoveResponse | ErrorResponse | None:
    if response.status_code == 200:
        response_200 = AlbumPhotoMoveResponse.from_dict(response.json())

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
) -> Response[AlbumPhotoMoveResponse | ErrorResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: AlbumPhotoMoveBody,
) -> Response[AlbumPhotoMoveResponse | ErrorResponse]:
    r"""Move up to 100 photos into another album of their owner

     Moves up to 100 photos into the album (`photos.move`): photos of the
    album's owner, the page or a community it manages; VK moves no photo to
    another owner. All or none: with one photo deleted, not there or another
    owner's, VK answers 100 and moves nothing (checked live), and the answer is
    `422` `attachment_rejected` with every photo. VK gives the same 100 for an
    album that holds 10 000 photos: after it the gateway reads the album once
    (`photos.getAlbums`), and a full one answers `422` `album_full` with
    `upstreamCode` \"100\" (2.8.1). Each VK call has 12 s, a captcha's solving of up to 10 s included,
    within 25 s, as on `POST /album/photo`. (2.3.0)

    Args:
        body (AlbumPhotoMoveBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AlbumPhotoMoveResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: AlbumPhotoMoveBody,
) -> AlbumPhotoMoveResponse | ErrorResponse | None:
    r"""Move up to 100 photos into another album of their owner

     Moves up to 100 photos into the album (`photos.move`): photos of the
    album's owner, the page or a community it manages; VK moves no photo to
    another owner. All or none: with one photo deleted, not there or another
    owner's, VK answers 100 and moves nothing (checked live), and the answer is
    `422` `attachment_rejected` with every photo. VK gives the same 100 for an
    album that holds 10 000 photos: after it the gateway reads the album once
    (`photos.getAlbums`), and a full one answers `422` `album_full` with
    `upstreamCode` \"100\" (2.8.1). Each VK call has 12 s, a captcha's solving of up to 10 s included,
    within 25 s, as on `POST /album/photo`. (2.3.0)

    Args:
        body (AlbumPhotoMoveBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AlbumPhotoMoveResponse | ErrorResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: AlbumPhotoMoveBody,
) -> Response[AlbumPhotoMoveResponse | ErrorResponse]:
    r"""Move up to 100 photos into another album of their owner

     Moves up to 100 photos into the album (`photos.move`): photos of the
    album's owner, the page or a community it manages; VK moves no photo to
    another owner. All or none: with one photo deleted, not there or another
    owner's, VK answers 100 and moves nothing (checked live), and the answer is
    `422` `attachment_rejected` with every photo. VK gives the same 100 for an
    album that holds 10 000 photos: after it the gateway reads the album once
    (`photos.getAlbums`), and a full one answers `422` `album_full` with
    `upstreamCode` \"100\" (2.8.1). Each VK call has 12 s, a captcha's solving of up to 10 s included,
    within 25 s, as on `POST /album/photo`. (2.3.0)

    Args:
        body (AlbumPhotoMoveBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AlbumPhotoMoveResponse | ErrorResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: AlbumPhotoMoveBody,
) -> AlbumPhotoMoveResponse | ErrorResponse | None:
    r"""Move up to 100 photos into another album of their owner

     Moves up to 100 photos into the album (`photos.move`): photos of the
    album's owner, the page or a community it manages; VK moves no photo to
    another owner. All or none: with one photo deleted, not there or another
    owner's, VK answers 100 and moves nothing (checked live), and the answer is
    `422` `attachment_rejected` with every photo. VK gives the same 100 for an
    album that holds 10 000 photos: after it the gateway reads the album once
    (`photos.getAlbums`), and a full one answers `422` `album_full` with
    `upstreamCode` \"100\" (2.8.1). Each VK call has 12 s, a captcha's solving of up to 10 s included,
    within 25 s, as on `POST /album/photo`. (2.3.0)

    Args:
        body (AlbumPhotoMoveBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AlbumPhotoMoveResponse | ErrorResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
