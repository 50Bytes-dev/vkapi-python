from __future__ import annotations

from collections.abc import Mapping
from io import BytesIO
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..types import UNSET, File, Unset

T = TypeVar("T", bound="WallPhotoUploadForm")


@_attrs_define
class WallPhotoUploadForm:
    """
    Attributes:
        file (File): The image file
        owner_id (str | Unset): As in the JSON body, an integer as text Example: -210132800.
        caption (str | Unset): At most 2048 characters
        lat (str | Unset): As in the JSON body, a number as text
        long (str | Unset): As in the JSON body, a number as text
    """

    file: File
    owner_id: str | Unset = UNSET
    caption: str | Unset = UNSET
    lat: str | Unset = UNSET
    long: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file = self.file.to_tuple()

        owner_id = self.owner_id

        caption = self.caption

        lat = self.lat

        long = self.long

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "file": file,
            }
        )
        if owner_id is not UNSET:
            field_dict["ownerId"] = owner_id
        if caption is not UNSET:
            field_dict["caption"] = caption
        if lat is not UNSET:
            field_dict["lat"] = lat
        if long is not UNSET:
            field_dict["long"] = long

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("file", self.file.to_tuple()))

        if not isinstance(self.owner_id, Unset):
            files.append(("ownerId", (None, str(self.owner_id).encode(), "text/plain")))

        if not isinstance(self.caption, Unset):
            files.append(("caption", (None, str(self.caption).encode(), "text/plain")))

        if not isinstance(self.lat, Unset):
            files.append(("lat", (None, str(self.lat).encode(), "text/plain")))

        if not isinstance(self.long, Unset):
            files.append(("long", (None, str(self.long).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        file = File(payload=BytesIO(d.pop("file")))

        owner_id = d.pop("ownerId", UNSET)

        caption = d.pop("caption", UNSET)

        lat = d.pop("lat", UNSET)

        long = d.pop("long", UNSET)

        wall_photo_upload_form = cls(
            file=file,
            owner_id=owner_id,
            caption=caption,
            lat=lat,
            long=long,
        )

        wall_photo_upload_form.additional_properties = d
        return wall_photo_upload_form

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
