from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.wall_post_body_primary_attachments_mode import WallPostBodyPrimaryAttachmentsMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.wall_photo_crop import WallPhotoCrop


T = TypeVar("T", bound="WallPostBody")


@_attrs_define
class WallPostBody:
    r"""A post (2.7.0). Every field is optional, but there must be a `text`,
    `attachments`, `primaryAttachments` or a `postId`. A switch goes to VK
    only when true, a text field only when not empty. The bounds are
    checked before VK; the body is at most 256 KiB.

        Attributes:
            owner_id (int | Unset): The wall, VK's owner_id; the page's VK id when left out, or a community's id negated.
                Not 0 nor -9223372036854775808 Example: -210132800.
            text (str | Unset): VK's message; no bound of the gateway's beyond this call's 256 KiB body (VK kept 16 000
                characters whole, 96 KB even as `\u` escapes) Example: Платье, 1200 ₽.
            attachments (list[str] | Unset): `<type><owner_id>_<id>[_<access_key>]`, or an http(s) link (live a
                link alone is refused by VK, 100, and with a photo VK moves the url
                into the text and attaches the photo only, no snippet). The type
                is checked by its shape only, a lowercase word (letters and `_`, up
                to 32), since VK's list is not closed (photo, video, audio, doc,
                poll, page, note, album, market, market_album, audio_playlist,
                article, podcast, situational_theme, clip, …); the ids integers
                within int64, the key letters and digits. At most 10 of photo,
                video and clip and one link, counted over `attachments` and
                `primaryAttachments` together. A photo of `POST /media/photo` VK
                drops from a post without a word: take one of `POST /wall/photo` Example:
                ['photo1127016903_457239300_3f9a0c1d2e'].
            primary_attachments (list[str] | Unset): VK's primary_attachments (undocumented by VK), in the form of
                `attachments`
            primary_attachments_mode (WallPostBodyPrimaryAttachmentsMode | Unset): VK's primary_attachments_mode; `grid`
                shows on the post only with two or more primary photos (with one, the post reads back with no attachments_meta)
            photo_attachments_crop (list[WallPhotoCrop] | Unset): Crops of the post's photos, VK's photo_attachments_crop
            from_group (bool | Unset): With a community's `ownerId` only, the community posts (from_group)
            signed (bool | Unset): With `fromGroup` only, signed by the page
            mark_as_ads (bool | Unset): With `fromGroup` only, an ads post (mark_as_ads)
            friends_only (bool | Unset): For friends only
            best_friends_only (bool | Unset): For close friends only (undocumented by VK); not with `friendsOnly`
            close_comments (bool | Unset): Comments closed
            mute_notifications (bool | Unset): VK's mute_notifications
            publish_date (int | Unset): Unix time of a postponed post's publishing, in the future; not with
                `draft`. VK's furthest date lies between 359 and 365 days ahead; past
                it VK answers 100 (`post_rejected`). Published, the post gets a new id Example: 1796837581.
            draft (bool | Unset): A draft (undocumented by VK); not with `publishDate`
            post_id (int | Unset): Publish this postponed or suggested post of the wall now (VK's
                post_id); no content field with it. The post gets a new id
            guid (str | Unset): The caller's key of the post, 1 to 128 bytes; left out or empty, the
                gateway makes one (a random UUID). VK gets a guid derived from it,
                bound to the gateway account, the wall and, with `postId`, the post:
                a repeat of the call with the same `guid` within VK's hour answers
                the first post and posts nothing; another account of the page,
                another wall or the publishing of a postponed post made with the
                same `guid` makes a post of its own Example: sku-1042-post.
            donut_paid_duration (int | Unset): VK's donut_paid_duration; VK decides
            copyright_ (str | Unset): A link to the source
            topic_id (int | Unset): VK's topic_id
            link_title (str | Unset): VK's link_title of a link's snippet (VK refused every snippet tried live, 100)
            link_photo_id (str | Unset): VK's link_photo_id, `<owner_id>_<id>` without the photo prefix
            lat (float | Unset): With `long`, the post's place
            long (float | Unset): With `lat`
            place_id (int | Unset): VK's place_id
            services (str | Unset): VK's services, such as twitter
    """

    owner_id: int | Unset = UNSET
    text: str | Unset = UNSET
    attachments: list[str] | Unset = UNSET
    primary_attachments: list[str] | Unset = UNSET
    primary_attachments_mode: WallPostBodyPrimaryAttachmentsMode | Unset = UNSET
    photo_attachments_crop: list[WallPhotoCrop] | Unset = UNSET
    from_group: bool | Unset = UNSET
    signed: bool | Unset = UNSET
    mark_as_ads: bool | Unset = UNSET
    friends_only: bool | Unset = UNSET
    best_friends_only: bool | Unset = UNSET
    close_comments: bool | Unset = UNSET
    mute_notifications: bool | Unset = UNSET
    publish_date: int | Unset = UNSET
    draft: bool | Unset = UNSET
    post_id: int | Unset = UNSET
    guid: str | Unset = UNSET
    donut_paid_duration: int | Unset = UNSET
    copyright_: str | Unset = UNSET
    topic_id: int | Unset = UNSET
    link_title: str | Unset = UNSET
    link_photo_id: str | Unset = UNSET
    lat: float | Unset = UNSET
    long: float | Unset = UNSET
    place_id: int | Unset = UNSET
    services: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        owner_id = self.owner_id

        text = self.text

        attachments: list[str] | Unset = UNSET
        if not isinstance(self.attachments, Unset):
            attachments = self.attachments

        primary_attachments: list[str] | Unset = UNSET
        if not isinstance(self.primary_attachments, Unset):
            primary_attachments = self.primary_attachments

        primary_attachments_mode: str | Unset = UNSET
        if not isinstance(self.primary_attachments_mode, Unset):
            primary_attachments_mode = self.primary_attachments_mode.value

        photo_attachments_crop: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.photo_attachments_crop, Unset):
            photo_attachments_crop = []
            for photo_attachments_crop_item_data in self.photo_attachments_crop:
                photo_attachments_crop_item = photo_attachments_crop_item_data.to_dict()
                photo_attachments_crop.append(photo_attachments_crop_item)

        from_group = self.from_group

        signed = self.signed

        mark_as_ads = self.mark_as_ads

        friends_only = self.friends_only

        best_friends_only = self.best_friends_only

        close_comments = self.close_comments

        mute_notifications = self.mute_notifications

        publish_date = self.publish_date

        draft = self.draft

        post_id = self.post_id

        guid = self.guid

        donut_paid_duration = self.donut_paid_duration

        copyright_ = self.copyright_

        topic_id = self.topic_id

        link_title = self.link_title

        link_photo_id = self.link_photo_id

        lat = self.lat

        long = self.long

        place_id = self.place_id

        services = self.services

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if owner_id is not UNSET:
            field_dict["ownerId"] = owner_id
        if text is not UNSET:
            field_dict["text"] = text
        if attachments is not UNSET:
            field_dict["attachments"] = attachments
        if primary_attachments is not UNSET:
            field_dict["primaryAttachments"] = primary_attachments
        if primary_attachments_mode is not UNSET:
            field_dict["primaryAttachmentsMode"] = primary_attachments_mode
        if photo_attachments_crop is not UNSET:
            field_dict["photoAttachmentsCrop"] = photo_attachments_crop
        if from_group is not UNSET:
            field_dict["fromGroup"] = from_group
        if signed is not UNSET:
            field_dict["signed"] = signed
        if mark_as_ads is not UNSET:
            field_dict["markAsAds"] = mark_as_ads
        if friends_only is not UNSET:
            field_dict["friendsOnly"] = friends_only
        if best_friends_only is not UNSET:
            field_dict["bestFriendsOnly"] = best_friends_only
        if close_comments is not UNSET:
            field_dict["closeComments"] = close_comments
        if mute_notifications is not UNSET:
            field_dict["muteNotifications"] = mute_notifications
        if publish_date is not UNSET:
            field_dict["publishDate"] = publish_date
        if draft is not UNSET:
            field_dict["draft"] = draft
        if post_id is not UNSET:
            field_dict["postId"] = post_id
        if guid is not UNSET:
            field_dict["guid"] = guid
        if donut_paid_duration is not UNSET:
            field_dict["donutPaidDuration"] = donut_paid_duration
        if copyright_ is not UNSET:
            field_dict["copyright"] = copyright_
        if topic_id is not UNSET:
            field_dict["topicId"] = topic_id
        if link_title is not UNSET:
            field_dict["linkTitle"] = link_title
        if link_photo_id is not UNSET:
            field_dict["linkPhotoId"] = link_photo_id
        if lat is not UNSET:
            field_dict["lat"] = lat
        if long is not UNSET:
            field_dict["long"] = long
        if place_id is not UNSET:
            field_dict["placeId"] = place_id
        if services is not UNSET:
            field_dict["services"] = services

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.wall_photo_crop import WallPhotoCrop

        d = dict(src_dict)
        owner_id = d.pop("ownerId", UNSET)

        text = d.pop("text", UNSET)

        attachments = cast(list[str], d.pop("attachments", UNSET))

        primary_attachments = cast(list[str], d.pop("primaryAttachments", UNSET))

        _primary_attachments_mode = d.pop("primaryAttachmentsMode", UNSET)
        primary_attachments_mode: WallPostBodyPrimaryAttachmentsMode | Unset
        if isinstance(_primary_attachments_mode, Unset):
            primary_attachments_mode = UNSET
        else:
            primary_attachments_mode = WallPostBodyPrimaryAttachmentsMode(_primary_attachments_mode)

        _photo_attachments_crop = d.pop("photoAttachmentsCrop", UNSET)
        photo_attachments_crop: list[WallPhotoCrop] | Unset = UNSET
        if _photo_attachments_crop is not UNSET:
            photo_attachments_crop = []
            for photo_attachments_crop_item_data in _photo_attachments_crop:
                photo_attachments_crop_item = WallPhotoCrop.from_dict(photo_attachments_crop_item_data)

                photo_attachments_crop.append(photo_attachments_crop_item)

        from_group = d.pop("fromGroup", UNSET)

        signed = d.pop("signed", UNSET)

        mark_as_ads = d.pop("markAsAds", UNSET)

        friends_only = d.pop("friendsOnly", UNSET)

        best_friends_only = d.pop("bestFriendsOnly", UNSET)

        close_comments = d.pop("closeComments", UNSET)

        mute_notifications = d.pop("muteNotifications", UNSET)

        publish_date = d.pop("publishDate", UNSET)

        draft = d.pop("draft", UNSET)

        post_id = d.pop("postId", UNSET)

        guid = d.pop("guid", UNSET)

        donut_paid_duration = d.pop("donutPaidDuration", UNSET)

        copyright_ = d.pop("copyright", UNSET)

        topic_id = d.pop("topicId", UNSET)

        link_title = d.pop("linkTitle", UNSET)

        link_photo_id = d.pop("linkPhotoId", UNSET)

        lat = d.pop("lat", UNSET)

        long = d.pop("long", UNSET)

        place_id = d.pop("placeId", UNSET)

        services = d.pop("services", UNSET)

        wall_post_body = cls(
            owner_id=owner_id,
            text=text,
            attachments=attachments,
            primary_attachments=primary_attachments,
            primary_attachments_mode=primary_attachments_mode,
            photo_attachments_crop=photo_attachments_crop,
            from_group=from_group,
            signed=signed,
            mark_as_ads=mark_as_ads,
            friends_only=friends_only,
            best_friends_only=best_friends_only,
            close_comments=close_comments,
            mute_notifications=mute_notifications,
            publish_date=publish_date,
            draft=draft,
            post_id=post_id,
            guid=guid,
            donut_paid_duration=donut_paid_duration,
            copyright_=copyright_,
            topic_id=topic_id,
            link_title=link_title,
            link_photo_id=link_photo_id,
            lat=lat,
            long=long,
            place_id=place_id,
            services=services,
        )

        wall_post_body.additional_properties = d
        return wall_post_body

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
