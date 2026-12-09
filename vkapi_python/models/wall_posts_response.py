from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.wall_post_item import WallPostItem
    from ..models.wall_posts_response_groups_item import WallPostsResponseGroupsItem
    from ..models.wall_posts_response_profiles_item import WallPostsResponseProfilesItem


T = TypeVar("T", bound="WallPostsResponse")


@_attrs_define
class WallPostsResponse:
    """
    Attributes:
        success (bool):  Example: True.
        posts (list[WallPostItem]):
        total (int | Unset): A wall's (wall.get) count of its posts, always there on a wall; absent for a search (VK's
            count there is no total) and by id Example: 33.
        next_offset (int | Unset): The `offset` to ask for next; on a wall when VK gave items and `offset` plus their
            number is under `total`, in a search when VK gave a full page; absent otherwise and by id. VK's items count,
            also one the gateway cannot read as a post (no id or owner_id), as VK's `offset` counts them Example: 20.
        missing (list[str] | Unset): By id, always there (empty when VK gave every post); absent otherwise. The ids
            asked that VK did not give, as asked, each once (a deleted post is given, with `isDeleted`)
        profiles (list[WallPostsResponseProfilesItem] | Unset): VK's profiles as VK wrote them, with `extended` or
            `fields` (empty when VK gave none); absent without both
        groups (list[WallPostsResponseGroupsItem] | Unset): VK's communities as VK wrote them, with `extended` or
            `fields` (empty when VK gave none); absent without both
    """

    success: bool
    posts: list[WallPostItem]
    total: int | Unset = UNSET
    next_offset: int | Unset = UNSET
    missing: list[str] | Unset = UNSET
    profiles: list[WallPostsResponseProfilesItem] | Unset = UNSET
    groups: list[WallPostsResponseGroupsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        posts = []
        for posts_item_data in self.posts:
            posts_item = posts_item_data.to_dict()
            posts.append(posts_item)

        total = self.total

        next_offset = self.next_offset

        missing: list[str] | Unset = UNSET
        if not isinstance(self.missing, Unset):
            missing = self.missing

        profiles: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.profiles, Unset):
            profiles = []
            for profiles_item_data in self.profiles:
                profiles_item = profiles_item_data.to_dict()
                profiles.append(profiles_item)

        groups: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.groups, Unset):
            groups = []
            for groups_item_data in self.groups:
                groups_item = groups_item_data.to_dict()
                groups.append(groups_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "success": success,
                "posts": posts,
            }
        )
        if total is not UNSET:
            field_dict["total"] = total
        if next_offset is not UNSET:
            field_dict["nextOffset"] = next_offset
        if missing is not UNSET:
            field_dict["missing"] = missing
        if profiles is not UNSET:
            field_dict["profiles"] = profiles
        if groups is not UNSET:
            field_dict["groups"] = groups

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.wall_post_item import WallPostItem
        from ..models.wall_posts_response_groups_item import WallPostsResponseGroupsItem
        from ..models.wall_posts_response_profiles_item import WallPostsResponseProfilesItem

        d = dict(src_dict)
        success = d.pop("success")

        posts = []
        _posts = d.pop("posts")
        for posts_item_data in _posts:
            posts_item = WallPostItem.from_dict(posts_item_data)

            posts.append(posts_item)

        total = d.pop("total", UNSET)

        next_offset = d.pop("nextOffset", UNSET)

        missing = cast(list[str], d.pop("missing", UNSET))

        _profiles = d.pop("profiles", UNSET)
        profiles: list[WallPostsResponseProfilesItem] | Unset = UNSET
        if _profiles is not UNSET:
            profiles = []
            for profiles_item_data in _profiles:
                profiles_item = WallPostsResponseProfilesItem.from_dict(profiles_item_data)

                profiles.append(profiles_item)

        _groups = d.pop("groups", UNSET)
        groups: list[WallPostsResponseGroupsItem] | Unset = UNSET
        if _groups is not UNSET:
            groups = []
            for groups_item_data in _groups:
                groups_item = WallPostsResponseGroupsItem.from_dict(groups_item_data)

                groups.append(groups_item)

        wall_posts_response = cls(
            success=success,
            posts=posts,
            total=total,
            next_offset=next_offset,
            missing=missing,
            profiles=profiles,
            groups=groups,
        )

        wall_posts_response.additional_properties = d
        return wall_posts_response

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
