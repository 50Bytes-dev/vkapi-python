from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="WallPostResponse")


@_attrs_define
class WallPostResponse:
    """
    Attributes:
        success (bool):  Example: True.
        post (str): `<ownerId>_<postId>`, as `POST /wall/delete` and `GET /wall/posts` take it Example: -210132800_42.
        owner_id (int):  Example: -210132800.
        post_id (int): The post's id now; a postponed post gets a new one when published Example: 42.
        guid (str): The caller's `guid`, or the one the gateway made; never the one VK got Example: sku-1042-post.
    """

    success: bool
    post: str
    owner_id: int
    post_id: int
    guid: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        post = self.post

        owner_id = self.owner_id

        post_id = self.post_id

        guid = self.guid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "success": success,
                "post": post,
                "ownerId": owner_id,
                "postId": post_id,
                "guid": guid,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        success = d.pop("success")

        post = d.pop("post")

        owner_id = d.pop("ownerId")

        post_id = d.pop("postId")

        guid = d.pop("guid")

        wall_post_response = cls(
            success=success,
            post=post,
            owner_id=owner_id,
            post_id=post_id,
            guid=guid,
        )

        wall_post_response.additional_properties = d
        return wall_post_response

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
