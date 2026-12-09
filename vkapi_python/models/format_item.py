from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.format_item_type import FormatItemType
from ..types import UNSET, Unset

T = TypeVar("T", bound="FormatItem")


@_attrs_define
class FormatItem:
    """One span of `text`, `length` UTF-16 code units from `offset`.

    Attributes:
        type_ (FormatItemType): `url` makes the span a link to `url`; `bold`, `italic` and `underline` style it.
        offset (int): Where the span starts, in UTF-16 code units of `text`.
        length (int): The span's length in UTF-16 code units; `offset + length` is at most the text's length.
        url (str | Unset): For `url` only, and required there; an `http` or `https` address. Absent on the other types.
            Example: https://shop.example/product/1.
    """

    type_: FormatItemType
    offset: int
    length: int
    url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        offset = self.offset

        length = self.length

        url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
                "offset": offset,
                "length": length,
            }
        )
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = FormatItemType(d.pop("type"))

        offset = d.pop("offset")

        length = d.pop("length")

        url = d.pop("url", UNSET)

        format_item = cls(
            type_=type_,
            offset=offset,
            length=length,
            url=url,
        )

        format_item.additional_properties = d
        return format_item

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
