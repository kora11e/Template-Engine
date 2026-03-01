from template_engine.builder.builder import ExampleTemplateBuilder
from template_engine.validation.template_validator import TemplateValidator
from template_engine.serializer.serializer import TemplateSerializer


def test_full_template_structure():
    template = ExampleTemplateBuilder.build("Test Template")

    TemplateValidator.validate(template)

    serializer = TemplateSerializer()
    output = serializer.to_dict(template)

    assert output["name"] == "Test Template"
    assert len(output["tabs"]) > 0
    assert "dividers" in output["tabs"][0]
    assert "fields" in output["tabs"][0]["dividers"][0]