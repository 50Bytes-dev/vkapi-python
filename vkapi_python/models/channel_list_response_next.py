from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ChannelListResponseNext")


@_attrs_define
class ChannelListResponseNext:
    """Present on a full page; where the next page starts

    Attributes:
        after_id (int):  Example: -243315091.
        after_sort_id (int):  Example: 1794750556.
    """

    after_id: int
    after_sort_id: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        after_id = self.after_id

        after_sort_id = self.after_sort_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "afterId": after_id,
                "afterSortId": after_sort_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        after_id = d.pop("afterId")

        after_sort_id = d.pop("afterSortId")

        channel_list_response_next = cls(
            after_id=after_id,
            after_sort_id=after_sort_id,
        )

        channel_list_response_next.additional_properties = d
        return channel_list_response_next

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
