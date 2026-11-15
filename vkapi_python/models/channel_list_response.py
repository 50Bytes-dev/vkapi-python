from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.channel_item import ChannelItem
    from ..models.channel_list_response_next import ChannelListResponseNext


T = TypeVar("T", bound="ChannelListResponse")


@_attrs_define
class ChannelListResponse:
    """
    Attributes:
        success (bool):  Example: True.
        total (int): VK's count of the page's channels under the filter Example: 2.
        count (int): How many in `items` Example: 1.
        items (list[ChannelItem]):
        next_ (ChannelListResponseNext | Unset): Present on a full page; where the next page starts
    """

    success: bool
    total: int
    count: int
    items: list[ChannelItem]
    next_: ChannelListResponseNext | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        total = self.total

        count = self.count

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        next_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.next_, Unset):
            next_ = self.next_.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "success": success,
                "total": total,
                "count": count,
                "items": items,
            }
        )
        if next_ is not UNSET:
            field_dict["next"] = next_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.channel_item import ChannelItem
        from ..models.channel_list_response_next import ChannelListResponseNext

        d = dict(src_dict)
        success = d.pop("success")

        total = d.pop("total")

        count = d.pop("count")

        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = ChannelItem.from_dict(items_item_data)

            items.append(items_item)

        _next_ = d.pop("next", UNSET)
        next_: ChannelListResponseNext | Unset
        if isinstance(_next_, Unset):
            next_ = UNSET
        else:
            next_ = ChannelListResponseNext.from_dict(_next_)

        channel_list_response = cls(
            success=success,
            total=total,
            count=count,
            items=items,
            next_=next_,
        )

        channel_list_response.additional_properties = d
        return channel_list_response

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
