from enum import Enum


class FormatItemType(str, Enum):
    BOLD = "bold"
    ITALIC = "italic"
    UNDERLINE = "underline"
    URL = "url"

    def __str__(self) -> str:
        return str(self.value)
