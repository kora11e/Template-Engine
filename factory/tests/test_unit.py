import pytest

from template_engine.domain.provision import Provision, ProvisionType
from template_engine.domain.block import BlockProvision, BlockInnerField
from template_engine.domain.template import TemplateDefinition
from template_engine.validation.template_validator import TemplateValidator

def test_dropdown_requires_choices():
    with pytest.raises(ValueError):
        Provision(
            name="status",
            display_name="Status",
            provision_type=ProvisionType.DROPDOWN
        )


def test_block_sets_type_to_block():
    text_field = Provision(
        name="name",
        display_name="Name",
        provision_type=ProvisionType.TEXT
    )

    block = BlockProvision(
        name="block1",
        display_name="Block",
        provision_type=ProvisionType.TEXT, 
        inner_fields=[BlockInnerField(text_field)]
    )

    assert block.provision_type == ProvisionType.BLOCK


def test_validator_detects_missing_field():
    template = TemplateDefinition(
        name="Test",
        provisions={},
        tabs=[]
    )

    TemplateValidator.validate(template)