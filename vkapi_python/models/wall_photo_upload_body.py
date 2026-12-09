from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="WallPhotoUploadBody")


@_attrs_define
class WallPhotoUploadBody:
    """Exactly one of `url` and `data`, as on `POST /media/photo`.

    Attributes:
        url (str | Unset): An http or https address of the image Example: https://sun9-1.userapi.com/impg/photo.jpg.
        data (str | Unset): The image as base64 or a base64 data URL
        owner_id (int | Unset): The wall the photo is for, a community's id negated (VK's group_id, on the upload server
            and the save) or a user's id, the page's (VK's user_id, on the save only); left out, neither goes and the wall
            is the page's. Not 0 Example: -210132800.
        caption (str | Unset): At most 2048 characters Example: Платье, 1200 ₽.
        lat (float | Unset): With `long`, the photo's place (VK's latitude)
        long (float | Unset): With `lat` (VK's longitude)
    """

    url: str | Unset = UNSET
    data: str | Unset = UNSET
    owner_id: int | Unset = UNSET
    caption: str | Unset = UNSET
    lat: float | Unset = UNSET
    long: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        data = self.data

        owner_id = self.owner_id

        caption = self.caption

        lat = self.lat

        long = self.long

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if url is not UNSET:
            field_dict["url"] = url
        if data is not UNSET:
            field_dict["data"] = data
        if owner_id is not UNSET:
            field_dict["ownerId"] = owner_id
        if caption is not UNSET:
            field_dict["caption"] = caption
        if lat is not UNSET:
            field_dict["lat"] = lat
        if long is not UNSET:
            field_dict["long"] = long

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        url = d.pop("url", UNSET)

        data = d.pop("data", UNSET)

        owner_id = d.pop("ownerId", UNSET)

        caption = d.pop("caption", UNSET)

        lat = d.pop("lat", UNSET)

        long = d.pop("long", UNSET)

        wall_photo_upload_body = cls(
            url=url,
            data=data,
            owner_id=owner_id,
            caption=caption,
            lat=lat,
            long=long,
        )

        wall_photo_upload_body.additional_properties = d
        return wall_photo_upload_body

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
