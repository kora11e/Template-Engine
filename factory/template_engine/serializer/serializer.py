from typing import Dict

from ..domain.template import TemplateDefinition
from ..domain.block import BlockProvision


class TemplateSerializer:

    def to_dict(self, template: TemplateDefinition) -> Dict:
        return {
            "name": template.name,
            "version": template.version,
            "tabs": [
                self._serialize_tab(tab, template)
                for tab in template.tabs
            ],
        }

    def _serialize_tab(self, tab, template):
        return {
            "title": tab.title,
            "is_default": tab.is_default,
            "dividers": [
                self._serialize_divider(divider, template)
                for divider in tab.dividers
            ],
        }

    def _serialize_divider(self, divider, template):
        return {
            "name": divider.name,
            "title": divider.title,
            "fields": [
                self._serialize_field(field, template)
                for field in divider.fields
            ],
        }

    def _serialize_field(self, field_ref, template):
        provision = template.provisions[field_ref.provision_name]

        base = {
            "provision_name": provision.name,
            "display_name": field_ref.display_name or provision.display_name,
            "type": provision.provision_type.value,
            "required": provision.required,
        }

        if provision.choices:
            base["choices"] = provision.choices

        if isinstance(provision, BlockProvision):
            base["innerFields"] = [
                {
                    "provision_name": inner.field_ref.name,
                    "display_name": inner.display_name_override
                    or inner.field_ref.display_name,
                    "type": inner.field_ref.provision_type.value,
                }
                for inner in provision.inner_fields
            ]

        return base