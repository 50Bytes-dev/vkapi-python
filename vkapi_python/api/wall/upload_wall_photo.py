from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.wall_photo_upload_body import WallPhotoUploadBody
from ...models.wall_photo_upload_form import WallPhotoUploadForm
from ...models.wall_photo_upload_response import WallPhotoUploadResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: WallPhotoUploadBody | WallPhotoUploadForm | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/wall/photo",
    }

    if isinstance(body, WallPhotoUploadBody):
        _kwargs["json"] = body.to_dict()

        headers["Content-Type"] = "application/json"
    if isinstance(body, WallPhotoUploadForm):
        _kwargs["files"] = body.to_multipart()

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | WallPhotoUploadResponse | None:
    if response.status_code == 200:
        response_200 = WallPhotoUploadResponse.from_dict(response.json())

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

    if response.status_code == 413:
        response_413 = ErrorResponse.from_dict(response.json())

        return response_413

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
) -> Response[ErrorResponse | WallPhotoUploadResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: WallPhotoUploadBody | WallPhotoUploadForm | Unset = UNSET,
) -> Response[ErrorResponse | WallPhotoUploadResponse]:
    """Upload a photo for a wall post

     Makes a VK photo of an image for a post on the page's wall or a
    community's (2.7.0) and answers its `attachment`, which
    `POST /wall/post` takes. The image comes and is made as on
    `POST /media/photo` (`url`, `data` or a multipart file; a JPEG of at
    most 2560 px); `ownerId`, `caption` (at most 2048 characters) and
    `lat`/`long` go beside it, as text fields in a multipart body.
    `photos.getWallUploadServer` (`group_id` for a community's wall), the
    file posted, `photos.saveWallPhoto` (`group_id`, or `user_id` for a
    positive `ownerId`); a failed upload is made again as on
    `POST /media/photo`, up to 5 uploads, but a save that may have
    reached VK (no answer, VK's 1, 10, 13, 995) is not repeated.

    The attachment carries the photo's `access_key`: an unposted wall
    photo answers VK only with it, even to its owner. The photo is the
    page's (album -14) also for a community's wall; posted there, VK makes
    a new photo of the community, with another id. A message photo of
    `POST /media/photo` would be dropped from a post without a word.
    Counted in `pagePhotos.uploads`; a send does not ask VK for the photo
    for 24 h. About 45 s, as `POST /media/photo`.

    Args:
        body (WallPhotoUploadBody): Exactly one of `url` and `data`, as on `POST /media/photo`.
        body (WallPhotoUploadForm):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | WallPhotoUploadResponse]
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
    body: WallPhotoUploadBody | WallPhotoUploadForm | Unset = UNSET,
) -> ErrorResponse | WallPhotoUploadResponse | None:
    """Upload a photo for a wall post

     Makes a VK photo of an image for a post on the page's wall or a
    community's (2.7.0) and answers its `attachment`, which
    `POST /wall/post` takes. The image comes and is made as on
    `POST /media/photo` (`url`, `data` or a multipart file; a JPEG of at
    most 2560 px); `ownerId`, `caption` (at most 2048 characters) and
    `lat`/`long` go beside it, as text fields in a multipart body.
    `photos.getWallUploadServer` (`group_id` for a community's wall), the
    file posted, `photos.saveWallPhoto` (`group_id`, or `user_id` for a
    positive `ownerId`); a failed upload is made again as on
    `POST /media/photo`, up to 5 uploads, but a save that may have
    reached VK (no answer, VK's 1, 10, 13, 995) is not repeated.

    The attachment carries the photo's `access_key`: an unposted wall
    photo answers VK only with it, even to its owner. The photo is the
    page's (album -14) also for a community's wall; posted there, VK makes
    a new photo of the community, with another id. A message photo of
    `POST /media/photo` would be dropped from a post without a word.
    Counted in `pagePhotos.uploads`; a send does not ask VK for the photo
    for 24 h. About 45 s, as `POST /media/photo`.

    Args:
        body (WallPhotoUploadBody): Exactly one of `url` and `data`, as on `POST /media/photo`.
        body (WallPhotoUploadForm):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | WallPhotoUploadResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: WallPhotoUploadBody | WallPhotoUploadForm | Unset = UNSET,
) -> Response[ErrorResponse | WallPhotoUploadResponse]:
    """Upload a photo for a wall post

     Makes a VK photo of an image for a post on the page's wall or a
    community's (2.7.0) and answers its `attachment`, which
    `POST /wall/post` takes. The image comes and is made as on
    `POST /media/photo` (`url`, `data` or a multipart file; a JPEG of at
    most 2560 px); `ownerId`, `caption` (at most 2048 characters) and
    `lat`/`long` go beside it, as text fields in a multipart body.
    `photos.getWallUploadServer` (`group_id` for a community's wall), the
    file posted, `photos.saveWallPhoto` (`group_id`, or `user_id` for a
    positive `ownerId`); a failed upload is made again as on
    `POST /media/photo`, up to 5 uploads, but a save that may have
    reached VK (no answer, VK's 1, 10, 13, 995) is not repeated.

    The attachment carries the photo's `access_key`: an unposted wall
    photo answers VK only with it, even to its owner. The photo is the
    page's (album -14) also for a community's wall; posted there, VK makes
    a new photo of the community, with another id. A message photo of
    `POST /media/photo` would be dropped from a post without a word.
    Counted in `pagePhotos.uploads`; a send does not ask VK for the photo
    for 24 h. About 45 s, as `POST /media/photo`.

    Args:
        body (WallPhotoUploadBody): Exactly one of `url` and `data`, as on `POST /media/photo`.
        body (WallPhotoUploadForm):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | WallPhotoUploadResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: WallPhotoUploadBody | WallPhotoUploadForm | Unset = UNSET,
) -> ErrorResponse | WallPhotoUploadResponse | None:
    """Upload a photo for a wall post

     Makes a VK photo of an image for a post on the page's wall or a
    community's (2.7.0) and answers its `attachment`, which
    `POST /wall/post` takes. The image comes and is made as on
    `POST /media/photo` (`url`, `data` or a multipart file; a JPEG of at
    most 2560 px); `ownerId`, `caption` (at most 2048 characters) and
    `lat`/`long` go beside it, as text fields in a multipart body.
    `photos.getWallUploadServer` (`group_id` for a community's wall), the
    file posted, `photos.saveWallPhoto` (`group_id`, or `user_id` for a
    positive `ownerId`); a failed upload is made again as on
    `POST /media/photo`, up to 5 uploads, but a save that may have
    reached VK (no answer, VK's 1, 10, 13, 995) is not repeated.

    The attachment carries the photo's `access_key`: an unposted wall
    photo answers VK only with it, even to its owner. The photo is the
    page's (album -14) also for a community's wall; posted there, VK makes
    a new photo of the community, with another id. A message photo of
    `POST /media/photo` would be dropped from a post without a word.
    Counted in `pagePhotos.uploads`; a send does not ask VK for the photo
    for 24 h. About 45 s, as `POST /media/photo`.

    Args:
        body (WallPhotoUploadBody): Exactly one of `url` and `data`, as on `POST /media/photo`.
        body (WallPhotoUploadForm):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | WallPhotoUploadResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
