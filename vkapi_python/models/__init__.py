"""Contains all the data models used in inputs/outputs"""

from .add_user_body import AddUserBody
from .add_user_response import AddUserResponse
from .album import Album
from .album_comment_body import AlbumCommentBody
from .album_comment_edit_body import AlbumCommentEditBody
from .album_comment_ref_body import AlbumCommentRefBody
from .album_comment_ref_response import AlbumCommentRefResponse
from .album_comment_response import AlbumCommentResponse
from .album_count_response import AlbumCountResponse
from .album_cover_body import AlbumCoverBody
from .album_cover_response import AlbumCoverResponse
from .album_create_body import AlbumCreateBody
from .album_edit_body import AlbumEditBody
from .album_list_response import AlbumListResponse
from .album_photo import AlbumPhoto
from .album_photo_body import AlbumPhotoBody
from .album_photo_delete_response import AlbumPhotoDeleteResponse
from .album_photo_edit_body import AlbumPhotoEditBody
from .album_photo_edit_response import AlbumPhotoEditResponse
from .album_photo_move_body import AlbumPhotoMoveBody
from .album_photo_move_response import AlbumPhotoMoveResponse
from .album_photo_ref_body import AlbumPhotoRefBody
from .album_photo_ref_response import AlbumPhotoRefResponse
from .album_photo_reorder_body import AlbumPhotoReorderBody
from .album_photo_response import AlbumPhotoResponse
from .album_photo_restore_response import AlbumPhotoRestoreResponse
from .album_photo_upload import AlbumPhotoUpload
from .album_photos_body import AlbumPhotosBody
from .album_photos_response import AlbumPhotosResponse
from .album_ref_body import AlbumRefBody
from .album_ref_response import AlbumRefResponse
from .album_reorder_body import AlbumReorderBody
from .album_response import AlbumResponse
from .auth_expired_event import AuthExpiredEvent
from .channel_info_response import ChannelInfoResponse
from .channel_item import ChannelItem
from .channel_list_response import ChannelListResponse
from .channel_list_response_next import ChannelListResponseNext
from .chat_info_response import ChatInfoResponse
from .chat_list_item import ChatListItem
from .chat_list_response import ChatListResponse
from .chat_members_response import ChatMembersResponse
from .code_body import CodeBody
from .code_response import CodeResponse
from .comment_author import CommentAuthor
from .community import Community
from .community_vk import CommunityVk
from .connect_body import ConnectBody
from .connect_response import ConnectResponse
from .delete_body import DeleteBody
from .delete_response import DeleteResponse
from .delete_result import DeleteResult
from .disconnected_event import DisconnectedEvent
from .edit_user_body import EditUserBody
from .edit_user_response import EditUserResponse
from .error_response import ErrorResponse
from .event_type import EventType
from .format_data import FormatData
from .format_item import FormatItem
from .format_item_type import FormatItemType
from .group_addresses_response import GroupAddressesResponse
from .group_addresses_response_addresses_item import GroupAddressesResponseAddressesItem
from .group_info_response import GroupInfoResponse
from .group_list_response import GroupListResponse
from .group_members_response import GroupMembersResponse
from .group_settings_response import GroupSettingsResponse
from .group_settings_response_settings import GroupSettingsResponseSettings
from .health_response import HealthResponse
from .last_message import LastMessage
from .logged_out_event import LoggedOutEvent
from .message_outcome_event import MessageOutcomeEvent
from .message_response import MessageResponse
from .page_photos import PagePhotos
from .participant import Participant
from .paused_event import PausedEvent
from .photo_body import PhotoBody
from .photo_comment import PhotoComment
from .photo_comments_response import PhotoCommentsResponse
from .photo_response import PhotoResponse
from .photo_upload import PhotoUpload
from .photo_work_window import PhotoWorkWindow
from .qr_authorized_event import QRAuthorizedEvent
from .qr_code_required_event import QRCodeRequiredEvent
from .qr_expired_event import QRExpiredEvent
from .qr_generated_event import QRGeneratedEvent
from .qr_response import QRResponse
from .qr_scanned_event import QRScannedEvent
from .reconnecting_event import ReconnectingEvent
from .resume_body import ResumeBody
from .resume_response import ResumeResponse
from .resumed_event import ResumedEvent
from .send_text_body import SendTextBody
from .send_text_response import SendTextResponse
from .status_response import StatusResponse
from .sync_event import SyncEvent
from .wall_delete_body import WallDeleteBody
from .wall_delete_response import WallDeleteResponse
from .wall_delete_result import WallDeleteResult
from .wall_photo import WallPhoto
from .wall_photo_crop import WallPhotoCrop
from .wall_photo_upload_body import WallPhotoUploadBody
from .wall_photo_upload_form import WallPhotoUploadForm
from .wall_photo_upload_response import WallPhotoUploadResponse
from .wall_photos_body import WallPhotosBody
from .wall_photos_response import WallPhotosResponse
from .wall_post import WallPost
from .wall_post_body import WallPostBody
from .wall_post_body_primary_attachments_mode import WallPostBodyPrimaryAttachmentsMode
from .wall_post_item import WallPostItem
from .wall_post_item_vk import WallPostItemVk
from .wall_post_response import WallPostResponse
from .wall_posts_response import WallPostsResponse
from .wall_posts_response_groups_item import WallPostsResponseGroupsItem
from .wall_posts_response_profiles_item import WallPostsResponseProfilesItem

