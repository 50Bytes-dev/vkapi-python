from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.wall_delete_result import WallDeleteResult


T = TypeVar("T", bound="WallDeleteResponse")


@_attrs_define
class WallDeleteResponse:
    """
    Attributes:
        success (bool):  Example: True.
        results (list[WallDeleteResult]): Each post asked, in order; a repeat at each place, with the id as asked
        captcha_solve_error (str | Unset): Why the gateway did not solve VK's captcha (solving on): on a pause it
            set for the captcha, on any call (since 2.0.3; before, on a send), or
            on a refusal with `upstreamCode` "14" and no pause. `timeout`, `bot`,
            `page_changed`, `vk_internal` (2.8.4: VK's captcha service answered its
            internal error, error 10; only on a refusal, never on a pause: it does
            not count toward `VKAPI_CAPTCHA_PAUSE_AFTER`), `failed`, `rejected` (VK asked again after the answer,
            or a second captcha came in the same operation) or `not_tried` (no
            `redirect_uri` or `captcha_sid`, the captcha page not on a VK host, or
            the OAuth call of the token refresh, whose captcha is not solved). `bot` (VK's antibot answered BOT and
            offered nothing else) and `page_changed` mean the solver may need a new
            browser recording; a slider VK offered with no time left to drag it is
            `timeout`, and a slider answer VK did not take is `failed`. Example: timeout.
    """

    success: bool
    results: list[WallDeleteResult]
    captcha_solve_error: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        results = []
        for results_item_data in self.results:
            results_item = results_item_data.to_dict()
            results.append(results_item)

        captcha_solve_error = self.captcha_solve_error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "success": success,
                "results": results,
            }
        )
        if captcha_solve_error is not UNSET:
            field_dict["captchaSolveError"] = captcha_solve_error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.wall_delete_result import WallDeleteResult

        d = dict(src_dict)
        success = d.pop("success")

        results = []
        _results = d.pop("results")
        for results_item_data in _results:
            results_item = WallDeleteResult.from_dict(results_item_data)

            results.append(results_item)

        captcha_solve_error = d.pop("captchaSolveError", UNSET)

        wall_delete_response = cls(
            success=success,
            results=results,
            captcha_solve_error=captcha_solve_error,
        )

        wall_delete_response.additional_properties = d
        return wall_delete_response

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
