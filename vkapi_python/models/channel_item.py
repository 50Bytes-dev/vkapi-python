from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ChannelItem")


@_attrs_define
class ChannelItem:
    """
    Attributes:
        chat_id (int): The channel's id, negative; a send to the channel takes it Example: -243315091.
        type_ (str): VK's: personal_channel (the page's own) or community_channel Example: personal_channel.
        owner_id (int): Whose channel it is, the page's id or the community's id negated Example: 1127016903.
        title (str):  Example: Тестовый канал.
        members_count (int):  Example: 2.
        can_post (bool): Whether the page may post in it
        is_owner (bool):
        admin_level (int): The page's admin level in it; 3 is the owner or an administrator, 0 a reader Example: 3.
        is_member (bool):
        is_archived (bool):
        active (bool): VK's; false for a community's channel nobody posted in
        sort_id (int): The channel's place in the page's list; the next page starts after a channel and its `sortId`
            Example: 1794750556.
        photo (str | Unset):  Example: https://sun1-87.userapi.com/impg/photo.jpg.
        last_message_id (str | Unset): The number of the channel's last message, as a send gives it; absent with none
            Example: 2.
    """

    chat_id: int
    type_: str
    owner_id: int
    title: str
    members_count: int
    can_post: bool
    is_owner: bool
    admin_level: int
    is_member: bool
    is_archived: bool
    active: bool
    sort_id: int
    photo: str | Unset = UNSET
    last_message_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        chat_id = self.chat_id

        type_ = self.type_

        owner_id = self.owner_id

        title = self.title

        members_count = self.members_count

        can_post = self.can_post

        is_owner = self.is_owner

        admin_level = self.admin_level

        is_member = self.is_member

        is_archived = self.is_archived

        active = self.active

        sort_id = self.sort_id

        photo = self.photo

        last_message_id = self.last_message_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "chatId": chat_id,
                "type": type_,
                "ownerId": owner_id,
                "title": title,
                "membersCount": members_count,
                "canPost": can_post,
                "isOwner": is_owner,
                "adminLevel": admin_level,
                "isMember": is_member,
                "isArchived": is_archived,
                "active": active,
                "sortId": sort_id,
            }
        )
        if photo is not UNSET:
            field_dict["photo"] = photo
        if last_message_id is not UNSET:
            field_dict["lastMessageId"] = last_message_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        chat_id = d.pop("chatId")

        type_ = d.pop("type")

        owner_id = d.pop("ownerId")

        title = d.pop("title")

        members_count = d.pop("membersCount")

        can_post = d.pop("canPost")

        is_owner = d.pop("isOwner")

        admin_level = d.pop("adminLevel")

        is_member = d.pop("isMember")

        is_archived = d.pop("isArchived")

        active = d.pop("active")

        sort_id = d.pop("sortId")

        photo = d.pop("photo", UNSET)

        last_message_id = d.pop("lastMessageId", UNSET)

        channel_item = cls(
            chat_id=chat_id,
            type_=type_,
            owner_id=owner_id,
            title=title,
            members_count=members_count,
            can_post=can_post,
            is_owner=is_owner,
            admin_level=admin_level,
            is_member=is_member,
            is_archived=is_archived,
            active=active,
            sort_id=sort_id,
            photo=photo,
            last_message_id=last_message_id,
        )

        channel_item.additional_properties = d
        return channel_item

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
