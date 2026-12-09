from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.wall_delete_body import WallDeleteBody
from ...models.wall_delete_response import WallDeleteResponse
from ...types import Response


def _get_kwargs(
    *,
    body: WallDeleteBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/wall/delete",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | WallDeleteResponse | None:
    if response.status_code == 200:
        response_200 = WallDeleteResponse.from_dict(response.json())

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
) -> Response[ErrorResponse | WallDeleteResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: WallDeleteBody,
) -> Response[ErrorResponse | WallDeleteResponse]:
    """Delete wall posts

     Deletes 1 to 100 posts by id (2.7.0; `<owner_id>_<post_id>`, the owner
    not 0 nor -9223372036854775808, the post above 0), each with one
    `wall.delete`, in the order asked, a repeat once, with a status per
    post: `deleted`, `not_found` (VK's 104), `forbidden` (15, 18, 30, 203,
    703; no pause). VK answers 210 both for a post deleted already and for
    another's post, so the posts that answered 210 (or 0: VK deleted
    nothing, no second delete) are read once afterwards (`wall.getById`):
    deleted or absent is `not_found`, there and not deleted `forbidden`;
    if that read fails otherwise than by a stop signal or a pause, they
    stay `forbidden` with `checked` false. A delete not sent or whose
    answer was lost (no answer, VK's 1, 10, 13, 995) is made once more;
    then 210, 0 or 104 goes to the read, and a post it gives deleted or
    absent is `deleted` when the first may have reached VK (a 104 whose
    read fails: `not_found` with `checked` false). Any other failure
    answers the whole call, even when some posts went: a stop signal, 5
    or 37, no answer to the second delete, the page's gate, every VK error
    but 104, 210 and those of `forbidden`; the call again is harmless.

    Deleting a post leaves its photos, in the wall's album and in the
    messages they were sent with (checked live 2026-12-08);
    `POST /album/photo/delete` removes them. Within 8 s plus 700 ms a post
    asked once (100: 78 s); the read has what is left, and at least 8 s
    (100: 86 s at worst).

    Args:
        body (WallDeleteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | WallDeleteResponse]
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
    body: WallDeleteBody,
) -> ErrorResponse | WallDeleteResponse | None:
    """Delete wall posts

     Deletes 1 to 100 posts by id (2.7.0; `<owner_id>_<post_id>`, the owner
    not 0 nor -9223372036854775808, the post above 0), each with one
    `wall.delete`, in the order asked, a repeat once, with a status per
    post: `deleted`, `not_found` (VK's 104), `forbidden` (15, 18, 30, 203,
    703; no pause). VK answers 210 both for a post deleted already and for
    another's post, so the posts that answered 210 (or 0: VK deleted
    nothing, no second delete) are read once afterwards (`wall.getById`):
    deleted or absent is `not_found`, there and not deleted `forbidden`;
    if that read fails otherwise than by a stop signal or a pause, they
    stay `forbidden` with `checked` false. A delete not sent or whose
    answer was lost (no answer, VK's 1, 10, 13, 995) is made once more;
    then 210, 0 or 104 goes to the read, and a post it gives deleted or
    absent is `deleted` when the first may have reached VK (a 104 whose
    read fails: `not_found` with `checked` false). Any other failure
    answers the whole call, even when some posts went: a stop signal, 5
    or 37, no answer to the second delete, the page's gate, every VK error
    but 104, 210 and those of `forbidden`; the call again is harmless.

    Deleting a post leaves its photos, in the wall's album and in the
    messages they were sent with (checked live 2026-12-08);
    `POST /album/photo/delete` removes them. Within 8 s plus 700 ms a post
    asked once (100: 78 s); the read has what is left, and at least 8 s
    (100: 86 s at worst).

    Args:
        body (WallDeleteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | WallDeleteResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: WallDeleteBody,
) -> Response[ErrorResponse | WallDeleteResponse]:
    """Delete wall posts

     Deletes 1 to 100 posts by id (2.7.0; `<owner_id>_<post_id>`, the owner
    not 0 nor -9223372036854775808, the post above 0), each with one
    `wall.delete`, in the order asked, a repeat once, with a status per
    post: `deleted`, `not_found` (VK's 104), `forbidden` (15, 18, 30, 203,
    703; no pause). VK answers 210 both for a post deleted already and for
    another's post, so the posts that answered 210 (or 0: VK deleted
    nothing, no second delete) are read once afterwards (`wall.getById`):
    deleted or absent is `not_found`, there and not deleted `forbidden`;
    if that read fails otherwise than by a stop signal or a pause, they
    stay `forbidden` with `checked` false. A delete not sent or whose
    answer was lost (no answer, VK's 1, 10, 13, 995) is made once more;
    then 210, 0 or 104 goes to the read, and a post it gives deleted or
    absent is `deleted` when the first may have reached VK (a 104 whose
    read fails: `not_found` with `checked` false). Any other failure
    answers the whole call, even when some posts went: a stop signal, 5
    or 37, no answer to the second delete, the page's gate, every VK error
    but 104, 210 and those of `forbidden`; the call again is harmless.

    Deleting a post leaves its photos, in the wall's album and in the
    messages they were sent with (checked live 2026-12-08);
    `POST /album/photo/delete` removes them. Within 8 s plus 700 ms a post
    asked once (100: 78 s); the read has what is left, and at least 8 s
    (100: 86 s at worst).

    Args:
        body (WallDeleteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | WallDeleteResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: WallDeleteBody,
) -> ErrorResponse | WallDeleteResponse | None:
    """Delete wall posts

     Deletes 1 to 100 posts by id (2.7.0; `<owner_id>_<post_id>`, the owner
    not 0 nor -9223372036854775808, the post above 0), each with one
    `wall.delete`, in the order asked, a repeat once, with a status per
    post: `deleted`, `not_found` (VK's 104), `forbidden` (15, 18, 30, 203,
    703; no pause). VK answers 210 both for a post deleted already and for
    another's post, so the posts that answered 210 (or 0: VK deleted
    nothing, no second delete) are read once afterwards (`wall.getById`):
    deleted or absent is `not_found`, there and not deleted `forbidden`;
    if that read fails otherwise than by a stop signal or a pause, they
    stay `forbidden` with `checked` false. A delete not sent or whose
    answer was lost (no answer, VK's 1, 10, 13, 995) is made once more;
    then 210, 0 or 104 goes to the read, and a post it gives deleted or
    absent is `deleted` when the first may have reached VK (a 104 whose
    read fails: `not_found` with `checked` false). Any other failure
    answers the whole call, even when some posts went: a stop signal, 5
    or 37, no answer to the second delete, the page's gate, every VK error
    but 104, 210 and those of `forbidden`; the call again is harmless.

    Deleting a post leaves its photos, in the wall's album and in the
    messages they were sent with (checked live 2026-12-08);
    `POST /album/photo/delete` removes them. Within 8 s plus 700 ms a post
    asked once (100: 78 s); the read has what is left, and at least 8 s
    (100: 86 s at worst).

    Args:
        body (WallDeleteBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | WallDeleteResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
