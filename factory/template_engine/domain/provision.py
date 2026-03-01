from dataclasses import dataclass
from enum import Enum
from typing import List, Optional, Union


class ProvisionType(Enum):
    TEXT = "text"
    INTEGER = "integer"
    DATE = "date"
    DROPDOWN = "dropdown"
    BOOLEAN = "boolean"
    BLOCK = "block"


@dataclass(frozen=True)
class Provision:
    name: str
    display_name: str
    provision_type: ProvisionType
    description: Optional[str] = None
    choices: Optional[List[str]] = None
    required: bool = False
    default_value: Optional[Union[str, int, bool]] = None

    def __post_init__(self):
        if self.provision_type == ProvisionType.DROPDOWN and not self.choices:
            raise ValueError(
                f"Provision '{self.name}' is DROPDOWN but has no 'choices' defined."
            )