from dataclasses import dataclass, field
from typing import List, Optional

from .provision import Provision, ProvisionType


@dataclass(frozen=True)
class BlockInnerField:
    field_ref: Provision
    display_name_override: Optional[str] = None


@dataclass(frozen=True)
class BlockProvision(Provision):
    inner_fields: List[BlockInnerField] = field(default_factory=list)

    def __post_init__(self):
        object.__setattr__(self, "provision_type", ProvisionType.BLOCK)