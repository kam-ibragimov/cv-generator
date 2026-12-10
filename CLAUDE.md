# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What is this project?

A personal fork of [RenderCV](https://github.com/rendercv/rendercv) 2.8, a CV builder: users write CVs in YAML and get a PDF and Markdown. The package and the command are still named `rendercv`.

- For personal use, developed occasionally. Keep the tooling simple: no CI, Docker, or docs site.
- Built-in languages are English and Russian only. HTML and PNG output were removed on purpose. To check how a CV looks, read the PDF.
- `README.md` has an English and a Russian version. Update both.
- Keep all `LICENSE` files and the attribution to the original project.
- `my_cv/` (personal CVs) and `tasks/` (plans and notes, in Russian) are ignored by Git. Never put personal data from them into tracked files.

## Core Pipeline

```
YAML → (ruamel.yaml) → Python dict → (pydantic) → RenderCVModel → (jinja2) → Typst file → (typst) → PDF
```

1. **Parse**: `ruamel.yaml` reads YAML into Python dicts (`schema/yaml_reader.py`)
2. **Validate**: `pydantic` validates into `RenderCVModel` (`schema/models/rendercv_model.py`)
3. **Template**: `jinja2` renders Typst templates with model data (`renderer/templater/templater.py`)
4. **Compile**: `typst` Python bindings compile `.typ` to PDF (`renderer/pdf.py`)

Markdown in YAML fields is converted to Typst syntax via the `markdown` library (`renderer/templater/markdown_parser.py`).

## Commands

Use the Python from `.venv`: activate it, or call `.venv/Scripts/python` (Windows) or `.venv/bin/python` (Linux).

```bash
python -m pip install -r requirements-dev.txt   # Install dependencies
python -m pytest                                # Run tests in parallel
python -m pytest --update-testdata              # Regenerate test reference files
python -m ruff check src tests scripts          # Lint
python -m ruff format src tests scripts         # Format
python -m ty check src tests                    # Type-check
python scripts/update_schema.py                 # Regenerate schema.json
python scripts/update_examples.py               # Regenerate examples/
```

`build.bat` (Windows) and `build.sh` (Linux) build every `my_cv/*.yaml` into `my_cv/output/<file name>/`. They create `.venv` and install `requirements.txt` when needed. Keep their behavior the same.

Run a single test:
```bash
python -m pytest tests/renderer/templater/test_date.py -x
```

Run tests matching a keyword:
```bash
python -m pytest -k "test_markdown_to_typst" -x
```

## Source Layout

```
src/rendercv/
  cli/                          # Typer CLI (render, new, create-theme commands)
    render_command/run_rendercv.py  # Main render orchestration
  schema/                       # Data models and validation
    models/
      cv/                       # CV content models (entries, sections)
      design/                   # Theme models (classic, moderncv, etc.)
      locale/                   # Localization model
      settings/                 # Rendering settings
      rendercv_model.py         # Top-level RenderCVModel
    rendercv_model_builder.py   # Builds RenderCVModel from YAML with overrides
  renderer/                     # Output generation
    templater/
      templates/typst/          # Jinja2 templates for Typst output (per theme)
      templater.py              # Jinja2 rendering logic
      markdown_parser.py        # Markdown → Typst conversion
    typst.py                    # Typst source file generation
    pdf.py                      # PDF compilation
    markdown.py                 # Markdown output
```

## Testing

Tests mirror the source structure: `src/rendercv/renderer/templater/date.py` → `tests/renderer/templater/test_date.py`.

**Reference file testing**: Renderer tests compare generated output against reference files in test data directories. Use `pytest --update-testdata` to regenerate references when output intentionally changes, and check the new files before keeping them.

**Key fixtures** (in `tests/renderer/conftest.py`):
- `minimal_rendercv_model` / `full_rendercv_model` — pre-built models for testing
- `compare_file_with_reference` — compares generated output against reference files

## Code Conventions

- **No private API syntax**: Never use underscore-prefixed names (`_Foo`, `_bar`). All names are public.
- **Strict typing**: Every function, variable, and class attribute must have type annotations.
- **Python 3.12+ syntax**: Use `type` statements for aliases, `X | Y` unions, `X | None` for optionals.
- **Docstrings**: Google-style with Why/Args/Returns/Raises sections.
- **`ruff check`, `ruff format --check`, `ty check`, and `pytest` must pass** before a change is done. Use `# ty: ignore[error-code]` or `# NOQA: error-code` only when there is no alternative.
- **Dependencies**: plain `venv` and `pip`, no `uv`. `requirements.txt` pins everything needed to build CVs, including indirect dependencies, and `requirements-dev.txt` adds the development tools. A new direct dependency also goes to `pyproject.toml`.

## Test Conventions

- Test names include the name of the tested function or class: `test_clean_url`, or a `TestCleanUrl` class when there are several tests.
- Name tests by expected behavior (`test_returns_none_for_incomplete_data`), not by input.
- Use `@pytest.mark.parametrize` for variations, and put shared fixtures in the closest `conftest.py`.
- Prefer real behavior over mocking.

## Common Changes

- **Theme**: add a YAML file to `schema/models/design/other_themes/`. Then regenerate `schema.json`, `examples/`, and test references. `examples/Ivan_Ivanov_RU_CV.yaml` is written by hand; only its PDF is generated.
- **Language**: add a YAML file to `schema/models/locale/other_locales/` and its codes to `language_iso_639_1` and `flag_emoji` in `english_locale.py`. Then regenerate `schema.json`.
- **Social network**: edit `schema/models/cv/social_network.py` and `fontawesome_icons` in `renderer/templater/connections.py`. Then regenerate `schema.json`.
- **Any model field**: regenerate `schema.json`.

`renderer/typst_fontawesome/` is a third-party package (version 0.6.0) stored in the repository. Don't edit it.
