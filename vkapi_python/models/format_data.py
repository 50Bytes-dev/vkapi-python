from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Literal, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.format_item import FormatItem


T = TypeVar("T", bound="FormatData")


@_attrs_define
class FormatData:
    """The formatting of `text` (2.8.0), VK's `format_data`: bold, italic,
    underlined spans and links on words, as VK's apps show them. It goes to
    a dialog, a group chat and a channel alike. Offsets and lengths count
    UTF-16 code units of `text` (as JavaScript's `length`; an emoji is
    mostly 2), not characters or bytes. A `formatData` VK must not get
    answers `400` `INVALID_INPUT` without a VK call: another `version`
    than 1, no items or more than 50, another type, a span outside `text`,
    `url` on a type other than `url`, or a `url` item without an `http` or
    `https` address of at most 2048 characters. Spans may overlap or nest.

        Example:
            {'version': 1, 'items': [{'type': 'url', 'offset': 11, 'length': 17, 'url': 'https://shop.example/product/1'}]}

        Attributes:
            version (Literal[1]): Always 1.
            items (list[FormatItem]):
    """

    version: Literal[1]
    items: list[FormatItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "version": version,
                "items": items,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.format_item import FormatItem

        d = dict(src_dict)
        version = cast(Literal[1], d.pop("version"))
        if version != 1:
            raise ValueError(f"version must match const 1, got '{version}'")

        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = FormatItem.from_dict(items_item_data)

            items.append(items_item)

        format_data = cls(
            version=version,
            items=items,
        )

        format_data.additional_properties = d
        return format_data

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
