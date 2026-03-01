from ..domain.template import TemplateDefinition
from ..domain.block import BlockProvision
from ..domain.exceptions import TemplateValidationError


class TemplateValidator:

    @staticmethod
    def validate(template: TemplateDefinition) -> None:
        errors = []

        # Validate field references
        for tab in template.tabs:
            for divider in tab.dividers:
                for field_ref in divider.fields:
                    if field_ref.provision_name not in template.provisions:
                        errors.append(
                            f"FieldRef '{field_ref.provision_name}' not found."
                        )

        # Validate block inner fields
        for prov in template.provisions.values():
            if isinstance(prov, BlockProvision):
                for inner in prov.inner_fields:
                    if inner.field_ref.name not in template.provisions:
                        errors.append(
                            f"Block '{prov.name}' inner field '{inner.field_ref.name}' not found."
                        )

        if errors:
            raise TemplateValidationError(
                "Template validation failed:\n - " + "\n - ".join(errors)
            )