from ..domain.provision import Provision, ProvisionType
from ..domain.block import BlockProvision, BlockInnerField
from ..domain.template import (
    TemplateDefinition,
    TemplateTab,
    TemplateDivider,
    TemplateFieldRef,
)


class ExampleTemplateBuilder:

    @staticmethod
    def build(name: str) -> TemplateDefinition:

        tenant_name = Provision("tenant_name", "Tenant Name", ProvisionType.TEXT)
        lease_start = Provision("lease_start_date", "Lease Start Date", ProvisionType.DATE)

        provisions = {
            p.name: p
            for p in [tenant_name, lease_start]
        }

        tab = TemplateTab(
            title="Lease Info",
            is_default=True,
            dividers=[
                TemplateDivider(
                    name="parties",
                    title="Parties",
                    fields=[TemplateFieldRef("tenant_name")],
                )
            ],
        )

        return TemplateDefinition(
            name=name,
            provisions=provisions,
            tabs=[tab],
        )