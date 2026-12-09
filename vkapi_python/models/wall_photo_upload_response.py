from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.page_photos import PagePhotos


T = TypeVar("T", bound="WallPhotoUploadResponse")


@_attrs_define
class WallPhotoUploadResponse:
    """
    Attributes:
        success (bool):  Example: True.
        attachment (str): `photo<ownerId>_<photoId>_<access_key>`, what `POST /wall/post`
            takes. With the key: an unposted wall photo answers VK only with it,
            even to its owner Example: photo1127016903_457239300_3f9a0c1d2e.
        owner_id (int): The page, also for a community's wall (posted there, VK makes a new photo of the community)
            Example: 1127016903.
        photo_id (int):  Example: 457239300.
        album_id (int): VK's album of the photo: -14 live, VK's album of the unposted wall photos Example: -14.
        width (int): The largest size VK gave (it may give one only, of the type base); when VK gave no size, the
            image's as the gateway made it Example: 1280.
        height (int):  Example: 960.
        url (str | Unset): The address of VK's largest copy of at most 2560 px on the longer side (of the largest when
            none is that small), as on `POST /wall/photos`; absent when VK gives none Example:
            https://sun9-1.userapi.com/....
        page_photos (PagePhotos | Unset): The photo work of the VK page, as this gateway did it for all the
            page's accounts (since 2.5.0): in `GET /session/status` with a stored
            token, and in the 200 answers of `POST /media/photo`,
            `POST /album/photo` and `POST /wall/photo` (2.7.0) with that call
            counted. Only calls VK did count.
            Another gateway on the same page is not seen. VK's real limits are
            unknown: the gateway refuses nothing by these numbers, the caller
            paces. Left out when the gateway's database fails to give them.

            - `uploads`: new photos VK saved, `photos.save` (`POST /album/photo`)
              and `photos.saveMessagesPhoto` (`POST /media/photo`), one pool of
              VK's flood control, and `photos.saveWallPhoto` (`POST /wall/photo`,
              2.7.0; whether VK counts it in that pool is not known);
            - `copies`: `photos.copy`, a VK photo copied into the page's own
              album;
            - `captions`: `photos.edit`, the caption of a copy and
              `POST /album/photo/edit`.
    """

    success: bool
    attachment: str
    owner_id: int
    photo_id: int
    album_id: int
    width: int
    height: int
    url: str | Unset = UNSET
    page_photos: PagePhotos | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        attachment = self.attachment

        owner_id = self.owner_id

        photo_id = self.photo_id

        album_id = self.album_id

        width = self.width

        height = self.height

        url = self.url

        page_photos: dict[str, Any] | Unset = UNSET
        if not isinstance(self.page_photos, Unset):
            page_photos = self.page_photos.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "success": success,
                "attachment": attachment,
                "ownerId": owner_id,
                "photoId": photo_id,
                "albumId": album_id,
                "width": width,
                "height": height,
            }
        )
        if url is not UNSET:
            field_dict["url"] = url
        if page_photos is not UNSET:
            field_dict["pagePhotos"] = page_photos

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.page_photos import PagePhotos

        d = dict(src_dict)
        success = d.pop("success")

        attachment = d.pop("attachment")

        owner_id = d.pop("ownerId")

        photo_id = d.pop("photoId")

        album_id = d.pop("albumId")

        width = d.pop("width")

        height = d.pop("height")

        url = d.pop("url", UNSET)

        _page_photos = d.pop("pagePhotos", UNSET)
        page_photos: PagePhotos | Unset
        if isinstance(_page_photos, Unset):
            page_photos = UNSET
        else:
            page_photos = PagePhotos.from_dict(_page_photos)

        wall_photo_upload_response = cls(
            success=success,
            attachment=attachment,
            owner_id=owner_id,
            photo_id=photo_id,
            album_id=album_id,
            width=width,
            height=height,
            url=url,
            page_photos=page_photos,
        )

        wall_photo_upload_response.additional_properties = d
        return wall_photo_upload_response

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