__all__ = (
    "AddUserBody",
    "AddUserResponse",
    "Album",
    "AlbumCommentBody",
    "AlbumCommentEditBody",
    "AlbumCommentRefBody",
    "AlbumCommentRefResponse",
    "AlbumCommentResponse",
    "AlbumCountResponse",
    "AlbumCoverBody",
    "AlbumCoverResponse",
    "AlbumCreateBody",
    "AlbumEditBody",
    "AlbumListResponse",
    "AlbumPhoto",
    "AlbumPhotoBody",
    "AlbumPhotoDeleteResponse",
    "AlbumPhotoEditBody",
    "AlbumPhotoEditResponse",
    "AlbumPhotoMoveBody",
    "AlbumPhotoMoveResponse",
    "AlbumPhotoRefBody",
    "AlbumPhotoRefResponse",
    "AlbumPhotoReorderBody",
    "AlbumPhotoResponse",
    "AlbumPhotoRestoreResponse",
    "AlbumPhotosBody",
    "AlbumPhotosResponse",
    "AlbumPhotoUpload",
    "AlbumRefBody",
    "AlbumRefResponse",
    "AlbumReorderBody",
    "AlbumResponse",
    "AuthExpiredEvent",
    "ChannelInfoResponse",
    "ChannelItem",
    "ChannelListResponse",
    "ChannelListResponseNext",
    "ChatInfoResponse",
    "ChatListItem",
    "ChatListResponse",
    "ChatMembersResponse",
    "CodeBody",
    "CodeResponse",
    "CommentAuthor",
    "Community",
    "CommunityVk",
    "ConnectBody",
    "ConnectResponse",
    "DeleteBody",
    "DeleteResponse",
    "DeleteResult",
    "DisconnectedEvent",
    "EditUserBody",
    "EditUserResponse",
    "ErrorResponse",
    "EventType",
    "FormatData",
    "FormatItem",
    "FormatItemType",
    "GroupAddressesResponse",
    "GroupAddressesResponseAddressesItem",
    "GroupInfoResponse",
    "GroupListResponse",
    "GroupMembersResponse",
    "GroupSettingsResponse",
    "GroupSettingsResponseSettings",
    "HealthResponse",
    "LastMessage",
    "LoggedOutEvent",
    "MessageOutcomeEvent",
    "MessageResponse",
    "PagePhotos",
    "Participant",
    "PausedEvent",
    "PhotoBody",
    "PhotoComment",
    "PhotoCommentsResponse",
    "PhotoResponse",
    "PhotoUpload",
    "PhotoWorkWindow",
    "QRAuthorizedEvent",
    "QRCodeRequiredEvent",
    "QRExpiredEvent",
    "QRGeneratedEvent",
    "QRResponse",
    "QRScannedEvent",
    "ReconnectingEvent",
    "ResumeBody",
    "ResumedEvent",
    "ResumeResponse",
    "SendTextBody",
    "SendTextResponse",
    "StatusResponse",
    "SyncEvent",
    "WallDeleteBody",
    "WallDeleteResponse",
    "WallDeleteResult",
    "WallPhoto",
    "WallPhotoCrop",
    "WallPhotosBody",
    "WallPhotosResponse",
    "WallPhotoUploadBody",
    "WallPhotoUploadForm",
    "WallPhotoUploadResponse",
    "WallPost",
    "WallPostBody",
    "WallPostBodyPrimaryAttachmentsMode",
    "WallPostItem",
    "WallPostItemVk",
    "WallPostResponse",
    "WallPostsResponse",
    "WallPostsResponseGroupsItem",
    "WallPostsResponseProfilesItem",
)
