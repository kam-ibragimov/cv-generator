"""Tests that auto-generated files are up to date with the source code.

Why:
    schema.json and the example YAMLs are derived from source code. These tests
    fail when the files diverge from what the generation code produces.
"""

import json
import pathlib

import pytest

from rendercv.schema.json_schema_generator import generate_json_schema
from rendercv.schema.models.design.built_in_design import available_themes
from rendercv.schema.rendercv_model_builder import (
    build_rendercv_dictionary_and_model,
)
from rendercv.schema.sample_generator import create_sample_yaml_input_file

repository_root = pathlib.Path(__file__).parent.parent


def test_schema_json_is_up_to_date() -> None:
    schema_path = repository_root / "schema.json"
    current = json.loads(schema_path.read_text(encoding="utf-8"))

    assert current == generate_json_schema(), (
        "schema.json is stale. Run `python scripts/update_schema.py` to regenerate."
    )


@pytest.mark.parametrize("theme", available_themes)
def test_example_yaml_is_up_to_date(theme: str) -> None:
    yaml_path = (
        repository_root / "examples" / f"John_Doe_{theme.capitalize()}Theme_CV.yaml"
    )
    before = yaml_path.read_text(encoding="utf-8")

    expected = create_sample_yaml_input_file(
        file_path=None,
        name="John Doe",
        theme=theme,
        locale="english",
    )

    assert before == expected, (
        f"examples/John_Doe_{theme.capitalize()}Theme_CV.yaml is stale. "
        "Run `python scripts/update_examples.py` to regenerate."
    )


def test_russian_example_is_valid() -> None:
    yaml_path = repository_root / "examples" / "Ivan_Ivanov_RU_CV.yaml"

    _, model = build_rendercv_dictionary_and_model(
        yaml_path.read_text(encoding="utf-8"), input_file_path=yaml_path
    )

    assert model.locale.language == "russian"
