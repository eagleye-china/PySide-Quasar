# src/pyside_quasar/components/primitives/__init__.py
"""L1 基础组件导出：既有 11 组件 + 全生态补齐的显示/输入/按钮族。

事实源：catalog_rules.json（widgets.group == "primitives"）。
"""
from .avatar import Avatar, AvatarGroup, AvatarShape, AvatarSize
from .badge import Badge, BadgeAlign
from .button import Button, ButtonPaintState, ButtonShape, ButtonSize, ButtonVariant
from .buttons_ext import BtnDropdown, BtnGroup, BtnToggle, Fab, FabAction
from .chat_message import ChatMessage
from .checkbox import Checkbox, CheckboxSize, CheckboxState
from .display import (
    Banner,
    Breadcrumbs,
    BreadcrumbsEl,
    Icon,
    Knob,
    Rating,
    Separator,
    Skeleton,
    Space,
    Spinner,
    SpinnerType,
)
from .input import Input, Switch
from .inputs_ext import (
    Chip,
    ColorPicker,
    DatePicker,
    Editor,
    Field,
    FileInput,
    Form,
    Image,
    OptionGroup,
    Range,
    Slider,
    TimePicker,
    Toggle,
    Uploader,
    UploaderAddTrigger,
    Video,
)
from .progress import CircleProgress, LineProgress
from .radio import Radio, RadioSize

__all__ = [
    # 既有
    "Avatar", "AvatarGroup", "AvatarShape", "AvatarSize", "Badge", "BadgeAlign",
    "Button", "ButtonPaintState", "ButtonShape", "ButtonSize", "ButtonVariant",
    "ChatMessage", "Checkbox", "CheckboxSize", "CheckboxState", "CircleProgress",
    "Input", "LineProgress", "Radio", "RadioSize", "Switch",
    # 显示族
    "Banner", "Breadcrumbs", "BreadcrumbsEl", "Icon", "Knob", "Rating",
    "Separator", "Skeleton", "Space", "Spinner", "SpinnerType",
    # 输入族
    "Chip", "ColorPicker", "DatePicker", "Editor", "Field", "FileInput",
    "Form", "Image", "OptionGroup", "Range", "Slider", "TimePicker", "Toggle",
    "Uploader", "UploaderAddTrigger", "Video",
    # 按钮族
    "BtnDropdown", "BtnGroup", "BtnToggle", "Fab", "FabAction",
]
