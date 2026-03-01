from dataclasses import dataclass, field
from typing import Dict, List, Optional

from .provision import Provision


@dataclass(frozen=True)
class TemplateFieldRef:
    provision_name: str
    display_name: Optional[str] = None


@dataclass(frozen=True)
class TemplateDivider:
    name: str
    title: str
    fields: List[TemplateFieldRef] = field(default_factory=list)


@dataclass(frozen=True)
class TemplateTab:
    title: str
    dividers: List[TemplateDivider] = field(default_factory=list)
    is_default: bool = False


@dataclass(frozen=True)
class TemplateDefinition:
    name: str
    provisions: Dict[str, Provision]
    tabs: List[TemplateTab] = field(default_factory=list)
    version: int = 1