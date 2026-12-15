from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.page_photos import PagePhotos


T = TypeVar("T", bound="StatusResponse")


@_attrs_define
class StatusResponse:
    """
    Attributes:
        success (bool):  Example: True.
        connected (bool): A stored VK login the account has not disconnected, and either the
            page is paused or the last check of the login did not fail on the
            network.
        authenticated (bool): A VK token is stored, even when disconnected
        logged_in (bool): The same as `connected` (kept from maxapi)
        max_user_id (int): The VK id of the stored login's page; 0 when no token is stored Example: 123456789.
        name (str | Unset): The page's name, as VK last gave it (after the login, then on each check); only with a
            stored token Example: Иван Петров.
        photo (str | Unset): The page's 100 px photo, as VK last gave it; only with a stored token Example:
            https://sun9-1.userapi.com/photo.jpg.
        paused (bool | Unset): Only for a stored, connected login. Read it before `connected`.
        pause_reason (str | Unset): Why sending from the page is paused: `captcha` (VK error 14 the gateway
            did not solve), `spam` (7, 9, 17, 29, 983, 984) or `access_denied` (15). Example: spam.
        upstream_code (str | Unset): Only while paused; the VK error that paused the page, as a string Example: 14.
        captcha_solve_error (str | Unset): Why the gateway did not solve VK's captcha (solving on): on a pause it
            set for the captcha, on any call (since 2.0.3; before, on a send), or
            on a refusal with `upstreamCode` "14" and no pause. `timeout`, `bot`,
            `page_changed`, `vk_internal` (2.8.4: VK's captcha service answered its
            internal error, error 10; only on a refusal, never on a pause: it does
            not count toward `VKAPI_CAPTCHA_PAUSE_AFTER`), `failed`, `rejected` (VK asked again after the answer,
            or a second captcha came in the same operation) or `not_tried` (no
            `redirect_uri` or `captcha_sid`, the captcha page not on a VK host, or
            the OAuth call of the token refresh, whose captcha is not solved). `bot` (VK's antibot answered BOT and
            offered nothing else) and `page_changed` mean the solver may need a new
            browser recording; a slider VK offered with no time left to drag it is
            `timeout`, and a slider answer VK did not take is `failed`. Example: timeout.
        captcha_image (str | Unset): Only while paused for a captcha, for the account VK gave it to, once
            downloaded and for 5 minutes: a `data:image/(png|jpeg|gif);base64,...`
            URI. Answer it with `POST /session/resume` `captchaKey`. Example: data:image/png;base64,iVBORw0KGgo....
        page_photos (PagePhotos | Unset): The photo work of the VK page, as this gateway did it for all the
            page's accounts (since 2.5.0): in `GET /session/status` with a stored
            token, and in the 200 answers of `POST /media/photo`,
            `POST /album/photo` and `POST /wall/photo` (2.7.0) with that call
            counted. Only calls VK did count.
            Another gateway on the same page is not seen. VK's real limits are
            unknown: the gateway refuses nothing by these numbers, the caller
            paces. Left out when the gateway's database fails to give them.

            - `uploads`: new photos VK saved, `photos.save` (`POST /album/photo`)
              and `photos.saveMessagesPhoto` (`POST /media/photo`), one pool of
              VK's flood control, and `photos.saveWallPhoto` (`POST /wall/photo`,
              2.7.0; whether VK counts it in that pool is not known);
            - `copies`: `photos.copy`, a VK photo copied into the page's own
              album;
            - `captions`: `photos.edit`, the caption of a copy and
              `POST /album/photo/edit`.
    """

    success: bool
    connected: bool
    authenticated: bool
    logged_in: bool
    max_user_id: int
    name: str | Unset = UNSET
    photo: str | Unset = UNSET
    paused: bool | Unset = UNSET
    pause_reason: str | Unset = UNSET
    upstream_code: str | Unset = UNSET
    captcha_solve_error: str | Unset = UNSET
    captcha_image: str | Unset = UNSET
    page_photos: PagePhotos | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        connected = self.connected

        authenticated = self.authenticated

        logged_in = self.logged_in

        max_user_id = self.max_user_id

        name = self.name

        photo = self.photo

        paused = self.paused

        pause_reason = self.pause_reason

        upstream_code = self.upstream_code

        captcha_solve_error = self.captcha_solve_error

        captcha_image = self.captcha_image

        page_photos: dict[str, Any] | Unset = UNSET
        if not isinstance(self.page_photos, Unset):
            page_photos = self.page_photos.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "success": success,
                "connected": connected,
                "authenticated": authenticated,
                "loggedIn": logged_in,
                "maxUserID": max_user_id,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if photo is not UNSET:
            field_dict["photo"] = photo
        if paused is not UNSET:
            field_dict["paused"] = paused
        if pause_reason is not UNSET:
            field_dict["pauseReason"] = pause_reason
        if upstream_code is not UNSET:
            field_dict["upstreamCode"] = upstream_code
        if captcha_solve_error is not UNSET:
            field_dict["captchaSolveError"] = captcha_solve_error
        if captcha_image is not UNSET:
            field_dict["captchaImage"] = captcha_image
        if page_photos is not UNSET:
            field_dict["pagePhotos"] = page_photos

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.page_photos import PagePhotos

        d = dict(src_dict)
        success = d.pop("success")

        connected = d.pop("connected")

        authenticated = d.pop("authenticated")

        logged_in = d.pop("loggedIn")

        max_user_id = d.pop("maxUserID")

        name = d.pop("name", UNSET)

        photo = d.pop("photo", UNSET)

        paused = d.pop("paused", UNSET)

        pause_reason = d.pop("pauseReason", UNSET)

        upstream_code = d.pop("upstreamCode", UNSET)

        captcha_solve_error = d.pop("captchaSolveError", UNSET)

        captcha_image = d.pop("captchaImage", UNSET)

        _page_photos = d.pop("pagePhotos", UNSET)
        page_photos: PagePhotos | Unset
        if isinstance(_page_photos, Unset):
            page_photos = UNSET
        else:
            page_photos = PagePhotos.from_dict(_page_photos)

        status_response = cls(
            success=success,
            connected=connected,
            authenticated=authenticated,
            logged_in=logged_in,
            max_user_id=max_user_id,
            name=name,
            photo=photo,
            paused=paused,
            pause_reason=pause_reason,
            upstream_code=upstream_code,
            captcha_solve_error=captcha_solve_error,
            captcha_image=captcha_image,
            page_photos=page_photos,
        )

        status_response.additional_properties = d
        return status_response

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
