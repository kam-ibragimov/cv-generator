import pathlib
import tempfile

from rendercv.cli.render_command.progress_panel import ProgressPanel
from rendercv.cli.render_command.run_rendercv import run_rendercv
from rendercv.schema.models.design.built_in_design import available_themes
from rendercv.schema.sample_generator import create_sample_yaml_input_file

examples_directory_path = pathlib.Path(__file__).parent.parent / "examples"
examples_directory_path.mkdir(exist_ok=True)

for theme in available_themes:
    create_sample_yaml_input_file(
        file_path=(
            examples_directory_path / f"John_Doe_{theme.capitalize()}Theme_CV.yaml"
        ),
        name="John Doe",
        theme=theme,
        locale="english",
    )

# The Russian example is written by hand, so only its PDF is generated:
for yaml_file_path in sorted(examples_directory_path.glob("*.yaml")):
    with tempfile.TemporaryDirectory() as temp_directory:
        run_rendercv(
            yaml_file_path,
            progress=ProgressPanel(),
            typst_path=pathlib.Path(temp_directory) / f"{yaml_file_path.stem}.typ",
            pdf_path=examples_directory_path / f"{yaml_file_path.stem}.pdf",
            dont_generate_markdown=True,
        )


print("Examples generated successfully.")  # NOQA: T201
