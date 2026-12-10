import pytest

from rendercv.renderer.markdown import generate_markdown
from rendercv.renderer.templater.templater import render_full_template
from rendercv.schema.models.rendercv_model import RenderCVModel
from rendercv.schema.rendercv_model_builder import (
    build_rendercv_dictionary_and_model,
)


@pytest.mark.parametrize("cv_variant", ["minimal", "full"])
def test_generate_markdown(
    compare_file_with_reference,
    cv_variant: str,
    request: pytest.FixtureRequest,
):
    base_model = request.getfixturevalue(f"{cv_variant}_rendercv_model")

    model = RenderCVModel(
        cv=base_model.cv,
        locale=base_model.locale,
        settings=base_model.settings,
    )

    def generate_file(output_path):
        model.settings.render_command.markdown_path = output_path
        generate_markdown(model)

    reference_filename = f"{cv_variant}.md"
    assert compare_file_with_reference(generate_file, reference_filename)


def test_generate_markdown_uses_locale_labels():
    _, model = build_rendercv_dictionary_and_model(
        "cv:\n"
        "  name: Иван Иванов\n"
        "  phone: +7 999 123-45-67\n"
        "  email: ivan@example.com\n"
        "  location: Москва\n"
        "  website: https://example.com\n"
        "locale:\n"
        "  language: russian\n"
    )

    result = render_full_template(model, "markdown")

    assert "# Иван Иванов — резюме" in result
    for label in ("- Телефон: ", "- Почта: ", "- Местоположение: ", "- Сайт: "):
        assert label in result
