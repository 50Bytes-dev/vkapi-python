from enum import Enum


class WallPostBodyPrimaryAttachmentsMode(str, Enum):
    CAROUSEL = "carousel"
    GRID = "grid"

    def __str__(self) -> str:
        return str(self.value)
