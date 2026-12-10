import pathlib
import tempfile

from rendercv.cli.render_command.progress_panel import ProgressPanel
from rendercv.cli.render_command.run_rendercv import run_rendercv
from rendercv.schema.models.design.built_in_design import available_themes
from rendercv.schema.sample_generator import create_sample_yaml_input_file

repository_root = pathlib.Path(__file__).parent.parent
examples_directory_path = repository_root / "examples"

# Check if examples directory exists. If not, create it
if not examples_directory_path.exists():
    examples_directory_path.mkdir()

for theme in available_themes:
    yaml_file_path = (
        examples_directory_path / f"John_Doe_{theme.capitalize()}Theme_CV.yaml"
    )
    create_sample_yaml_input_file(
        file_path=yaml_file_path,
        name="John Doe",
        theme=theme,
        locale="english",
    )

    with tempfile.TemporaryDirectory() as temp_directory:
        temp_directory_path = pathlib.Path(temp_directory)
        run_rendercv(
            yaml_file_path,
            progress=ProgressPanel(),
            typst_path=temp_directory_path / f"{yaml_file_path.stem}.typ",
            pdf_path=examples_directory_path / f"{yaml_file_path.stem}.pdf",
            dont_generate_html=True,
            dont_generate_markdown=True,
            dont_generate_png=True,
        )


print("Examples generated successfully.")  # NOQA: T201
