from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.wall_photo import WallPhoto
    from ..models.wall_post_item_vk import WallPostItemVk


T = TypeVar("T", bound="WallPostItem")


@_attrs_define
class WallPostItem:
    """A post (2.7.0): the gateway's fields, every one always there, read
    from VK's object one by one (a field of an unexpected type is left
    empty, 0, "", false or [], not the post dropped; an item without its
    id or owner_id is no post), and the object as VK wrote it (`vk`)

        Attributes:
            post (str): `<ownerId>_<postId>` Example: -210132800_39.
            owner_id (int):  Example: -210132800.
            post_id (int):  Example: 39.
            from_id (int): The author, a user or a community's id negated Example: -210132800.
            date (int): Unix time; a postponed post's publishing time Example: 1796751181.
            text (str):
            post_type (str): VK's post_type, such as post, copy, postpone, suggest, draft; empty for a deleted post (VK
                gives no post_type with is_deleted) Example: post.
            is_pinned (bool):
            is_deleted (bool): A deleted post VK gives by id (its postType empty)
            marked_as_ads (bool):
            attachments (list[str]): The post's attachments as a send or a post takes them, in the post's order,
                `<type><owner_id>_<id>[_<access_key>]` with VK's type, but a clip as `video<owner_id>_<id>` and a community's
                wiki page (VK gives its `group_id`, no `owner_id`) as `page-<group_id>_<id>`; a link as its url; one without its
                owner or id left out. Not a repost's Example: ['photo-210132800_457244582_ab12'].
            photos (list[WallPhoto]): The post's photos, as `POST /wall/photos` gives them, each read field by field (a
                field of an unexpected type, such as `lat` as a string, does not lose the photo); a post with none of its own
                has those of the first post in `copyHistory` that has some
            copy_history (list[str]): The posts this one reposts, `<owner_id>_<post_id>`, in VK's order
            vk (WallPostItemVk): VK's post object as VK wrote it, with the fields VK adds without notice Example: {'id': 39,
                'owner_id': -210132800, 'from_id': -210132800, 'date': 1796751181, 'post_type': 'post', 'text': 'Тест API
                публикации'}.
    """

    post: str
    owner_id: int
    post_id: int
    from_id: int
    date: int
    text: str
    post_type: str
    is_pinned: bool
    is_deleted: bool
    marked_as_ads: bool
    attachments: list[str]
    photos: list[WallPhoto]
    copy_history: list[str]
    vk: WallPostItemVk
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        post = self.post

        owner_id = self.owner_id

        post_id = self.post_id

        from_id = self.from_id

        date = self.date

        text = self.text

        post_type = self.post_type

        is_pinned = self.is_pinned

        is_deleted = self.is_deleted

        marked_as_ads = self.marked_as_ads

        attachments = self.attachments

        photos = []
        for photos_item_data in self.photos:
            photos_item = photos_item_data.to_dict()
            photos.append(photos_item)

        copy_history = self.copy_history

        vk = self.vk.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "post": post,
                "ownerId": owner_id,
                "postId": post_id,
                "fromId": from_id,
                "date": date,
                "text": text,
                "postType": post_type,
                "isPinned": is_pinned,
                "isDeleted": is_deleted,
                "markedAsAds": marked_as_ads,
                "attachments": attachments,
                "photos": photos,
                "copyHistory": copy_history,
                "vk": vk,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.wall_photo import WallPhoto
        from ..models.wall_post_item_vk import WallPostItemVk

        d = dict(src_dict)
        post = d.pop("post")

        owner_id = d.pop("ownerId")

        post_id = d.pop("postId")

        from_id = d.pop("fromId")

        date = d.pop("date")

        text = d.pop("text")

        post_type = d.pop("postType")

        is_pinned = d.pop("isPinned")

        is_deleted = d.pop("isDeleted")

        marked_as_ads = d.pop("markedAsAds")

        attachments = cast(list[str], d.pop("attachments"))

        photos = []
        _photos = d.pop("photos")
        for photos_item_data in _photos:
            photos_item = WallPhoto.from_dict(photos_item_data)

            photos.append(photos_item)

        copy_history = cast(list[str], d.pop("copyHistory"))

        vk = WallPostItemVk.from_dict(d.pop("vk"))

        wall_post_item = cls(
            post=post,
            owner_id=owner_id,
            post_id=post_id,
            from_id=from_id,
            date=date,
            text=text,
            post_type=post_type,
            is_pinned=is_pinned,
            is_deleted=is_deleted,
            marked_as_ads=marked_as_ads,
            attachments=attachments,
            photos=photos,
            copy_history=copy_history,
            vk=vk,
        )

        wall_post_item.additional_properties = d
        return wall_post_item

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
