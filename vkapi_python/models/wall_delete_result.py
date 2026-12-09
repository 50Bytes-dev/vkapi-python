from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="WallDeleteResult")


@_attrs_define
class WallDeleteResult:
    """
    Attributes:
        post (str):  Example: 1127016903_11.
        status (str): `deleted` (VK answered 1 to the first delete or the second; or the
            first may have reached VK, its answer lost, and after a 210, 0 or
            104 to the second the read gives the post deleted or none);
            `not_found` (VK's 104; or 210 or 0 and the read gives it deleted or
            none, the first delete surely having deleted nothing; or 104 to the
            second delete and the read failed, `checked` false);
            `forbidden` (15, 18, 30, 203, 703; or 210, 0, or 104 to the second,
            and the read gives it not deleted: another's post) Example: deleted.
        upstream_code (str | Unset): VK's error behind the status (104, 210, or the code of `forbidden`); absent after
            VK's 1 or 0, and on `deleted` after a lost answer Example: 210.
        checked (bool | Unset): Present only as false, when the gateway's read of the post failed; on `forbidden` after
            VK's 210 or 0 (deleted already or another's is not told), on `not_found` after VK's 104 to a second delete
            (deleted by the first or never there is not told)
    """

    post: str
    status: str
    upstream_code: str | Unset = UNSET
    checked: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        post = self.post

        status = self.status

        upstream_code = self.upstream_code

        checked = self.checked

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "post": post,
                "status": status,
            }
        )
        if upstream_code is not UNSET:
            field_dict["upstreamCode"] = upstream_code
        if checked is not UNSET:
            field_dict["checked"] = checked

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        post = d.pop("post")

        status = d.pop("status")

        upstream_code = d.pop("upstreamCode", UNSET)

        checked = d.pop("checked", UNSET)

        wall_delete_result = cls(
            post=post,
            status=status,
            upstream_code=upstream_code,
            checked=checked,
        )

        wall_delete_result.additional_properties = d
        return wall_delete_result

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
