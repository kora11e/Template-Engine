import json, os

from template_engine.builder.builder import ExampleTemplateBuilder
from template_engine.validation.template_validator import TemplateValidator
from template_engine.serializer.serializer import TemplateSerializer


if __name__ == "__main__":
    print('Start')
    template = ExampleTemplateBuilder.build("Short Lease Summary")

    TemplateValidator.validate(template)

    serializer = TemplateSerializer()
    output = serializer.to_dict(template)

    print(json.dumps(output, indent=2))

    os.makedirs("template_outputs", exist_ok=True)

    with open("template_outputs/sample.json", "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)