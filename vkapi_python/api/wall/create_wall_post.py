from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_response import ErrorResponse
from ...models.wall_post_body import WallPostBody
from ...models.wall_post_response import WallPostResponse
from ...types import Response


def _get_kwargs(
    *,
    body: WallPostBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/wall/post",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorResponse | WallPostResponse | None:
    if response.status_code == 200:
        response_200 = WallPostResponse.from_dict(response.json())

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
) -> Response[ErrorResponse | WallPostResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: WallPostBody,
) -> Response[ErrorResponse | WallPostResponse]:
    r"""Post on the page's wall or a community's

     One `wall.post` (2.7.0) on the wall `ownerId`: the page's by default,
    or a community's id negated. Every VK parameter: a text, attachments
    (any VK type by its shape; at most 10 photos, videos and clips and one
    link, counted over `attachments` and `primaryAttachments`), from the
    community, signed,
    an ads post, for friends or close friends, comments closed, postponed
    (`publishDate`), a draft, primary attachments as a carousel or a grid,
    photo crops; or a postponed or suggested post published now
    (`postId`). Every field is optional, but there must be something to
    post. A post's new photos come from `POST /wall/photo`: VK drops a
    message photo of `POST /media/photo` from a post without a word, and
    refuses the whole post for a photo that is not there. A link is no
    attachment live: alone (without `linkTitle`) VK refuses the post
    (100 \"link_photo_sizing_rule. No photo given\", 422 `post_rejected`);
    with a photo the post goes, but VK moves the url into the post's text
    and attaches the photo only, with no snippet. `grid` shows on the
    post only with two or more primary photos.

    `guid` (1 to 128 bytes; left out, a fresh one) keeps one post per
    request: VK answers a second `wall.post` with the same guid with the
    first post's id and posts nothing, even for a post deleted since
    (checked live 2026-12-08). VK's guid is the author's (the page's,
    whichever account or gateway posts), not the wall's, so VK gets a guid
    derived from the caller's, bound to the account, the wall posted to
    and, when publishing by `postId`, the post: one `guid` on two walls,
    from two accounts of the page, or for a postponed post and its
    publishing makes two posts. Every answer after the checks (but a
    401) carries `guid`; a repeat of the call with it within VK's hour
    gets the first post back. A second attempt, with the same guid, goes
    only after one that was not sent or whose answer was lost (no answer,
    VK's 1, 10, 13, 995), with at least 3 s left and the page not paused
    meanwhile; never after a refusal or a stop signal. Every failure
    after the checks (a 409 before VK and a 503 without a login included;
    a 401 of an account deleted meanwhile is the bare envelope) carries
    `posted`: \"no\" (VK made nothing) or \"maybe\" (an attempt may
    have reached VK: repeat with the same `guid`); once an attempt may
    have reached VK, every failure is \"maybe\", also a refusal of the
    second. The body is at most 256 KiB.

    A postponed post gets a new id when it is published, by VK at its
    time or by `postId`, and VK names no link between the two. VK's 15
    here refuses the wall and pauses nothing, and so do 214 and VK's
    limits on posts (the owner's decisions of 2026-12-08). 25 s; the VK
    call 12 s with a captcha's solving of up to 10 s.

    Args:
        body (WallPostBody): A post (2.7.0). Every field is optional, but there must be a `text`,
            `attachments`, `primaryAttachments` or a `postId`. A switch goes to VK
            only when true, a text field only when not empty. The bounds are
            checked before VK; the body is at most 256 KiB.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | WallPostResponse]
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
    body: WallPostBody,
) -> ErrorResponse | WallPostResponse | None:
    r"""Post on the page's wall or a community's

     One `wall.post` (2.7.0) on the wall `ownerId`: the page's by default,
    or a community's id negated. Every VK parameter: a text, attachments
    (any VK type by its shape; at most 10 photos, videos and clips and one
    link, counted over `attachments` and `primaryAttachments`), from the
    community, signed,
    an ads post, for friends or close friends, comments closed, postponed
    (`publishDate`), a draft, primary attachments as a carousel or a grid,
    photo crops; or a postponed or suggested post published now
    (`postId`). Every field is optional, but there must be something to
    post. A post's new photos come from `POST /wall/photo`: VK drops a
    message photo of `POST /media/photo` from a post without a word, and
    refuses the whole post for a photo that is not there. A link is no
    attachment live: alone (without `linkTitle`) VK refuses the post
    (100 \"link_photo_sizing_rule. No photo given\", 422 `post_rejected`);
    with a photo the post goes, but VK moves the url into the post's text
    and attaches the photo only, with no snippet. `grid` shows on the
    post only with two or more primary photos.

    `guid` (1 to 128 bytes; left out, a fresh one) keeps one post per
    request: VK answers a second `wall.post` with the same guid with the
    first post's id and posts nothing, even for a post deleted since
    (checked live 2026-12-08). VK's guid is the author's (the page's,
    whichever account or gateway posts), not the wall's, so VK gets a guid
    derived from the caller's, bound to the account, the wall posted to
    and, when publishing by `postId`, the post: one `guid` on two walls,
    from two accounts of the page, or for a postponed post and its
    publishing makes two posts. Every answer after the checks (but a
    401) carries `guid`; a repeat of the call with it within VK's hour
    gets the first post back. A second attempt, with the same guid, goes
    only after one that was not sent or whose answer was lost (no answer,
    VK's 1, 10, 13, 995), with at least 3 s left and the page not paused
    meanwhile; never after a refusal or a stop signal. Every failure
    after the checks (a 409 before VK and a 503 without a login included;
    a 401 of an account deleted meanwhile is the bare envelope) carries
    `posted`: \"no\" (VK made nothing) or \"maybe\" (an attempt may
    have reached VK: repeat with the same `guid`); once an attempt may
    have reached VK, every failure is \"maybe\", also a refusal of the
    second. The body is at most 256 KiB.

    A postponed post gets a new id when it is published, by VK at its
    time or by `postId`, and VK names no link between the two. VK's 15
    here refuses the wall and pauses nothing, and so do 214 and VK's
    limits on posts (the owner's decisions of 2026-12-08). 25 s; the VK
    call 12 s with a captcha's solving of up to 10 s.

    Args:
        body (WallPostBody): A post (2.7.0). Every field is optional, but there must be a `text`,
            `attachments`, `primaryAttachments` or a `postId`. A switch goes to VK
            only when true, a text field only when not empty. The bounds are
            checked before VK; the body is at most 256 KiB.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | WallPostResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: WallPostBody,
) -> Response[ErrorResponse | WallPostResponse]:
    r"""Post on the page's wall or a community's

     One `wall.post` (2.7.0) on the wall `ownerId`: the page's by default,
    or a community's id negated. Every VK parameter: a text, attachments
    (any VK type by its shape; at most 10 photos, videos and clips and one
    link, counted over `attachments` and `primaryAttachments`), from the
    community, signed,
    an ads post, for friends or close friends, comments closed, postponed
    (`publishDate`), a draft, primary attachments as a carousel or a grid,
    photo crops; or a postponed or suggested post published now
    (`postId`). Every field is optional, but there must be something to
    post. A post's new photos come from `POST /wall/photo`: VK drops a
    message photo of `POST /media/photo` from a post without a word, and
    refuses the whole post for a photo that is not there. A link is no
    attachment live: alone (without `linkTitle`) VK refuses the post
    (100 \"link_photo_sizing_rule. No photo given\", 422 `post_rejected`);
    with a photo the post goes, but VK moves the url into the post's text
    and attaches the photo only, with no snippet. `grid` shows on the
    post only with two or more primary photos.

    `guid` (1 to 128 bytes; left out, a fresh one) keeps one post per
    request: VK answers a second `wall.post` with the same guid with the
    first post's id and posts nothing, even for a post deleted since
    (checked live 2026-12-08). VK's guid is the author's (the page's,
    whichever account or gateway posts), not the wall's, so VK gets a guid
    derived from the caller's, bound to the account, the wall posted to
    and, when publishing by `postId`, the post: one `guid` on two walls,
    from two accounts of the page, or for a postponed post and its
    publishing makes two posts. Every answer after the checks (but a
    401) carries `guid`; a repeat of the call with it within VK's hour
    gets the first post back. A second attempt, with the same guid, goes
    only after one that was not sent or whose answer was lost (no answer,
    VK's 1, 10, 13, 995), with at least 3 s left and the page not paused
    meanwhile; never after a refusal or a stop signal. Every failure
    after the checks (a 409 before VK and a 503 without a login included;
    a 401 of an account deleted meanwhile is the bare envelope) carries
    `posted`: \"no\" (VK made nothing) or \"maybe\" (an attempt may
    have reached VK: repeat with the same `guid`); once an attempt may
    have reached VK, every failure is \"maybe\", also a refusal of the
    second. The body is at most 256 KiB.

    A postponed post gets a new id when it is published, by VK at its
    time or by `postId`, and VK names no link between the two. VK's 15
    here refuses the wall and pauses nothing, and so do 214 and VK's
    limits on posts (the owner's decisions of 2026-12-08). 25 s; the VK
    call 12 s with a captcha's solving of up to 10 s.

    Args:
        body (WallPostBody): A post (2.7.0). Every field is optional, but there must be a `text`,
            `attachments`, `primaryAttachments` or a `postId`. A switch goes to VK
            only when true, a text field only when not empty. The bounds are
            checked before VK; the body is at most 256 KiB.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorResponse | WallPostResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: WallPostBody,
) -> ErrorResponse | WallPostResponse | None:
    r"""Post on the page's wall or a community's

     One `wall.post` (2.7.0) on the wall `ownerId`: the page's by default,
    or a community's id negated. Every VK parameter: a text, attachments
    (any VK type by its shape; at most 10 photos, videos and clips and one
    link, counted over `attachments` and `primaryAttachments`), from the
    community, signed,
    an ads post, for friends or close friends, comments closed, postponed
    (`publishDate`), a draft, primary attachments as a carousel or a grid,
    photo crops; or a postponed or suggested post published now
    (`postId`). Every field is optional, but there must be something to
    post. A post's new photos come from `POST /wall/photo`: VK drops a
    message photo of `POST /media/photo` from a post without a word, and
    refuses the whole post for a photo that is not there. A link is no
    attachment live: alone (without `linkTitle`) VK refuses the post
    (100 \"link_photo_sizing_rule. No photo given\", 422 `post_rejected`);
    with a photo the post goes, but VK moves the url into the post's text
    and attaches the photo only, with no snippet. `grid` shows on the
    post only with two or more primary photos.

    `guid` (1 to 128 bytes; left out, a fresh one) keeps one post per
    request: VK answers a second `wall.post` with the same guid with the
    first post's id and posts nothing, even for a post deleted since
    (checked live 2026-12-08). VK's guid is the author's (the page's,
    whichever account or gateway posts), not the wall's, so VK gets a guid
    derived from the caller's, bound to the account, the wall posted to
    and, when publishing by `postId`, the post: one `guid` on two walls,
    from two accounts of the page, or for a postponed post and its
    publishing makes two posts. Every answer after the checks (but a
    401) carries `guid`; a repeat of the call with it within VK's hour
    gets the first post back. A second attempt, with the same guid, goes
    only after one that was not sent or whose answer was lost (no answer,
    VK's 1, 10, 13, 995), with at least 3 s left and the page not paused
    meanwhile; never after a refusal or a stop signal. Every failure
    after the checks (a 409 before VK and a 503 without a login included;
    a 401 of an account deleted meanwhile is the bare envelope) carries
    `posted`: \"no\" (VK made nothing) or \"maybe\" (an attempt may
    have reached VK: repeat with the same `guid`); once an attempt may
    have reached VK, every failure is \"maybe\", also a refusal of the
    second. The body is at most 256 KiB.

    A postponed post gets a new id when it is published, by VK at its
    time or by `postId`, and VK names no link between the two. VK's 15
    here refuses the wall and pauses nothing, and so do 214 and VK's
    limits on posts (the owner's decisions of 2026-12-08). 25 s; the VK
    call 12 s with a captcha's solving of up to 10 s.

    Args:
        body (WallPostBody): A post (2.7.0). Every field is optional, but there must be a `text`,
            `attachments`, `primaryAttachments` or a `postId`. A switch goes to VK
            only when true, a text field only when not empty. The bounds are
            checked before VK; the body is at most 256 KiB.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorResponse | WallPostResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
